# Can a small language model reliably use evidence from specialized components?

## Scientific objective

This research examined whether a small language model running locally could learn to use information from specialized components in its own decision-making. The central question was whether gains in access to evidence and internal decision scores would carry over to complete, naturally generated answers on tasks held out from training. The program also studied whether a learned system could contribute to recovery from component failures under external oversight.

## Hypotheses examined

- Learned coordination could improve the selection, timing and repeated use of evidence sources, and the model could use the retrieved information to reach better decisions.
- Changes in how evidence was presented, and training the model and its connections together, could improve the use of unfamiliar evidence without degrading existing skills.
- Current evidence, comparisons among competing interpretations and lessons from previous cases could improve conflict resolution and the expression of uncertainty.
- A shared form of communication could generalize to unseen combinations. Simultaneous input from several sources could also cause interference. These questions were evaluated separately.
- A learned recovery requester could help components return to service after a controlled failure. The evaluation distinguished the learned request, the authorized restart and the effect of a returning component on subsequent recovery.

## Scope and measurements

The program combined an archival review, controlled synthetic pilots and local language-model evaluations. Tested tasks included routing and retrieval, evidence that changed while the question stayed the same, conflicting or missing evidence, and naturally generated Turkish answers. Comparisons included frozen baselines, separately trained variants, guided joint learning and comparisons with individual connections disabled. Some studies used independent training runs. Narrow pilots also covered procedural media, speech and simulated scene control. Each study retained its own denominator and scoring rule.

## Results

| Study | Observation |
| --- | --- |
| Historical evidence-linking tests | First-answer-token accuracy rose from 65/204 to 189/204. Full answers on a separate, preselected 15-item English subset rose from 5/15 to 13/15. On 14 historical communication cases, both conditions scored 0/14. These archival results came from a different evaluation. |
| Controlled integration pilots | One synthetic test reached 56/56 with learned connections and 56/56 with a deterministic baseline. A limited prototype using externally scored decisions improved from 11/16 to 14/16 on a separate benchmark. Three native integration approaches each scored 3/16 on unseen tasks, matching the native baseline on that set. |
| Joint and guided training | The unmodified model scored 3/16 on new tasks and 11/16 on older tasks. The joint-training condition reached 4/16 on new tasks and 5/16 on older tasks. With guidance gradually withdrawn, scores were 2/16 and 6/16. None of these conditions got both answers right on any of eight paired evidence changes. |
| Learned retrieval and internal comparison | One narrow benchmark reached 32/32 correct routes and 16/16 correct re-queries. On a related 30-item benchmark an internal comparison scored 29/30 among supplied candidates and dropped to 25/30 with prior-case evidence disabled. In a separate intervention covering 12 cases, changing the evidence altered the internal choice in 10/12 and the first naturally generated token in 0/12. |
| Decision revision, prior lessons and semantic adaptation | One uncertainty decision changed in the expected direction in three repeated comparisons of a single case. On a later set, two independent runs scored 2/18 on the first token and 0/6 on short justified answers. Additional ways of supplying prior lessons and aligning representations produced 0/6 justified answers in the tested conditions. |
| Shared communication and conflicting evidence | In a held-out composition test, learned communication produced 0/27 correct retrieval steps across the evaluated variants. One structured Turkish communication condition reached 18/18 correct queries and 4/6 correct natural words on its respective tests. In a later joint evidence test, both independently trained conditions scored 1/18 on held-out Turkish cases and 0/9 on pairs requiring two correct decisions as evidence changed. In a separate training comparison, the best observed result was 4/24 natural decisions and 0/9 correct pairs. |
| Coordination and interference | Coordination was partly supported as a bottleneck in the tested system. The simultaneous-interference hypothesis remained inconclusive. Changes to order and timing affected some outputs but produced no consistent gain in complete answers in the small controlled comparison. |
| Final communication comparison | The reference produced 3/12 correct complete answers. Two alternative conditions scored 1/12 and 0/12 before training. Across two independent runs afterwards, the first scored 0/12 and 0/12, and the second 1/12 and 0/12. Both executed parallel requests. Neither answered both conditions correctly in either of the two evidence-change pairs. Median end-to-end times were about 36 seconds for the matched reference, 86 seconds for the first alternative and 42–50 seconds for the second under the measured conditions. |
| Fault recovery and multimodal pilots | The authorized chain-recovery pilot completed 4/4 cases with a learned requester and 4/4 with conventional restart. Disabling the returning component’s contribution left recovery unchanged at 4/4. The media and simulated-scene pilots established limited procedural behaviors. The program did not establish general media generation, real-time conversation or full multimodal integration. |

## Scientific conclusions and limitations

The program established that learned components can contribute causally to retrieval and can influence generation in individual cases. Across the tested conditions, high routing accuracy and strong internal candidate scores were poor predictors of reliable, evidence-sensitive complete answers. The strongest historical gains were specific to their tasks and endpoints. Declines on older tasks after some training variants limit claims of overall improvement. The final reference led the comparison, and no experimental condition met the program’s acceptance requirements for natural decisions.

Several held-out sets were small and drew on synthetic or narrowly scoped tasks. Benchmarks differed in prompts, language, scoring and model conditions, so their scores should not be pooled. First-token, internal-choice and full-answer measurements answer different questions. Format and output-length sensitivity affected some measurements. No customer-scale capacity, broad cross-language generalization or production readiness was established. This report is a limited public account of aggregate scientific outcomes. It does not disclose the materials required for independent reproduction.
