# Corrections / Düzeltmeler — v0.1.1

This update corrects reproducibility tooling and clarifies evidence boundaries. The archived study remains available at commit `774c530843164a3947e89d176e7390e9e1b719b6`. All files under `data/` remain byte-for-byte unchanged.

## Fixed defects

- **CLI training data routing:** Direct execution of `run.py` created two module instances; the external input mapping was set on `__main__` while replay imported `run`. A controlled test of the original path reproduced `KeyError: 'input_ids'` even with a populated input bundle. Inputs are now passed explicitly to replay, with no global mutable input mapping or fallback to redacted records.
- **Silent empty panels and malformed bundles:** Validate the schema and nonempty required cases, unique identifiers, token IDs, negative-token positions, schedule integrity and step count before loading a neural runtime. Added a standalone `validate-inputs` command.
- **Tokenizer dependency:** Declare Jinja2 explicitly because the chat template requires it.
- **Regression coverage:** Added offline tests of the four command paths, input rejection, and the exact former direct-CLI failure path. The replay data-routing test stops at the first neural operation; mocked calls are not training evidence.
- **New example:** Added a reproducibly generated, newly authored generic synthetic input bundle. Its source prompts and targets are distinct from the historical experiment. It reuses only public settings and the update schedule; it has no archived answers or claimed outcomes.

## Verification of corrected tooling

- 18 standard-library regression tests passed, including the exact former failure route; all six Python sources compiled.
- The complete official pinned model weight file (3,087,467,144 bytes) and tokenizer/configuration files passed the recorded checksums. PyTorch 2.15.0+cpu and Transformers 4.57.6 were used for actual CPU tests.
- The four model command paths ran on the new synthetic example: symbols and copy-symbols each generated two cases per repetition penalty; bilingual-base generated two Turkish and two English cases; collapse with `--steps 1 --skip-transfer` completed one optimizer update and emitted 12 score probes at each of two time points.
- A separate limited real-model transfer-path check (one training update, two held prompts, generation capped at two tokens by the local test harness) completed all six profiles for both direction-removal and base-injection arms. This was not a full 72-token, eight-case intervention run.
- All training and generation outputs in these limited checks were newly produced; they were used to confirm program execution, not scored as evidence of historical scientific claims. The full 96-step historical training and its original interventions were not independently reproduced.

## Audit scope and limits

An independent local review of the original release passed 28 SHA-256 checks, compilation of all three original Python files, and the numerical verifier; re-counted 547 distinct outcome records, 56 bilingual observations, 97 training snapshots, and checked consistency of selected probabilities, logits and ranks in 2,192 score summaries. The recorded public model configuration and tokenizer hashes match their pinned upstream files. The report's core numerical counts are consistent with the released evidence. This does not prove the historical data's underlying validity or establish independent scientific replication.

The archival chronology, exploratory model screens, exact eight-additional-token copying counts, and forced-first-token continuation include observations for which the released files do not contain sufficient underlying records to verify all details independently. Human-assigned semantic grades cannot be adjudicated without the actual utterances and scoring references. The historical training inputs, weights and complete activation states remain absent. No numerical outcomes were guessed or reconstructed to fill these gaps.

The rights policy remains unchanged; there is no repository-wide open license. No private project material or historical raw tasks are added.

## Türkçe

0.1.1, eski sonuçları değiştirmeden komut satırı hatasını ve eksik girdi doğrulamasını düzeltir. Tamamen yeni sentetik örnek, tarihsel deneyin tekrarı değildir. Sayısal tutarlılık denetimi, bağımsız sinirsel tekrar veya hakem değerlendirmesi anlamına gelmez. Arşivde doğrulanamayan ayrıntılar açıkça belirtilmiştir. Tarihsel veriler ve lisans politikası değiştirilmemiştir.
