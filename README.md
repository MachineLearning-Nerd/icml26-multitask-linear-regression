# ICML 2026 reproduction: Multi-task Linear Regression

This repository is an independent reproduction audit of [*Multi-task Linear
Regression without Eigenvalue Lower Bounds: Adaptivity, Robustness, and
Safety*](https://arxiv.org/abs/2605.17126) by Seok-Jin Kim. The paper studies
robust multi-task linear regression with contaminated tasks and replaces
taskwise eigenvalue lower bounds with a relative balancedness condition.

## Paper and current status

- Paper: [arXiv:2605.17126v2](https://arxiv.org/abs/2605.17126) ·
  [official PDF](https://arxiv.org/pdf/2605.17126)
- OpenReview: [D5Ijcnz1L9](https://openreview.net/forum?id=D5Ijcnz1L9)
- Author: Seok-Jin Kim
- Venue: accepted at ICML 2026, according to the current arXiv record
- Evidence status: **VERIFIED_SCOPED** — all six finite machine contracts pass.
- Evidence-release gate: **PASSED**.
- Strict universal paper-claim gate: **NOT_READY**. Finite experiments and
  exact submodel checks do not prove universally quantified theorems.

The latest visible campaign is v2. Its six finite-contract verdicts are not a
new live judge score. The previous judged Space revision received six `TOY`
verdicts (`6/12`) because the implementation and detailed outputs were not
visible. The judge-visible v2 candidate is published at
`DineshAI/D5Ijcnz1L9`, revision
`615f505cbe34e903ab2532a11d4fc3c6c2135034`, and remains **awaiting judge**.
No score increase is claimed until a later judge evaluates that revision.

## Claim ledger

| Claim | Paper target | How the evidence is produced | Verdict |
| --- | --- | --- | --- |
| C1 | Theorem 2 universal in-sample safety for every task, including outliers. | `repro/src/campaign.py::run_claim1` solves the unsquared prediction-space objective in an exact orthogonal fixed-design Gaussian-sequence representation across four covariance regimes; `repro/src/independent_check.py::check_claim1` recomputes held-out counts, thresholds, slopes, and controls. | **VERIFIED_SCOPED** — 320 held-out instances, 19,200 task evaluations, worst normalized safety `1.215`, n-slope `-0.896` (95% CI `[-0.964,-0.823]`). |
| C2 | Theorem 2 adaptive inlier transfer rate without knowing `epsilon`, `delta`, or the inlier set. | `run_claim2` evaluates m/n scaling and a complete displayed-rate factorial; the independent checker recomputes all rate components and verifies no oracle inputs. | **VERIFIED_SCOPED** — 1,920 cases, including 1,440 direct `B/delta/epsilon` cases; m-slope `-1.007`, n-slope `-1.000`, worst normalized error `0.452`. |
| C3 | Assumption 1 one-sided balancedness can hold without an eigenvalue lower bound. | `run_claim3` and `_generalized_B` compute exact generalized-eigenvalue constants with nullspace support checks on rank-deficient, severe-decay, paper-example, and disjoint-support controls. | **VERIFIED_SCOPED** — finite `B` values include `1`, `1`, and `8/3` while `rho` is zero or `1e-8`; disjoint support correctly gives `B=infinity`. |
| C4 | Theorem 3 population-risk comparability and intrinsic-dimension fallback. | `run_claim4` checks worst-direction PSD comparability, Sigma-ball projection, and a bounded rare-coordinate fallback when `nu=infinity`; the independent checker recomputes raw cases. | **VERIFIED_SCOPED** — worst risk ratio over `nu` is `1.000`; maximum normalized fallback gap is `0.534`. |
| C5 | Theorem 4 bounded-domain GLM safety and transfer. | `run_claim5` uses bounded Hadamard logistic designs and the joint Algorithm 1 objective; independent per-task logistic regression is a negative control. | **VERIFIED_SCOPED** — joint m-slope `-1.020` versus independent-task slope `-0.012`; maximum normalized safety `0.550`, transfer `0.647`. |
| C6 | Algorithm 1 is the unsquared, prediction-space, matrix-weighted joint objective. | `run_claim6` and `mtr.py` check the singular-design prediction identity, positive homogeneity, ADMM/Huber/SciPy agreement, KKT residuals, and a squared-penalty negative control. | **VERIFIED_SCOPED** — all solver and identity checks pass; the squared control has a positive objective gap. |

The authoritative current evidence is under
[`.openresearch/artifacts/campaign_v2`](.openresearch/artifacts/campaign_v2).
The machine-readable release summary is
[`publication_gate.json`](publication_gate.json). The root
[`outputs/verdict.json`](outputs/verdict.json) is a historical toy run from the
old judged surface and must not be used as the current six-claim verdict.

## Reproduce

Use the locked Python 3.12 environment:

```bash
uv sync --frozen
uv run --frozen python repro/src/verify_mtr.py
```

The command regenerates the campaign-v2 contracts, raw CSV/JSON evidence,
negative controls, per-claim verifier outputs, independent checks, report
artifacts, and the release gate. The formal receipt records a successful
Hugging Face `cpu-upgrade` run with no GPU use. To inspect the self-contained
tutorial:

```bash
uv run --frozen marimo edit notebooks/multitask_regression_reproduction.py
uv run --frozen marimo run notebooks/multitask_regression_reproduction.py
```

## Branch guide

The final public branch vocabulary is purpose-based:

| Final branch | Historical source | Purpose |
| --- | --- | --- |
| [`main`](https://github.com/MachineLearning-Nerd/icml26-multitask-linear-regression/tree/main) | `master` | Canonical README, evidence, reports, release metadata, and notebook |
| [`baseline/judged-4-12`](https://github.com/MachineLearning-Nerd/icml26-multitask-linear-regression/tree/baseline/judged-4-12) | `orx/judged-4-12-baseline-with-locked-uv-environment` | Historical locked judged baseline |
| [`research/faithful-seminorm`](https://github.com/MachineLearning-Nerd/icml26-multitask-linear-regression/tree/research/faithful-seminorm) | `orx/faithful-seminorm-solver-and-direct-claim-contra` | Faithful unsquared solver and initial direct contracts |
| [`research/theory-sized-q`](https://github.com/MachineLearning-Nerd/icml26-multitask-linear-regression/tree/research/theory-sized-q) | `orx/theory-sized-q-and-adversarial-pooling-control` | Source-compliant q and stronger negative controls |
| [`research/held-out-validation`](https://github.com/MachineLearning-Nerd/icml26-multitask-linear-regression/tree/research/held-out-validation) | `orx/held-out-constants-and-analytic-negative-control` | Disjoint-seed validation and analytic pooling control |
| [`release/durable-v1`](https://github.com/MachineLearning-Nerd/icml26-multitask-linear-regression/tree/release/durable-v1) | `orx/durable-evidence-and-publication-artifacts` | First durable evidence and Space candidate |
| [`research/judge-visible-v2`](https://github.com/MachineLearning-Nerd/icml26-multitask-linear-regression/tree/research/judge-visible-v2) | `orx/judge-visible-implementation-and-full-transfer-r` | Full source visibility and complete Claim 2 rate factorial |
| [`release/durable-v2`](https://github.com/MachineLearning-Nerd/icml26-multitask-linear-regression/tree/release/durable-v2) | `orx/durable-v2-candidate-with-hf-cpu-receipt` | Current judge-visible release candidate and formal compute receipt |
| [`release/claim-campaign`](https://github.com/MachineLearning-Nerd/icml26-multitask-linear-regression/tree/release/claim-campaign) | `publication/claim-campaign-20260723` | Earlier claim-campaign publication checkpoint |

`main` is the reader-facing surface. The research and release branches are
historical evidence checkpoints, not competing claims. The final remote must
contain these nine branches only; no `master`, `orx/*`, or legacy
`publication/*` refs remain.

## Repository map

- `repro/src/campaign.py` — six claim producers and machine contracts.
- `repro/src/independent_check.py` — checker that does not import the campaign
  or estimator implementation.
- `repro/src/mtr.py` — estimator, prediction-space seminorm, and solver code.
- `repro/src/verify_mtr.py` — locked end-to-end entrypoint.
- `.openresearch/artifacts/campaign_v2/` — contracts, raw evidence, verifier
  outputs, negative controls, limitations, and summary.
- `reports/claim-by-claim-reproduction/` — illustrated audit and release report.
- `provenance/` — paper-source hash, formal compute receipt, and live-judge
  records.
- `release/` — text-only Hugging Face candidate, manifests, and release gate.
- `.trackio/logbook/` — experiment overview and collection-facing status.

## Citation

```bibtex
@article{kim2026multitask,
  title   = {Multi-task Linear Regression without Eigenvalue Lower Bounds:
             Adaptivity, Robustness, and Safety},
  author  = {Kim, Seok-Jin},
  journal = {arXiv preprint arXiv:2605.17126},
  year    = {2026},
  url     = {https://arxiv.org/abs/2605.17126}
}
```

## Thank you

Thank you to Seok-Jin Kim for making the paper and its mathematical claims
available for independent study. This repository is maintained by
`MachineLearning-Nerd` as a transparent reproduction audit and is not
affiliated with or endorsed by the author.
