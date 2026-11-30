"""Opt-in reruns using an official public Qwen checkpoint and explicitly supplied inputs."""
from argparse import ArgumentParser
from hashlib import file_digest, sha1
import json
from pathlib import Path

from input_bundle import COMMANDS, validate_inputs

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RUNTIME = json.loads((DATA / "runtime.json").read_text())
EOS = RUNTIME["generation"]["eos_token_id"]


def check_model(path):
    for name, expected in RUNTIME["sha256"].items():
        with (path / name).open("rb") as f:
            if file_digest(f, "sha256").hexdigest() != expected:
                raise ValueError(f"Public model file mismatch: {name}")
    for name, expected in RUNTIME["git_blob_ids"].items():
        raw = (path / name).read_bytes()
        framed = b"blob " + str(len(raw)).encode() + b"\0" + raw
        if sha1(framed).hexdigest() != expected:
            raise ValueError(f"Public model Git blob mismatch: {name}")

def model_and_tokenizer(path, threads):
    import torch
    from transformers import AutoModelForCausalLM, AutoTokenizer

    check_model(path)
    torch.set_num_threads(threads)
    torch.set_num_interop_threads(1)
    tokenizer = AutoTokenizer.from_pretrained(path, local_files_only=True, trust_remote_code=False,
                                              padding_side="left")
    model = AutoModelForCausalLM.from_pretrained(
        path, local_files_only=True, trust_remote_code=False, dtype=torch.float32,
        attn_implementation="sdpa", use_safetensors=True)
    model.eval().requires_grad_(False)
    return torch, model, tokenizer

def encode(tokenizer, prompt):
    return tokenizer.apply_chat_template([{"role": "user", "content": prompt}],
                                         tokenize=True, add_generation_prompt=True)

def verdicts(torch, model, tokenizer, inputs, penalty, limit):
    packed = tokenizer.pad({"input_ids": inputs}, padding=True, return_tensors="pt")
    with torch.inference_mode():
        result = model.generate(**packed, **(RUNTIME["generation"] | {"repetition_penalty": penalty}),
                                max_new_tokens=limit, return_dict_in_generate=True,
                                output_logits=True, output_scores=True)
    base = packed["input_ids"].shape[1]
    if not torch.equal(result.sequences[:, :base], packed["input_ids"]):
        raise RuntimeError("Input and generated sequence split mismatch")
    outputs = []
    for i, continuation in enumerate(result.sequences[:, base:].tolist()):
        end = next((j for j, x in enumerate(continuation) if x in EOS), None)
        ids = continuation if end is None else continuation[:end+1]
        raw = result.logits[0][i].float()
        processed = result.scores[0][i].float()
        outputs.append({"generated_ids": ids, "generated_text": tokenizer.decode(
            ids, skip_special_tokens=False, clean_up_tokenization_spaces=False),
            "natural_eos": end is not None,
            "initial_raw": statistics(raw, [11, 55, 56, 57, *EOS]),
            "initial_processed": statistics(processed, [11, 55, 56, 57, *EOS])})
    return outputs

def statistics(logits, token_ids):
    lp = logits.float().log_softmax(-1)
    return {"winner_id": int(logits.argmax()),
            "entropy_nats": float(-(lp.exp() * lp.nan_to_num()).sum()),
            "selected": {str(i): {"logit": float(logits[i]), "p": float(lp[i].exp()),
                                  "rank": 1 + int((logits > logits[i]).sum())}
                         for i in dict.fromkeys(token_ids)}}

def compare_tokens(output, expected):
    return output == expected if expected is not None else None

def run_base(torch, model, tokenizer, experiment, bundle):
    if experiment == "symbols":
        bank = bundle["symbols.json"]["selected_rechecks"]
        inputs = [encode(tokenizer, r["user_prompt"]) for r in bank]
        return {str(p): [{"case": r["case"], "matches_archived_tokens": compare_tokens(item["generated_ids"],
                         r.get("conditions", {}).get(str(p), {}).get("generated_ids")), **item}
                         for r, item in zip(bank, verdicts(torch, model, tokenizer, inputs, p, 3), strict=True)]
                for p in (1.0, 1.1)}
    if experiment == "copy-symbols":
        bank = bundle["copy-symbols.json"]
        inputs = [encode(tokenizer, r["user_prompt"]) for r in bank]
        return {str(p): [{"case": r["case"], **o}
                         for r, o in zip(bank, verdicts(torch, model, tokenizer, inputs, p, 25), strict=True)]
                for p in (1.0, 1.1)}
    results = {}
    for language in ("tr", "en"):
        bank = [r for r in bundle["bilingual-outputs.jsonl"] if r["arm"] == "A" and r["language"] == language]
        limit = RUNTIME["bilingual_max_new_tokens"]
        batch = RUNTIME["numerical_environment"]["bilingual_batch"]
        results[language] = []
        for start in range(0, len(bank), batch):
            part = bank[start:start+batch]
            produced = verdicts(torch, model, tokenizer, [encode(tokenizer, r["prompt"]) for r in part],
                                1.0, limit)
            for r, item in zip(part, produced, strict=True):
                results[language].append({"case": r["case"], "matches_archived_tokens":
                                          compare_tokens(item["generated_ids"], r.get("generated_ids")), **item})
    return results

def read_inputs(parser, path, command, *, steps, skip_transfer):
    try:
        return validate_inputs(json.loads(path.read_text(encoding="utf-8")), command,
                               steps=steps, skip_transfer=skip_transfer)
    except (OSError, ValueError, OverflowError) as exc:
        parser.error(str(exc))


def main():
    parser = ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="command", required=True)
    check = sub.add_parser("check-model", help="Hash local public files without loading weights")
    check.add_argument("model_dir", type=Path)
    fetch = sub.add_parser("fetch-model", help="Download the pinned public files, without credentials")
    fetch.add_argument("model_dir", type=Path)
    validate = sub.add_parser("validate-inputs", help="Validate a bundle without loading weights")
    validate.add_argument("experiment", choices=COMMANDS)
    validate.add_argument("inputs", type=Path)
    validate.add_argument("--steps", type=int, default=96)
    validate.add_argument("--skip-transfer", action="store_true")
    for name in COMMANDS:
        run = sub.add_parser(name, help="Future model execution, with results in an external file")
        run.add_argument("model_dir", type=Path)
        run.add_argument("output", type=Path)
        run.add_argument("--inputs", type=Path, required=True, help="Local bundle of independently cleared prompts and token sequences")
        run.add_argument("--threads", type=int, default=6 if name == "collapse" else 4)
        if name == "collapse":
            run.add_argument("--steps", type=int, default=96)
            run.add_argument("--skip-transfer", action="store_true")
    args = parser.parse_args()
    if args.command == "fetch-model":
        if args.model_dir.resolve().is_relative_to(ROOT):
            parser.error("Choose a model directory outside the sealed package")
        from huggingface_hub import snapshot_download
        snapshot_download(RUNTIME["repository"], revision=RUNTIME["revision"], local_dir=args.model_dir,
                          token=False, allow_patterns=[*RUNTIME["git_blob_ids"], "model.safetensors", "LICENSE"])
        check_model(args.model_dir)
    elif args.command == "check-model":
        check_model(args.model_dir)
    elif args.command == "validate-inputs":
        read_inputs(parser, args.inputs, args.experiment, steps=args.steps, skip_transfer=args.skip_transfer)
        print(f"Valid input bundle for {args.experiment}; no model loaded.")
    else:
        if args.output.resolve().is_relative_to(ROOT) or args.output.exists():
            parser.error("Choose a fresh output file outside the sealed package")
        if args.threads < 1:
            parser.error("--threads must be positive")
        supplied = read_inputs(parser, args.inputs, args.command,
                               steps=getattr(args, "steps", 96),
                               skip_transfer=getattr(args, "skip_transfer", False))
        torch, model, tokenizer = model_and_tokenizer(args.model_dir, args.threads)
        if args.command == "collapse":
            from replay_collapse import replay
            outcome = replay(torch, model, tokenizer, args.steps, not args.skip_transfer,
                             supplied["negative-recipe.json"],
                             supplied.get("bilingual-outputs.jsonl"),
                             supplied.get("transfer-prompts.json"))
        else:
            outcome = run_base(torch, model, tokenizer, args.command, supplied)
        with args.output.open("x") as out:
            json.dump(outcome, out, ensure_ascii=False, indent=2, allow_nan=False)
            out.write("\n")

if __name__ == "__main__":
    main()
