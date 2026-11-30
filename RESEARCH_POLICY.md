# Research and publication policy

## Evidence standards

1. Define the research question, hypotheses, outcomes, and evaluation criteria before interpreting experiments.
2. Record the exact model and revision, tokenizer, dataset provenance, software versions, hardware class, random seeds, inference configuration and training configuration where applicable.
3. Compare the unmodified baseline, affected condition, intervention, and appropriate negative or matched controls.
4. Report sample sizes, complete denominators, variation across runs, failures, and known sources of confounding. Separate exploratory from confirmatory tests.
5. Distinguish a reduction in an observed failure from recovery of the intended behavior. Evaluate unseen cases and unrelated capabilities for regressions.
6. State what the evidence establishes, what it does not establish, and alternative explanations. Do not present a single-model result as universal.
7. Prefer independent replication. Clearly label results that have not been independently reproduced or peer reviewed.

## Publication gate

Before any material is added to the public repository:

- Review the actual files and their provenance, rather than relying solely on a summary.
- Use a dedicated publication copy containing only approved, research-specific material.
- Exclude unrelated or confidential source code, private datasets, internal system details, private identifiers, credentials, account information, and personal data.
- Check code, outputs, datasets, figures, model references, weights, adapters, dependencies, and any quoted third-party content for redistribution rights and attribution obligations.
- Record permitted licenses, copyright notices, origin URLs and immutable versions or checksums in the study's provenance record.
- Remove or substitute material whose rights or safety for public release cannot be established.
- Verify that the released files match the stated results; provide reproduction instructions and integrity checks where practicable.
- Obtain maintainer approval of the reviewed release scope before making it public.

Do not treat a public branch, pull request, commit, release or issue as a staging area for confidential material. Git history and public copies may persist after deletion.

## Corrections and versions

Preserve dated corrections and label superseded findings. Record the version and evidence supporting each substantive change. A repository publication is not, by itself, a peer-reviewed scientific paper or evidence of priority or novelty.
