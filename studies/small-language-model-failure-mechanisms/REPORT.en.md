# Prompt echoing and behavioral collapse in small language models

**Version 0.1.0 · internally checked archival evidence · independent replication pending.** The experimental record covers November 2026. The central mechanistic experiments use the public Qwen2.5-Coder-1.5B-Instruct checkpoint. References to other variants below identify public comparators. This retrospective uses discovery, selected rechecks and held-out evaluation sets with different purposes. Counts are descriptive and each denominator belongs to its own study.

> **0.1.1 audit note:** The historical report is retained. Its released numerical record has been audited separately; this is not an independent model replication. The chronology and model screens also summarize archival observations for which individual raw records are not included. See [corrections](CORRECTIONS.md).

## Abstract

We investigated instruction echoing, unrelated symbols, punctuation loops, premature EOS and partial answers. A repetition penalty caused out-of-set choices at unchanged raw logits. A negative-only low-rank update created a shared late-residual direction that causally induced comma collapse. Removing the direction broke the comma-only sequence without restoring correct task completion. Isolated weight updates partially reversed the collapse, including recovery on some skill controls. They did not restore reliable communication on held-out tasks. The studies support multiple mechanisms and leave open the causes of general instruction echoing and missing information.

## 1. Chronology

| Period | Question and method | Outcome and status |
|---|---|---|
| 21–26 Nov | Audit elapsed-time failures, equivalent nominal test conditions, raw vs scored output and template-dependent echo spans. | Some early failures were measurement artifacts. Similarity-only results and historical system-conditioned responses are limited context. Their internal prompts and task records are outside this release. |
| 27 Nov | Replay communication and legitimate copying on a frozen public checkpoint. Compare prompt changes and low-rank training. Analyze public Base and Instruct weight geometry using projection norms and SVD. | On eight communication items the frozen model scored 0/8 correct with 6/8 echo-like errors. An early adapter reduced that count to 2/8 while correctness stayed 0/8. Static weight differences do not establish a causal circuit. |
| 27–28 Nov | Test model scale, copying heads, targeted ablation, matched controls and short rehabilitation. | Smaller/larger model comparisons were confounded by training, tokenizer and format. Two four-head ablations reduced an automated hit in discovery. Independent manually scored tasks still showed 3/6 instruction echoes and 0/6 correct in all three arms. In the broader ability assessment, the first ablation moved 17/96 → 15/96. |
| 28 Nov | Compare incremental and mixed copying curricula, identification vs execution, conceptual training, residual timing, branch movement and connectivity. | New communication was 2/12 baseline, 3/12 incremental and 2/12 mixed. New verbatim quotation was 1/6, 3/6 and 2/6. Conceptual pilot scores were 23/61 baseline and 22/61 in each trained arm. Most controlled residual and connection interventions left task success unchanged. Moving full blocks gave 7/18 vs 6/18 baseline and increased echo in the role subset from 1/8 to 3/8. |
| 28–29 Nov | Cross prompt format with public Base and Instruct. Vary communication training, source binding and order of operations. | Instruct with ChatML had 4/12 correct and 0/12 echoes. Instruct with plain completion had 0/12 correct and 2/12 echoes. Base with ChatML had 1/12 correct and 7/12 echoes. Base with plain completion had 5/12 correct and 0/12 echoes. Training data and prompt format are therefore confounded in naïve Base–Instruct comparisons. |
| 29 Nov | Separate internal choice, generation processor, EOS and subsequent explanation. Try context, label and residual controls. | Of 12 observed early stops, raw EOS was already first. Matched-prompt residual transfer changed the first answer label in 3/3 selected cases. An independent content-blind transfer left the initial token unchanged in 8/8 and produced 0/8 correct full comparisons. These cohorts must stay separate. |
| 30 Nov | Compare positive, negative and combined objectives, rehearsal and fitted order. Check frozen inference state, wording and language. | Modified unlikelihood-style training reached 16/32 from 8/32 baseline on a bounded held set. Negative-only training scored 0/32 and collapsed to commas. Positive then negative scored 0/16, versus 6/16 in the reverse order on a separate automated benchmark. The sequence arms had 48 optimizer updates, versus 24 in the combined arms. |
| 30 Nov | Record the negative training trajectory, transfer a direction, measure copying/EOS and fit four new low-rank arms. | Replaying the archived inputs reproduced all 24 adapter tensors. Forward transfer reproduced the comma symptom. Weight repair restored some controls while held-out communication stayed at 0/8. |

A 48-item Base pilot further tested training intended for healthy interaction. Baseline was 1/48 correct with 10/48 echoes. Direct-response supervision reached 3/48 correct with 3/48 echoes. Natural communication supervision reached 4/48 correct with 5/48 echoes. A condition-aware variant reached 3/48 correct with 2/48 echoes. Many Base runs hit the generation limit. These results do not establish that learning healthy communication creates echoing. Source/order controls likewise found omissions and format failures that could not be reduced to the wrong ordering alone.

## 2. Behavioral definitions and measurement

Prompt echo is reproduction of an operative request instead of carrying it out. Legitimate quotation, copying syntax, referring to a fact, and unintended continuation of source text are distinguished. Accuracy and regression are scored separately. Generated output starts after the padded prompt width. Raw scores precede generation processing. EOS is recorded independently of completeness and maximum-token truncation. Final-vocabulary projections at intermediate layers support localization and cannot by themselves prove information use.

Small sets, shared scenario families, deterministic decoding, model versions and differing scoring rules limit cross-study comparison. Results based on automatic annotation are identified. The bilingual panel uses archived semantic decisions from one reviewer. The later panel uses a mix of case-specific rules, structured checks and manual review. Ability controls are narrow. Correct code was assessed for its expected AST structure.

## 3. Runtime-induced symbols and EOS

Changing only repetition penalty from 1.1 to 1.0 on 24 X/Z conditions reduced Y-initial replies from 15/24 to 0/24 and increased correct choices from 7/24 to 18/24. The 15 include nine bare Y replies and six replies starting with Y followed by other text. Six previously Y-producing inputs were rerun and kept for causal diagnosis. At both penalties their initial raw score summaries are identical. In the 1.1 condition, X and Z were penalized when present in the prompt and Y took first place. Selection of six Y cases makes this unsuitable as a population rate. The historical 14 communication items remained 0/14 at both penalties. Operative instruction echo increased from 1/14 at 1.1 to 7/14 at 1.0. [Historical labels and raw/processed scores](data/symbols.json)

A separate Turkish exact-copy case began with token 56 (“Y”) even at penalty 1.0. The reference begins with token 86475 (“Ye”). Raw Y probabilities were roughly 0.330 and 0.339 in the base and adapted arms. Supplying the correct first token diagnostically let the adapted arm finish the text, while the base arm still stopped too soon. This separates the copy case from the historical X/Z processor effect. [Variants](data/copy-symbols.json)

No parameter or effective-matrix drift was observed during repeated, isolated greedy requests under the audited configurations. Small FP32 differences under batch changes did not change the tested tokens. Deliberate cache reuse and low-level tokenizer state could change logits or padding. These are configuration-dependent observations. Sampling state remains distinct.

## 4. Language, phrasing and copying

Under the same adapted arm, fully correct natural Turkish messages were 0/14, 1/14 and 2/14 across the original, rewritten and expanded wording panels. The expanded panel changes semantic context and constraints in addition to phrasing. Four separate runs used 14 Turkish–English paired scenarios.

| Arm and language | Full | Partial | Failed | Direct echo | Loop | Natural EOS |
|---|---:|---:|---:|---:|---:|---:|
| Base, Turkish | 0 | 12 | 2 | 4 | 2 | 11 |
| Base, English | 4 | 10 | 0 | 0 | 0 | 7 |
| Adapted, Turkish | 2 | 7 | 5 | 0 | 4 | 9 |
| Adapted, English | 3 | 11 | 0 | 0 | 0 | 8 |

Same-visible-text token splits changed 1/4 answers in a role-token intervention and 2/4 in an unrelated-token control. No full correct answer was restored. Copy-prefix interventions showed that one to five fixed input tokens can precede more freely generated copying. Three-token prefixes yielded at least eight additional exact tokens in 3/4 Turkish and 3/4 English base cases, and 1/4 Turkish and 4/4 English adapted cases. Head effects observed in discovery weakened on held-out prompts. Tested heads did not supply a general repair or a universal copying brake. [Per-case bilingual outcomes](data/bilingual-outcomes.jsonl) · [Wording counts](data/phrasing-comparison.json) · [Copy probes](data/copy-probe-summary.json)

## 5. Causal tests for comma collapse

In the negative-only arm, three late blocks have rank-eight updates on Q, V, O and MLP down projections, totaling 442,368 fitted parameters. The 96-update historical replay uses 14 selected synthetic training sequences. We sampled logits at 12 measurement positions over all 97 snapshots. Comma was initially low-ranked, then took first place at the free opening on steps 14 and 15 for two Turkish inputs and 20 and 21 for their English equivalents. By step 96, mean sampled entropy was 0.0117 nats vs 3.321 at step 0. Intended tokens and valid EOS could be suppressed.

A mean of matched C-minus-base late residual vectors was estimated from six positions in two discovery inputs. At held-out positions the base favored comma 0/15 with no injection and 12/15, 15/15 and 15/15 at doses of one-quarter, one-half and one. Sham and norm-matched controls remained 0/15. At half dose the complete generation on all eight test prompts consisted of 72 commas. Equal-norm control directions sometimes caused other degenerate loops. The experiment identifies a causal role for the fitted direction in selecting this specific symptom. Removing it stopped pure comma strings on 8/8 and yielded 0/8 fully correct. Temporary comma exclusion redirected generation to other punctuation and subword loops. [Training settings and schedule](data/negative-recipe.json) · [97 score snapshots](data/negative-trajectory.jsonl) · [Direction controls](data/direction-probes.json)

For an incomplete receipt message, the model could name the underlying fact in a separate question but stopped before citing it in the intended message. Its raw EOS probability reached 0.9855. A two-block continuation intervention reduced it to about 0.0002 and caused a comma loop. The injected direction and the negative-trained comma direction had cosine similarity about 0.018 at the last block. This behavior illustrates how different perturbations can converge on the same symptom. [EOS measurements](data/eos-probes.json) · [Layer geometry](data/layer-geometry.json)

## 6. Weight repair and regressions

Frozen generation was evaluated with no activation hooks or output filters. Each arm has 26 cases per penalty, of which eight are new communication items, ten historical communication items and eight skill controls.

| Arm | Full at 1.0 | Full at 1.1 | Verbatim copy/quotation out of 3 at each penalty |
|---|---:|---:|---:|
| A, base | 8/26 | 4/26 | 2, 2 |
| F, prior rehearsal | 9/26 | 5/26 | 2, 2 |
| C, negative only | 0/26 | 0/26 | 0, 0 |
| S, positive only | 6/26 | 5/26 | 2, 2 |
| P, positive plus negative | 4/26 | 5/26 | 0, 0 |
| M, P with offset regularization | 4/26 | 5/26 | 0, 0 |
| R, M-style training from C | 4/26 | 5/26 | 1, 1 |

For R, punctuation dominance fell from 26/26 to 0/26 at both penalties. Some English copying, calculation, logic and code recovered. No arm gave a fully correct answer on the eight new communication items at either penalty. With the higher penalty on R, two outputs entered other repetition loops. R remains below the base at 1.0. Separately, an exploratory auxiliary-target study and its supervised comparator both scored 3/8 on new communication. The auxiliary-target result did not establish superiority. [Case-level outcomes](data/outcomes.jsonl)

## 7. Claim boundaries and reproducibility

The late residual mechanism explains the collapse of one trained configuration. It does not establish a shared latent mechanism for all failures, a size threshold, or an across-model repair. The choice of comma remains specific to the investigated training run and model. Additional seeds and independent model families would be needed to assess frequency or generality. Further work would need natural complete answers, faithful source transfer and preservation of valid copying and EOS across independent task families.

The package provides a numerical audit, independently written rerun code, public checkpoint hashes and the negative-only update order. The v0.1.1 correction supplies separately authored synthetic smoke-test inputs, not the historical inputs. The exact eight-additional-token copy counts and the forced-first-token copy experiment in Sections 3–4 are archived observations; the released aggregate/variant files do not independently establish those counts or the forced-token continuation. Historical adapter weights, full activation tensors, and exact prompt, reference and generated answer texts are outside this release. The released numerical record is auditable offline. Model reruns require separately reviewed local inputs. The original replay relied on previously captured frozen inputs with different batching. The new runnable recipe recomputes those inputs, so bit-identical reproduction is not claimed. No new inference or fitting was run during the original v0.1.0 publication preparation. A limited newly authored input smoke test of the corrected runner was executed for v0.1.1; it is not historical experimental evidence. [Reproduction instructions](REPRODUCE.en.md) · [Bibliography and comparison to prior work](REFERENCES.md)
