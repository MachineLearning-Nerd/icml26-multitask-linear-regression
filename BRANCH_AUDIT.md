# Branch audit

## Final branch vocabulary

The repository uses nine purpose-based public branches. The historical source
ref is shown for traceability; it is not part of the final remote vocabulary.

| Final branch | Historical source ref | Responsibility |
| --- | --- | --- |
| `main` | `master` | Reader-facing README, status, evidence, reports, metadata, and notebook |
| `baseline/judged-4-12` | `orx/judged-4-12-baseline-with-locked-uv-environment` | Reproduction of the historical judged baseline |
| `research/faithful-seminorm` | `orx/faithful-seminorm-solver-and-direct-claim-contra` | Unsquared solver and initial direct contracts |
| `research/theory-sized-q` | `orx/theory-sized-q-and-adversarial-pooling-control` | Source-compliant q and adversarial pooling control |
| `research/held-out-validation` | `orx/held-out-constants-and-analytic-negative-control` | Held-out constants and analytic negative control |
| `release/durable-v1` | `orx/durable-evidence-and-publication-artifacts` | First durable evidence and Space candidate |
| `research/judge-visible-v2` | `orx/judge-visible-implementation-and-full-transfer-r` | Full source visibility and strengthened Claim 2 |
| `release/durable-v2` | `orx/durable-v2-candidate-with-hf-cpu-receipt` | Current judge-visible release and formal receipt |
| `release/claim-campaign` | `publication/claim-campaign-20260723` | Earlier claim-campaign checkpoint |

`main` is the canonical reader entrypoint. Research branches preserve
development checkpoints, and release branches preserve evidence checkpoints.
They are not competing interpretations of the paper.

## Identity policy

Approved repository commits use:

```text
MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>
```

The history cleanup covers every commit reachable from the nine final local
branches. No co-author or tool-signature lines are added.

## Required remote invariants

- Owner: `MachineLearning-Nerd`
- Repository: `icml26-multitask-linear-regression`
- Default branch: `main`
- Public branch count: `9`
- Legacy refs absent: `master`, all `orx/*`, and
  `publication/claim-campaign-20260723`
- All nine branch tips are pushed and readable
- `README.md`, `STATUS.md`, `SOURCE_MANIFEST.md`, `AUDIT_REPORT.md`, and
  `publication_gate.json` are present on `main`

## Verified remote state

The GitHub API and `git ls-remote` checks completed on 2026-08-14:

- Repository URL:
  https://github.com/MachineLearning-Nerd/icml26-multitask-linear-regression
- Default branch: `main`
- Remote branch count: `9`
- Remote HEAD: `refs/heads/main`
- Legacy refs found: none
- Local and remote branch tips agree for all nine branches
- Reachable commit author and committer identities: only
  `MachineLearning-Nerd <MachineLearning-Nerd@users.noreply.github.com>`
