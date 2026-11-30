"""Validate externally supplied inputs before importing or loading a model."""
import math

# Dimensions of the pinned public Qwen2.5-Coder-1.5B-Instruct checkpoint.
VOCAB_SIZE = 151936
CONTEXT_SIZE = 32768


def require(condition, message):
    if not condition:
        raise ValueError(message)


def object_(value, label):
    require(isinstance(value, dict), f"{label} must be a JSON object")
    return value


def array(value, label):
    require(isinstance(value, list) and bool(value), f"{label} must be a nonempty JSON array")
    return value


def string(value, label):
    require(isinstance(value, str) and bool(value.strip()), f"{label} must be a nonempty string")
    return value


def integer(value, label, low=0, high=None):
    require(type(value) is int and value >= low and (high is None or value <= high),
            f"{label} must be an integer in range [{low}, {high if high is not None else 'unbounded'}]")
    return value


def real(value, label, low, high=None, strict_low=True):
    require(type(value) in (int, float) and math.isfinite(value)
            and (value > low if strict_low else value >= low)
            and (high is None or value <= high), f"{label} is outside the supported finite range")


def tokens(value, label):
    seq = array(value, label)
    require(len(seq) <= CONTEXT_SIZE, f"{label} exceeds the model context")
    for i, token in enumerate(seq):
        integer(token, f"{label}[{i}]", 0, VOCAB_SIZE - 1)
    return seq


def prompt_rows(value, label, field):
    seen = set()
    for i, row in enumerate(array(value, label)):
        loc = f"{label}[{i}]"
        row = object_(row, loc)
        case = string(row.get("case"), f"{loc}.case")
        require(case not in seen, f"{loc}.case duplicates {case}")
        seen.add(case)
        string(row.get(field), f"{loc}.{field}")
    return value


def optional_expected(row, label):
    if row.get("generated_ids") is not None:
        tokens(row["generated_ids"], f"{label}.generated_ids")


def bilingual_rows(value, *, both_languages):
    label = "bilingual-outputs.jsonl"
    seen = set()
    for i, row in enumerate(array(value, label)):
        loc = f"{label}[{i}]"
        row = object_(row, loc)
        arm = string(row.get("arm"), f"{loc}.arm")
        language = row.get("language")
        require(language in ("tr", "en"), f"{loc}.language must be tr or en")
        case = string(row.get("case"), f"{loc}.case")
        key = (arm, language, case)
        require(key not in seen, f"{loc} duplicates arm/language/case")
        seen.add(key)
        string(row.get("prompt"), f"{loc}.prompt")
        optional_expected(row, loc)
    if both_languages:
        require({lang for arm, lang, _ in seen if arm == "A"} == {"tr", "en"},
                "bilingual-base requires nonempty arm A panels in both languages")
    else:
        require({("A", "tr", "p01"), ("A", "tr", "p02")} <= seen,
                "collapse transfer requires arm A Turkish discovery cases p01 and p02")
    return value


def validate_recipe(value, steps):
    recipe = object_(value, "negative-recipe.json")
    count = integer(recipe.get("steps"), "recipe.steps", 1)
    integer(steps, "--steps", 1, count)
    require(recipe.get("rank") == 8 and type(recipe["rank"]) is int,
            "recipe.rank must be 8 for the pinned 442,368-parameter architecture")
    integer(recipe.get("seed"), "recipe.seed", 0, 2**63 - 1)
    for field in ("learning_rate", "gradient_clip", "update_scale"):
        real(recipe.get(field), f"recipe.{field}", 0)
    real(recipe.get("negative_factor"), "recipe.negative_factor", 0, 1)
    ids = set()
    for i, row in enumerate(array(recipe.get("examples"), "recipe.examples")):
        loc = f"recipe.examples[{i}]"
        row = object_(row, loc)
        key = string(row.get("id"), f"{loc}.id")
        require(key not in ids, f"{loc}.id duplicates {key}")
        ids.add(key)
        input_ids = tokens(row.get("input_ids"), f"{loc}.input_ids")
        negative_ids = tokens(row.get("negative_ids"), f"{loc}.negative_ids")
        require(len(input_ids) + len(negative_ids) - 1 <= CONTEXT_SIZE,
                f"{loc} exceeds the model context")
        for field, seq in (("input_tokens", input_ids), ("negative_tokens", negative_ids)):
            if field in row:
                require(type(row[field]) is int and row[field] == len(seq),
                        f"{loc}.{field} does not match the token sequence")
        eligible = array(row.get("negative_positions"), f"{loc}.negative_positions")
        for j, pos in enumerate(eligible):
            integer(pos, f"{loc}.negative_positions[{j}]", 0, len(negative_ids) - 1)
        require(len(eligible) == len(set(eligible)), f"{loc}.negative_positions contains duplicates")
    schedule = array(recipe.get("updates"), "recipe.updates")
    require(len(schedule) == count, "recipe.steps does not match the update schedule")
    for i, batch in enumerate(schedule):
        for j, key in enumerate(array(batch, f"recipe.updates[{i}]")):
            string(key, f"recipe.updates[{i}][{j}]")
            require(key in ids, f"recipe.updates[{i}] references unknown example {key}")
    for i, probe in enumerate(array(recipe.get("measurement_probes"), "recipe.measurement_probes")):
        loc = f"recipe.measurement_probes[{i}]"
        probe = object_(probe, loc)
        seq = tokens(probe.get("input_ids"), f"{loc}.input_ids")
        integer(probe.get("target"), f"{loc}.target", 0, VOCAB_SIZE - 1)
        if "input_tokens" in probe:
            require(type(probe["input_tokens"]) is int and probe["input_tokens"] == len(seq),
                    f"{loc}.input_tokens does not match the token sequence")
    return recipe


COMMANDS = ("symbols", "copy-symbols", "bilingual-base", "collapse")


def validate_inputs(supplied, command, *, steps=96, skip_transfer=False):
    supplied = object_(supplied, "Input bundle")
    required = {
        "symbols": {"symbols.json"},
        "copy-symbols": {"copy-symbols.json"},
        "bilingual-base": {"bilingual-outputs.jsonl"},
        "collapse": {"negative-recipe.json", "bilingual-outputs.jsonl", "transfer-prompts.json"},
    }[command]
    if command == "collapse" and skip_transfer:
        required = {"negative-recipe.json"}
    require(required <= supplied.keys(), "Input bundle is missing: " + ", ".join(sorted(required - supplied.keys())))
    if command == "symbols":
        bank = object_(supplied["symbols.json"], "symbols.json")
        for row in prompt_rows(bank.get("selected_rechecks"), "selected_rechecks", "user_prompt"):
            if "conditions" in row:
                for penalty, condition in object_(row["conditions"], "conditions").items():
                    optional_expected(object_(condition, f"conditions.{penalty}"), f"conditions.{penalty}")
    elif command == "copy-symbols":
        prompt_rows(supplied["copy-symbols.json"], "copy-symbols.json", "user_prompt")
    elif command == "bilingual-base":
        bilingual_rows(supplied["bilingual-outputs.jsonl"], both_languages=True)
    else:
        validate_recipe(supplied["negative-recipe.json"], steps)
        if not skip_transfer:
            bilingual_rows(supplied["bilingual-outputs.jsonl"], both_languages=False)
            prompt_rows(supplied["transfer-prompts.json"], "transfer-prompts.json", "user_prompt")
    return {key: supplied[key] for key in required}
