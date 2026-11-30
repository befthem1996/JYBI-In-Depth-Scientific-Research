# Fresh synthetic smoke-test inputs

This example bundle is **newly authored and is not the historical research dataset**. It contains generic tasks, deliberately unsuitable target text and illustrative probes. It has no archived answers, personal or private project information, fitted weights or claims of reproduced scientific results. Only the published optimizer settings and update order are reused.

The token IDs are derived from the pinned public tokenizer. The generator in `../reproduction/make_example_inputs.py` verifies that tokenizer's hashes, then builds the bundle from the source prompts. The training and transfer prompts are distinct. The example can test the runner interface or support a conceptual follow-up; it does not establish that the historical thresholds, comma collapse, or accuracy rates will recur.

From the study directory:

```sh
python3 -B reproduction/run.py validate-inputs collapse examples/synthetic-smoke.json --steps 1
python3 -B reproduction/run.py collapse ../public-qwen ../smoke-result.json --inputs examples/synthetic-smoke.json --steps 1 --skip-transfer
```

The second command requires the dependencies and actual public checkpoint described in the reproduction guide. The exact one-update command was executed successfully with the pinned public model during the v0.1.1 correction. See [corrections](../CORRECTIONS.md) for the scope; no historical outcome was reproduced.

Türkçe: Bu örnek yeni, bağımsız sentetik girdilerden oluşur; tarihsel deneyin verisi veya yeniden üretildiğinin kanıtı değildir. Sonuçlar önceden verilmez. İlk komut modeli yüklemeden şemayı doğrular.
