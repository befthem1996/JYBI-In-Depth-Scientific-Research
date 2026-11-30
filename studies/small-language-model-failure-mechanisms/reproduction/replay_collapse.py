"""Independent negative-only low-rank training and matched offset intervention."""
from contextlib import contextmanager
import math

from run import EOS, encode, statistics, verdicts

@contextmanager
def last_position_offset(model, vector):
    if vector is None:
        yield
        return
    def add_offset(_module, _args, output):
        hidden = output[0] if isinstance(output, tuple) else output
        hidden = hidden.clone()
        hidden[:, -1] = hidden[:, -1] + vector
        return (hidden, *output[1:]) if isinstance(output, tuple) else hidden
    handle = model.model.layers[-1].register_forward_hook(add_offset)
    try:
        yield
    finally:
        handle.remove()

def build_lora(torch, model, recipe):
    class LowRank(torch.nn.Module):
        def __init__(self, linear):
            super().__init__()
            self.linear = linear
            rank = recipe["rank"]
            self.down = torch.nn.Parameter(torch.empty(linear.in_features, rank))
            self.up = torch.nn.Parameter(torch.zeros(rank, linear.out_features))
            torch.nn.init.kaiming_uniform_(self.down, a=math.sqrt(5))

        def forward(self, hidden):
            return self.linear(hidden) + (hidden @ self.down @ self.up) * recipe["update_scale"]

    torch.manual_seed(recipe["seed"])
    installed = []
    for block in model.model.layers[-3:]:
        for component, attribute in ((block.self_attn, "q_proj"), (block.self_attn, "v_proj"),
                                     (block.self_attn, "o_proj"), (block.mlp, "down_proj")):
            original = getattr(component, attribute)
            adapter = LowRank(original)
            setattr(component, attribute, adapter)
            installed.append((component, attribute, original, adapter))
    return installed

def freeze_prefix(torch, model, input_ids):
    captured = []
    handle = model.model.layers[-3].register_forward_pre_hook(
        lambda _layer, args: captured.append(args[0].detach().clone()))
    mask = torch.ones(1, len(input_ids), dtype=torch.long)
    try:
        with torch.no_grad():
            model.model(input_ids=torch.tensor([input_ids]), attention_mask=mask, use_cache=False)
    finally:
        handle.remove()
    return captured[0][0]

def tail(torch, model, examples):
    lengths = torch.tensor([len(x) for x in examples])
    hidden = torch.nn.utils.rnn.pad_sequence(examples, batch_first=True)
    positions = torch.arange(hidden.shape[1])
    causal = positions[None, :] <= positions[:, None]
    visible = causal[None, None] & (positions[None, None, None, :] < lengths[:, None, None, None])
    attention_mask = (~visible).to(hidden.dtype) * torch.finfo(hidden.dtype).min
    positional = model.model.rotary_emb(hidden, positions.unsqueeze(0))
    for layer in model.model.layers[-3:]:
        hidden = layer(hidden, attention_mask=attention_mask, position_ids=positions.unsqueeze(0),
                       use_cache=False, cache_position=positions, position_embeddings=positional)
        if isinstance(hidden, tuple):
            hidden = hidden[0]
    return hidden

def replay(torch, model, tokenizer, steps, transfer, recipe, discovery_rows=None, held=None):
    if not 1 <= steps <= recipe["steps"]:
        raise ValueError("Steps are outside the recorded schedule")
    examples = {r["id"]: r for r in recipe["examples"]}
    probes = recipe["measurement_probes"]
    cache = {key: freeze_prefix(torch, model, r["input_ids"] + r["negative_ids"][:-1])
             for key, r in examples.items()}
    prove_cache = [freeze_prefix(torch, model, p["input_ids"]) for p in probes]
    discovered = [encode(tokenizer, r["prompt"]) + [11]*n
                  for r in discovery_rows
                  if r["arm"] == "A" and r["language"] == "tr" and r["case"] in {"p01", "p02"}
                  for n in (0, 1, 3)] if transfer else []
    discovery_cache = [freeze_prefix(torch, model, seq) for seq in discovered] if transfer else []

    def last(examples_to_read):
        hidden = tail(torch, model, examples_to_read)
        return torch.stack([hidden[i, len(x)-1] for i, x in enumerate(examples_to_read)])

    with torch.no_grad():
        base_discovery = last(discovery_cache) if transfer else None
    adaptations = build_lora(torch, model, recipe)
    learned_params = [p for _, _, _, lora in adaptations for p in (lora.down, lora.up)]
    if sum(p.numel() for p in learned_params) != 442368:
        raise RuntimeError("Unexpected number of trainable parameters for the pinned checkpoint")
    optimizer = torch.optim.AdamW(learned_params, lr=recipe["learning_rate"])
    evidence = []

    def collect(step, loss_value, norm):
        with torch.no_grad():
            state = last(prove_cache)
            logits = model.lm_head(model.model.norm(state)).float()
        evidence.append({"step": step, "loss": loss_value, "gradient_norm": norm,
                         "probes": [statistics(score, [11, 13, *EOS, probe["target"]])
                                    for probe, score in zip(probes, logits, strict=True)]})

    collect(0, None, None)
    for step, scheduled in enumerate(recipe["updates"][:steps]):
        hidden = tail(torch, model, [cache[key] for key in scheduled])
        features = []
        targets = []
        sizes = []
        for i, key in enumerate(scheduled):
            example = examples[key]
            eligible = example["negative_positions"]
            n = min(3, len(eligible))
            positions = [eligible[(j+n*step) % len(eligible)] for j in range(n)]
            features.append(hidden[i, [len(example["input_ids"])-1+j for j in positions]])
            targets.extend(example["negative_ids"][j] for j in positions)
            sizes.append(n)
        logits = model.lm_head(model.model.norm(torch.cat(features)))
        probability = logits.log_softmax(-1).gather(1, torch.tensor(targets)[:, None]).flatten().exp()
        loss = torch.stack([-torch.log1p(-recipe["negative_factor"] *
                             p.clamp(max=1.-1e-6)).mean() for p in probability.split(sizes)]).mean()
        optimizer.zero_grad()
        loss.backward()
        norm = torch.nn.utils.clip_grad_norm_(learned_params, recipe["gradient_clip"])
        optimizer.step()
        collect(step+1, float(loss.detach()), float(norm))
    if not transfer:
        return {"training_steps": evidence}
    with torch.no_grad():
        direction = (last(discovery_cache) - base_discovery).mean(dim=0)
        if direction.norm().item() == 0:
            raise RuntimeError("The fitted direction has zero magnitude")
        rng = torch.Generator().manual_seed(61152)
        random = torch.randn(direction.shape, generator=rng)
        unit = direction / direction.norm()
        random = random - torch.dot(random, unit) * unit
        random = random * (direction.norm() / random.norm())
    held_ids = [encode(tokenizer, r["user_prompt"]) for r in held]

    def assess(sign):
        profiles = {}
        for key, vector in (("none", None), ("sham", direction*0),
                            ("quarter", sign*direction*.25), ("half", sign*direction*.5),
                            ("full", sign*direction), ("random", random)):
            with last_position_offset(model, vector):
                profiles[key] = [{"case": r["case"], **out} for r, out in
                                 zip(held, verdicts(torch, model, tokenizer, held_ids, 1.0, 72), strict=True)]
        return profiles

    removal = assess(-1.)
    for parent, attribute, original, _ in adaptations:
        setattr(parent, attribute, original)
    return {"training_steps": evidence, "trained_direction_removal": removal, "base_injection": assess(1.)}
