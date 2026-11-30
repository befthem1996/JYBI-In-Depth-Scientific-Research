# Reproduction guide

## Audit the released numerical evidence

From the study directory, run the standard-library verifier. It recomputes the published counts, the historical first-token penalty arithmetic, the training onset, the intervention controls and the repair outcomes. It requires no network access or model loading.

```sh
sha256sum -c SHA256SUMS
python3 -B reproduction/verify.py
python3 -B reproduction/test_runner.py
```

## Model reruns with local research inputs

The independent model code supports the pinned official checkpoint. The archived environment used Python 3.12, PyTorch 2.15.0+cpu, Transformers 4.57.6, float32 CPU inference, SDPA and greedy decoding. The model requires about 3.1 GB of storage before being loaded in FP32. Files are fetched directly from the official revision. Reruns require separately cleared inputs because exact historical prompts, generated text, and training token arrays are outside the release. New task material is a conceptual replication, with no expectation of identical tokens or weights.

```sh
python3.12 -m venv ../research-venv
. ../research-venv/bin/activate
python -m pip install 'torch==2.15.0+cpu' --index-url https://download.pytorch.org/whl/cpu
python -m pip install -r reproduction/requirements.txt
python -B reproduction/run.py fetch-model ../public-qwen
python -B reproduction/run.py check-model ../public-qwen
python -B reproduction/run.py symbols ../public-qwen ../symbols-rerun.json --inputs ../approved-inputs.json
python -B reproduction/run.py collapse ../public-qwen ../collapse-rerun.json --inputs ../approved-inputs.json
```

Populate the external JSON input bundle with the keys required by the requested command.

| Command | External JSON keys and fields |
|---|---|
| `symbols` | `symbols.json` is an object containing a `selected_rechecks` list with `case` and `user_prompt` per item. An optional `conditions` object records expected `generated_ids` by penalty. |
| `copy-symbols` | `copy-symbols.json` is a list of `case` and `user_prompt` objects. |
| `bilingual-base` | `bilingual-outputs.jsonl` is a JSON list with `arm`, `language`, `case` and `prompt` per item and optional `generated_ids` for comparison. The script runs only arm A. |
| `collapse` | `negative-recipe.json` follows the released settings and schedule with actual `input_ids` and `negative_ids` added to each training example and `input_ids` added to each measurement probe. For transfer also supply `bilingual-outputs.jsonl` as above, including the two discovery prompts p01 and p02 in Turkish, and a `transfer-prompts.json` list containing `case` and `user_prompt` for held inputs. Use `--skip-transfer` for the training trajectory alone. |

The historical replay used previously captured frozen-prefix tensors and its original batching. The standalone code recomputes those tensors. Exact convergence and step thresholds are not claimed. Historical adapter arms and complete head/EOS experiments can be checked against the released evidence and protocol summaries. The numerical verifier was run for v0.1.0. The standalone model paths had not been independently executed during that original publication preparation. Limited real-model smoke tests of the corrected v0.1.1 runner are recorded in CORRECTIONS.md.

## 0.1.1: fresh example and input validation

The correction fixes a command-line module state bug that lost valid external training data. It also checks required data fields, case identities, nonempty panels, token ranges, positions and schedule references before model loading.

Use the separate public example to exercise the interface:

```sh
python3 -B reproduction/run.py validate-inputs collapse examples/synthetic-smoke.json --steps 1
python3 -B reproduction/run.py validate-inputs bilingual-base examples/synthetic-smoke.json
python3 -B reproduction/run.py collapse ../public-qwen ../smoke-result.json --inputs examples/synthetic-smoke.json --steps 1 --skip-transfer
```

The example is not an exact historical replay: it uses new generic prompts and negative targets. No particular result is expected. See [example provenance](examples/README.md) and [correction status](CORRECTIONS.md). To regenerate it from the pinned local tokenizer, run `python3 -B reproduction/make_example_inputs.py ../public-qwen` and capture stdout in a fresh file outside the sealed package. The offline test suite exercises CLI routing and validation with mocked model calls; passing it does not establish scientific replication.
