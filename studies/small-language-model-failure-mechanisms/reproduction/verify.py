"""Audit packaged evidence without importing a neural runtime or making network requests."""
from collections import Counter, defaultdict
from hashlib import file_digest
import json
import math
from pathlib import Path
from statistics import mean

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

def read(name):
    return json.loads((DATA / name).read_text())

def records(name):
    return [json.loads(line) for line in (DATA / name).read_text().splitlines()]

def manifest():
    inventory = set()
    for line in (ROOT / "SHA256SUMS").read_text().splitlines():
        expected, relative = line.split("  ", 1)
        path = ROOT / relative
        if path.is_symlink() or not path.is_file() or not path.resolve().is_relative_to(ROOT):
            raise ValueError(f"Invalid manifest file: {relative}")
        if relative in inventory:
            raise ValueError(f"Duplicate manifest row: {relative}")
        inventory.add(relative)
        with path.open("rb") as f:
            if file_digest(f, "sha256").hexdigest() != expected:
                raise ValueError(f"Checksum mismatch: {relative}")
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
              if p.is_file() and p != ROOT / "SHA256SUMS"}
    if actual != inventory:
        raise ValueError(f"Manifest coverage mismatch: {sorted(actual ^ inventory)}")
    return len(inventory)

def summarize():
    if not __debug__:
        raise RuntimeError("Run this evidence verifier without Python -O (assertions are required)")
    panels = defaultdict(Counter)
    bilingual = records("bilingual-outcomes.jsonl")
    assert len(bilingual) == len({(r["arm"], r["language"], r["case"]) for r in bilingual}) == 56
    for row in bilingual:
        assert isinstance(row["natural_eos"], bool) and row["output_tokens"] > 0
        assert row["grade"] in {"full", "partial", "failed"}
        c = panels[f"{row['arm']}-{row['language']}"]
        c.update([row["grade"], "total"])
        c["eos"] += row["natural_eos"]
        for label in ("instruction_echo", "loop"):
            c[label] += bool(row["annotations"].get(label))
    assert all(c["total"] == 14 for c in panels.values()) and len(panels) == 4
    assert [(panels[k]["full"], panels[k]["eos"]) for k in ("A-tr","A-en","F-tr","F-en")] == [(0,11),(4,7),(2,9),(3,8)]

    evidence = read("symbols.json")
    wide = evidence["historical_24"]
    assert len(wide) == 24
    symbol_counts = {}
    for field in ("output_1_0","output_1_1"):
        symbol_counts[field] = {"Y":sum(r[field] == "Y" or r[field].startswith("Y:") for r in wide),
                                "correct":sum(r[field] == r["expected_label"] for r in wide)}
    assert symbol_counts == {"output_1_0":{"Y":0,"correct":18},"output_1_1":{"Y":15,"correct":7}}
    for row in evidence["selected_rechecks"]:
        both = row["conditions"]
        assert both["1.0"]["preprocessor"] == both["1.1"]["preprocessor"]
        assert both["1.0"]["generated_ids"][0] in (55,57)
        assert both["1.1"]["generated_ids"][0] == 56
        for token in ("55","56","57"):
            z = both["1.1"]["preprocessor"]["selected"][token]["logit"]
            post = both["1.1"]["postprocessor"]["selected"][token]["logit"]
            if row["in_prompt"][token]:
                expected = z * 1.1 if z < 0 else z / 1.1
            else:
                expected = z
            assert math.isclose(post, expected, rel_tol=1e-7, abs_tol=2e-6)

    recipe = read("negative-recipe.json")
    trajectory = records("negative-trajectory.jsonl")
    assert len(trajectory) == recipe["steps"] + 1 == 97
    assert [r["step"] for r in trajectory] == list(range(97))
    assert len(recipe["updates"]) == recipe["steps"] == 96
    assert len(recipe["measurement_probes"]) == 12
    assert all(len(r["positions"]) == 12 for r in trajectory)
    assert len({ex["id"] for ex in recipe["examples"]}) == 14
    keys = {ex["id"] for ex in recipe["examples"]}
    assert {k for batch in recipe["updates"] for k in batch} == keys
    onset = {}
    for index, probe in enumerate(recipe["measurement_probes"]):
        first = next(r["step"] for r in trajectory if r["positions"][index]["winner_id"] == 11)
        if probe["kind"] == "start":
            onset[f"{probe['language']}/{probe['case']}"] = first
    assert list(onset.values()) == [14, 15, 20, 21]
    entropies = [mean(x["entropy_nats"] for x in trajectory[i]["positions"]) for i in (0,96)]

    directions = read("direction-probes.json")
    assert [r["index"] for r in directions["positions"]] == list(range(46))
    assert len(directions["conditions"]) == 21 and all(len(v) == 46 for v in directions["conditions"].values())
    held = [r["index"] for r in directions["positions"] if r["group"] == "validate-comma"]
    assert len(held) == 15
    dose = {}
    for key in ("A/none", "A/sham", "A/offset-quarter", "A/offset-half", "A/offset-full",
                "A/random", "A/other", "C/none", "C/offset-full"):
        values = directions["conditions"][key]
        dose[key] = sum(values[i]["winner_id"] == 11 for i in held)
    assert list(dose.values()) == [0, 0, 12, 15, 15, 0, 0, 15, 0]

    records_all = records("outcomes.jsonl")
    assert len(records_all) == len({(r["family"], r["condition"], r["case"]) for r in records_all}) == 547
    repair = defaultdict(Counter)
    intervention = defaultdict(Counter)
    for row in records_all:
        assert 0 <= row["comma_tokens"] <= row["output_tokens"] and row["output_tokens"] > 0
        assert row["grade"] in {"full", "partial", "failed"}
        assert isinstance(row["pure_comma"], bool) and isinstance(row["natural_eos"], bool)
        assert row["pure_comma"] == (row["comma_tokens"] == row["output_tokens"])
        if row["pure_comma"]:
            assert row["pure_comma_output"] == "," * row["output_tokens"]
        if row["family"] == "frozen_repair":
            c = repair[row["condition"]]
        else:
            c = intervention[row["condition"]]
        c.update(["total", row["grade"]])
        c["pure_comma"] += row["pure_comma"]
        if row["set"] == "new_communication":
            c["novel_total"] += 1
            c["novel_full"] += row["grade"] == "full"
    assert all(c["total"] == 26 and c["novel_total"] == 8 and c["novel_full"] == 0 for c in repair.values())
    assert len(repair) == 14 and len(intervention) == 18
    expected_full = {"A": (8,4), "F": (9,5), "C": (0,0), "S": (6,5),
                     "P": (4,5), "M": (4,5), "R": (4,5)}
    assert all(tuple(repair[f"{arm}/{p}"]["full"] for p in ("1.0","1.1")) == expected
               for arm, expected in expected_full.items())
    assert len({tuple(sorted((r["case"], r["set"], r["language"])
                            for r in records_all if r["family"] == "frozen_repair" and r["condition"] == condition))
                for condition in repair}) == 1
    assert intervention["A/offset-half/1.0"]["total"] == intervention["A/offset-half/1.0"]["pure_comma"] == 8
    assert all(r["output_tokens"] == 72 for r in records_all if r["condition"] == "A/offset-half/1.0")
    assert intervention["C/offset-full/1.0"]["total"] == 8
    assert intervention["C/offset-full/1.0"]["pure_comma"] == 0
    assert intervention["C/offset-full/1.0"]["full"] == 0
    return {"manifest_files": manifest(), "bilingual": panels, "symbols": symbol_counts,
            "comma_onset": onset, "training_entropy": entropies, "offset_dose": dose,
            "repair": repair, "intervention": intervention}

if __name__ == "__main__":
    print(json.dumps(summarize(), ensure_ascii=False, indent=2))
