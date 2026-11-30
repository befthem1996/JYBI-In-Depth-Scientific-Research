# Research record

- **Title** · Failure mechanisms in small language models.
- **Version** · 0.1.1; original archival release 0.1.0, 30 November 2026.
- **Status** · Archival experimental results, internally checked. No independent replication or peer review is claimed.
- **Contributors** · No individual attribution is asserted without verified consent.
- **Question** · Which observed failures are caused by decoding and which are explained by learned internal changes?
- **Hypotheses** · A decoder can change a choice while raw logits remain stable. An offset learned under the tested negative-only regime can be sufficient for the observed comma collapse. A shared cause for all failures remains unconfirmed.
- **Configuration** · Public Qwen2.5-Coder-1.5B-Instruct at the [exact revision and generation settings](data/runtime.json), CPU FP32 and SDPA. Greedy production is used in the main panels. The [training recipe](data/negative-recipe.json) records seed, schedule and low-rank settings. Cases are synthetic and the study distinguishes discovery, selected replay and held-out comparisons.
- **Evidence** · Raw versus processed scores across both repetition penalties, named intervention and matched control conditions, source- and role-sensitive task success, EOS and genuine ability regressions. [English report](REPORT.en.md) · [Türkçe rapor](REPORT.tr.md)
- **Reproduction and exclusions** · Released numerical evidence is independently auditable without weights. Neural reruns require separately cleared local inputs. [Reproduction](REPRODUCE.en.md) · [Rights](PROVENANCE.md) · [Manifest](SHA256SUMS)
- **Version history** · 0.1.0 initial archival release; 0.1.1 runner correction, validation, regression tests and new synthetic example. See [corrections](CORRECTIONS.md). Historical measurements and negative results preserved.
