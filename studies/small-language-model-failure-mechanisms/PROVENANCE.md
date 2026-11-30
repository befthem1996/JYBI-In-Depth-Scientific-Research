# Artifact provenance and rights

**Historical release 0.1.0 and reproducibility correction 0.1.1 · reviewed for publication by repository maintainer authorization.** The present publication authorizes these contributions to appear in this repository. It grants no open license. See the [repository policy](../../LICENSING.md). Independent scientific and rights review remains pending.

The reports and independent scripts were prepared for this research publication. Case-level and summarized numerical measurements derive from the study team's archived synthetic experiments. No named author is asserted without verified consent. The rights basis for including original text, scripts and curated numeric results is the maintainer’s authorization to publish them. Third-party model, code, dataset and paper references remain under their respective terms. No private project implementation, private study context, exact historical prompts, historical reference answers, historical free-text continuations, nontrivial historical emitted token sequences, weights, adapters or complete activation tensors are distributed here. The separate 0.1.1 example contains newly authored synthetic prompts, intentionally unsuitable target text and token IDs, not reconstructed archival content.

The pinned public Qwen checkpoint is licensed by its upstream contributors under Apache-2.0. Only its origin, immutable revision and checksums are recorded. Runtime commands can fetch from upstream. PyTorch is referenced under its upstream BSD-style terms. Transformers, Hugging Face Hub, Tokenizers and Safetensors are referenced under their upstream Apache-2.0 terms. Jinja2 is referenced under its upstream BSD-3-Clause terms ([version 3.1.6 license](https://github.com/pallets/jinja/blob/3.1.6/LICENSE.txt)). Software packages are not redistributed. The citations link to primary sources and contain no copied author code or supplied paper figures. [Qwen checkpoint license](https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct/blob/2e1fd397ee46e1388853d2af2c993145b0f1098a/LICENSE) · [PyTorch](https://github.com/pytorch/pytorch/blob/main/LICENSE) · [Transformers](https://github.com/huggingface/transformers/blob/main/LICENSE) · [Hub](https://github.com/huggingface/huggingface_hub/blob/main/LICENSE) · [Tokenizers](https://github.com/huggingface/tokenizers/blob/main/LICENSE) · [Safetensors](https://github.com/safetensors/safetensors/blob/main/LICENSE)

**Türkçe.** Yayın kapsamı özgün bilimsel raporlar, yeniden yazılmış araştırma kodları ve seçili sayısal kanıtlardır. Birebir metin, model dosyası ve ayrı kurum içi kayıtlar dağıtılmıyor. Bu sürüm yeni bir lisans vermiyor. Kaynak hakları ilgili kaynağın koşullarına tabi. Dosya doğrulaması [SHA-256 manifestinde](SHA256SUMS).

| File | Origin and transformation | Publication scope |
|---|---|---|
| DATA.md | Description written for version 0.1.0 | Measurement schemas and exclusions |
| README.md | New bilingual study index | Release navigation |
| REFERENCES.md | Original summaries and primary source URLs | Bibliography; no papers or author code redistributed |
| REPORT.en.md | Original English synthesis of reviewed archival observations | Scientific report |
| REPORT.tr.md | Original Turkish synthesis of reviewed archival observations | Scientific report |
| REPRODUCE.en.md | New documentation for the reviewed numerical release | Commands and external input schema |
| REPRODUCE.tr.md | New documentation for the reviewed numerical release | Turkish guide |
| RESEARCH_RECORD.md | Original record using the repository’s research structure | Configuration and evidence scope |
| SCREENING.md | Original summary of archival screening observations | Aggregate results; no model artifacts |
| data/attention-head-summary.json | Controlled head tests, numerical extraction | Discovery test measurements |
| data/bilingual-outcomes.jsonl | Paired language experiment, numerical extraction | 56 case summaries with no underlying utterances or token sequences |
| data/copy-probe-summary.json | Prefix probe experiment, numerical extraction | Forced-prefix counts and probabilities |
| data/copy-symbols.json | Synthetic copy experiment, numerical extraction | Initial-token scores and lengths for seven variants |
| data/direction-probes.json | Residual intervention, numerical extraction | Matched scores, concentrations and controls |
| data/eos-probes.json | Multilayer EOS intervention, numerical extraction | Selected logits and continuation lengths |
| data/layer-geometry.json | Residual geometry, numerical extraction | Layer-level norms and similarities |
| data/negative-recipe.json | Archived optimizer schedule and settings | Training metadata with exact inputs and targets omitted |
| data/negative-trajectory.jsonl | Negative-only replay, numerical extraction | 97 observed time points |
| data/outcomes.jsonl | Causal and fitted-weight studies, case-level extraction | 547 observations; punctuation-only mechanical samples |
| data/phrasing-comparison.json | Three wording panels, aggregate observations | Count comparison |
| data/runtime.json | Official pinned Qwen model metadata with locally checked hashes | Public identifiers and numerical configuration only |
| data/symbols.json | Historical X/Z tests and six selected rechecks | Labels and numerical scores; exact prompts and free text omitted |
| data/transfer-cases.json | Independent transfer test, scope metadata | Case IDs and language labels only |
| reproduction/replay_collapse.py | Standalone archival-method reconstruction written for this study | Original code using public APIs |
| reproduction/requirements.txt | Official project names with pinned versions | Dependency references, no software copies |
| reproduction/run.py | Standalone runner adapted for locally supplied research inputs | Original code using public APIs |
| reproduction/verify.py | Standalone numerical and file-integrity audit | Original code using the Python standard library |
| PROVENANCE.md, SHA256SUMS | Original release documentation and calculated hashes | Rights record and integrity metadata |

## 0.1.1 correction provenance

The archived numerical files are byte-for-byte unchanged. New material was written specifically for the public research repository and does not contain private project information. It adds no open license or third-party model files.

| File | Origin and scope |
|---|---|
| CORRECTIONS.md | Independent technical audit findings and version correction; not new scientific evidence |
| examples/README.md | New documentation explaining the conceptual test boundary |
| examples/synthetic-smoke.json | New generic prompts and deliberately unsuitable targets; derived token IDs from the pinned public tokenizer; archived public schedule/settings reused, no historical sequences or model answers |
| reproduction/input_bundle.py | Original schema validation for local inputs |
| reproduction/make_example_inputs.py | Original generator for the new example |
| reproduction/test_runner.py | Original offline regression tests; model calls are mocked |

Updated runner, verifier, dependency references and documentation are corrective changes to the original public files, not redistributions of upstream code. The maintainer has authorized the correction; no general license has been granted.
