"""Standard-library regression tests; no weights, network, or neural runtime."""
from contextlib import redirect_stderr
import io
import json
from pathlib import Path
import runpy
import subprocess
import sys
import tempfile
import unittest
from unittest.mock import patch

from input_bundle import COMMANDS, VOCAB_SIZE, validate_inputs
import replay_collapse
import run

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples" / "synthetic-smoke.json"
RUNNER = ROOT / "reproduction" / "run.py"


class InputValidation(unittest.TestCase):
    def setUp(self):
        self.bundle = json.loads(EXAMPLE.read_text())

    def test_all_example_commands(self):
        for command in COMMANDS:
            with self.subTest(command=command):
                self.assertTrue(validate_inputs(self.bundle, command))
        self.assertEqual(set(validate_inputs(self.bundle, "collapse", steps=1, skip_transfer=True)),
                         {"negative-recipe.json"})

    def test_empty_bilingual(self):
        self.bundle["bilingual-outputs.jsonl"] = []
        with self.assertRaisesRegex(ValueError, "nonempty"):
            validate_inputs(self.bundle, "bilingual-base")

    def test_missing_language(self):
        self.bundle["bilingual-outputs.jsonl"] = [
            r for r in self.bundle["bilingual-outputs.jsonl"] if r["language"] == "tr"]
        with self.assertRaisesRegex(ValueError, "both languages"):
            validate_inputs(self.bundle, "bilingual-base")

    def test_duplicate_case(self):
        self.bundle["copy-symbols.json"].append(self.bundle["copy-symbols.json"][0])
        with self.assertRaisesRegex(ValueError, "duplicates"):
            validate_inputs(self.bundle, "copy-symbols")

    def test_missing_inputs(self):
        del self.bundle["negative-recipe.json"]["examples"][0]["input_ids"]
        with self.assertRaisesRegex(ValueError, "input_ids"):
            validate_inputs(self.bundle, "collapse")

    def test_bad_token(self):
        self.bundle["negative-recipe.json"]["examples"][0]["input_ids"][0] = VOCAB_SIZE
        with self.assertRaisesRegex(ValueError, "input_ids"):
            validate_inputs(self.bundle, "collapse")

    def test_bad_position(self):
        ex = self.bundle["negative-recipe.json"]["examples"][0]
        ex["negative_positions"][0] = len(ex["negative_ids"])
        with self.assertRaisesRegex(ValueError, "negative_positions"):
            validate_inputs(self.bundle, "collapse")

    def test_schedule_reference(self):
        self.bundle["negative-recipe.json"]["updates"][0][0] = "nonexistent"
        with self.assertRaisesRegex(ValueError, "unknown example"):
            validate_inputs(self.bundle, "collapse")

    def test_schedule_length(self):
        self.bundle["negative-recipe.json"]["updates"].pop()
        with self.assertRaisesRegex(ValueError, "update schedule"):
            validate_inputs(self.bundle, "collapse", steps=1)

    def test_steps(self):
        for steps in (0, 97):
            with self.subTest(steps=steps), self.assertRaisesRegex(ValueError, "--steps"):
                validate_inputs(self.bundle, "collapse", steps=steps)

    def test_discovery_required(self):
        self.bundle["bilingual-outputs.jsonl"] = [
            r for r in self.bundle["bilingual-outputs.jsonl"] if r["case"] != "p02"]
        with self.assertRaisesRegex(ValueError, "discovery"):
            validate_inputs(self.bundle, "collapse")

    def test_missing_bundle_key(self):
        del self.bundle["transfer-prompts.json"]
        with self.assertRaisesRegex(ValueError, "missing"):
            validate_inputs(self.bundle, "collapse")


class RunnerRegression(unittest.TestCase):
    def setUp(self):
        self.bundle = json.loads(EXAMPLE.read_text())

    def test_validate_cli(self):
        for command in COMMANDS:
            with self.subTest(command=command):
                proc = subprocess.run([sys.executable, "-B", str(RUNNER), "validate-inputs",
                                       command, str(EXAMPLE)], capture_output=True, text=True)
                self.assertEqual(proc.returncode, 0, proc.stderr)
                self.assertIn("no model loaded", proc.stdout)

    def test_cli_rejects_bad_input_before_loading(self):
        with tempfile.TemporaryDirectory() as tmp:
            p = Path(tmp)
            file = p / "bad.json"
            file.write_text(json.dumps({"bilingual-outputs.jsonl": []}))
            with patch.object(sys, "argv", [str(RUNNER), "bilingual-base", tmp,
                                            str(p / "out.json"), "--inputs", str(file)]), \
                 patch.object(run, "model_and_tokenizer") as load, redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as exc:
                    run.main()
                self.assertEqual(exc.exception.code, 2)
                load.assert_not_called()

    def test_direct_cli_forwards_recipe_to_real_replay(self):
        # This executes run.py as __main__, the exact path that used to lose
        # REVIEWED_INPUTS. Stop at the first tensor operation, not after training.
        class ReachedTensorBoundary(Exception):
            pass

        recipe = self.bundle["negative-recipe.json"]
        first = recipe["examples"][0]
        expected = first["input_ids"] + first["negative_ids"][:-1]
        def stop(torch, model, ids):
            self.assertEqual(ids, expected)
            raise ReachedTensorBoundary

        def trace(frame, event, arg):
            if event == "call" and frame.f_code.co_name == "main" and frame.f_code.co_filename == str(RUNNER):
                frame.f_globals["model_and_tokenizer"] = lambda *_: (None, None, None)
            return trace

        for skip in (False, True):
            with self.subTest(skip_transfer=skip), tempfile.TemporaryDirectory() as tmp:
                args = [str(RUNNER), "collapse", tmp, str(Path(tmp) / "out.json"),
                        "--inputs", str(EXAMPLE), "--steps", "1"]
                if skip:
                    args.append("--skip-transfer")
                with patch.object(sys, "argv", args), patch.object(replay_collapse, "freeze_prefix", stop):
                    previous = sys.gettrace()
                    try:
                        sys.settrace(trace)
                        with self.assertRaises(ReachedTensorBoundary):
                            runpy.run_path(str(RUNNER), run_name="__main__")
                    finally:
                        sys.settrace(previous)

    def test_collapse_passes_transfer_and_writes_output(self):
        with tempfile.TemporaryDirectory() as tmp:
            output = Path(tmp) / "out.json"
            with patch.object(sys, "argv", [str(RUNNER), "collapse", tmp, str(output),
                                            "--inputs", str(EXAMPLE), "--steps", "1"]), \
                 patch.object(run, "model_and_tokenizer", return_value=(None, None, None)), \
                 patch.object(replay_collapse, "replay", return_value={"mock": True}) as replay:
                run.main()
            args = replay.call_args.args
            self.assertEqual(args[3:5], (1, True))
            self.assertEqual(args[5], self.bundle["negative-recipe.json"])
            self.assertEqual(args[6], self.bundle["bilingual-outputs.jsonl"])
            self.assertEqual(args[7], self.bundle["transfer-prompts.json"])
            self.assertEqual(json.loads(output.read_text()), {"mock": True})

    def test_invalid_thread_count_rejected_before_model_load(self):
        with tempfile.TemporaryDirectory() as tmp:
            with patch.object(sys, "argv", [str(RUNNER), "symbols", tmp,
                                            str(Path(tmp) / "out.json"), "--inputs", str(EXAMPLE),
                                            "--threads", "0"]), \
                 patch.object(run, "model_and_tokenizer") as load, redirect_stderr(io.StringIO()):
                with self.assertRaises(SystemExit) as exc:
                    run.main()
                self.assertEqual(exc.exception.code, 2)
                load.assert_not_called()

    def test_base_commands_forward_cases(self):
        calls = []
        def predicted(torch, model, tokenizer, inputs, penalty, limit):
            calls.append((len(inputs), penalty, limit))
            return [{"generated_ids": [55]} for _ in inputs]
        with patch.object(run, "encode", return_value=[1, 2]), patch.object(run, "verdicts", predicted):
            for command in ("symbols", "copy-symbols", "bilingual-base"):
                with self.subTest(command=command):
                    inputs = validate_inputs(self.bundle, command)
                    result = run.run_base(None, None, None, command, inputs)
                    self.assertTrue(all(len(rows) == 2 for rows in result.values()))
        self.assertEqual(len(calls), 6)


if __name__ == "__main__":
    unittest.main(verbosity=2)
