# Released data / Yayımlanan veri

| File | Scope |
|---|---|
| `runtime.json` | Public checkpoint, tokenizer and configuration identities, hashes and numerical settings. / Kamuya açık model ve çalışma ayarları. |
| `bilingual-outcomes.jsonl` | 56 paired-language observations with token counts, EOS and semantic ratings. Exact utterances and token sequences are withheld. / 56 vaka ölçümü. |
| `phrasing-comparison.json` | Three Turkish wording panels, aggregate observations. / İfade karşılaştırması. |
| `symbols.json` | Historical 24 X/Z outcomes and six selected rechecks with raw and processed score excerpts. A Y followed by text is encoded as `Y:`. / Tarihsel etiketler ve altı ham/işlenmiş skor sondası. |
| `copy-symbols.json` | Initial-token scores, lengths and EOS for seven separate copy variants. / Ayrı sembol vakası. |
| `negative-recipe.json` | Negative-only optimizer schedule, eligible positions and measurement metadata. Exact input and target sequences are withheld. / Eğitim çizelgesi ve konumlar. |
| `negative-trajectory.jsonl` | Raw score summaries for 97 measured time points. / 97 ölçüm adımı. |
| `direction-probes.json`, `layer-geometry.json` | Causal scores and layer-level geometry. Full hidden states are withheld. / Yön müdahalesi ve katman ölçümleri. |
| `eos-probes.json` | Raw EOS and continuation token-count diagnostics. / EOS ve devam ölçümleri. |
| `copy-probe-summary.json`, `attention-head-summary.json` | Prefix and head controls. / Kopya ve başlık kontrolleri. |
| `outcomes.jsonl` | 547 case records under 32 conditions. Exact output is retained only for an all-comma sequence. / 547 vaka sonucu. |
| `transfer-cases.json` | Eight held-out IDs and language labels. / Sekiz bağımsız doğrulama kimliği. |

Human and structured assessments are marked in the reports. Presence of EOS does not establish completion. See the [rights review](PROVENANCE.md).

## Separate 0.1.1 example

[Fresh synthetic smoke-test inputs](examples/README.md) are newly authored, not part of the historical evidence or its denominators. They contain no archived outputs or claimed model results. All files within `data/` are unchanged from v0.1.0.
