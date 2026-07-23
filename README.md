# Repro — Multi-task Linear Regression without Eigenvalue Lower Bounds

> **Reproduction status (2026-07-23):** all six paper claims are `VERIFIED`
> under explicit finite machine contracts on held-out local-CPU evidence. This
> is not a new judge verdict: the latest live assessment remains **4/12** at
> judged revision `d1b760f8924ad96e1cdebe531b9cd89ceadbc8fb`. The additive
> evidence is published to the existing
> [Hugging Face Space](https://huggingface.co/spaces/DineshAI/D5Ijcnz1L9)
> at revision `841c71e9cae14bcef83c6ec1451e1e5f95443796` and is awaiting
> live-judge evaluation.

[![Open in molab](https://marimo.io/molab-shield.svg)](https://molab.marimo.io/github/MachineLearning-Nerd/icml26-repro-D5Ijcnz1L9-multitask-regression/blob/master/notebooks/multitask_regression_reproduction.py)

This project reproduces the six anchored claims in
[arXiv:2605.17126](https://arxiv.org/abs/2605.17126): universal in-sample
safety, adaptive inlier transfer, one-sided balancedness without eigenvalue
floors, population-risk transfer and fallback, the bounded-domain GLM extension,
and Algorithm 1's unsquared joint prediction-space objective.

The strongest quantitative check is Claim 2. The paper displays inverse
dependence on both task count and samples per task; the held-out observations
are an `m` slope of **−1.007** (95% CI −1.064, −0.942) and an `n` slope of
**−1.000** (95% CI −1.045, −0.951). Claim 1 evaluates every task across 320
rank-deficient, decaying, finite-`B`, and infinite-`B` instances; its worst
error is **1.215×** the displayed safety rate under a predeclared 1.25 ceiling.

The campaign replaces the judged squared penalty with the paper's unsquared
seminorm and cross-checks ADMM, the exact Huber reduction, and SciPy. It uses an
exact Gaussian-sequence representation of orthogonal fixed-design regression
(`m=60`, `d=40`, `n∈{200,800}`) and bounded Hadamard logistic designs
(`d=16`, `n=512`, `m≤40`). These are finite CPU-scale direct tests, not a claim
of a formal proof or unrestricted full-scale replication.

- [Illustrated claim-by-claim report](reports/claim-by-claim-reproduction/report.md)
- [Self-contained marimo tutorial](notebooks/multitask_regression_reproduction.py)
- [Machine contracts and raw evidence](.openresearch/artifacts/campaign_v1)

## Experiment log

| Branch / experiment | Purpose or change | Exact run command | Assessment / outcome | Compute |
|---|---|---|---|---|
| `master` | Public README, report, and notebook | Not run as an experiment (publication surface) | Presentation only | — |
| [`orx/judged-4-12-baseline-with-locked-uv-environment`](https://github.com/MachineLearning-Nerd/icml26-repro-D5Ijcnz1L9-multitask-regression/tree/orx/judged-4-12-baseline-with-locked-uv-environment) | Freeze the judged implementation and lock Python/dependencies | `uv run --frozen python repro/src/verify_mtr.py` | Historical output reproduced; live judge remains 4/12 | local CPU, 10 s |
| [`orx/faithful-seminorm-solver-and-direct-claim-contra`](https://github.com/MachineLearning-Nerd/icml26-repro-D5Ijcnz1L9-multitask-regression/tree/orx/faithful-seminorm-solver-and-direct-claim-contra) | Implement the unsquared objective and six direct contracts | `uv run --frozen python repro/src/verify_mtr.py` | Fail-closed: Claims 1–2 blocked; Claims 3–6 verified | local CPU, 35 s |
| [`orx/theory-sized-q-and-adversarial-pooling-control`](https://github.com/MachineLearning-Nerd/icml26-repro-D5Ijcnz1L9-multitask-regression/tree/orx/theory-sized-q-and-adversarial-pooling-control) | Instantiate source-compliant `q` and strengthen pooling control | `uv run --frozen python repro/src/verify_mtr.py` | Fail-closed: two contract-calibration issues remained | local CPU, 35 s |
| [`orx/held-out-constants-and-analytic-negative-control`](https://github.com/MachineLearning-Nerd/icml26-repro-D5Ijcnz1L9-multitask-regression/tree/orx/held-out-constants-and-analytic-negative-control) | Validate on disjoint seeds 20–59 and use an analytic aligned-outlier negative | `uv run --frozen python repro/src/verify_mtr.py` | Six `VERIFIED`; independent checker `PASS` | local CPU, 55 s |
| [`orx/durable-evidence-and-publication-artifacts`](https://github.com/MachineLearning-Nerd/icml26-repro-D5Ijcnz1L9-multitask-regression/tree/orx/durable-evidence-and-publication-artifacts) | Add the report, notebook, protected Space subset, and text-only release manifests | `uv run --frozen python repro/src/verify_mtr.py` | Cumulative six-claim and release gate `PASS`; candidate published at HF revision `841c71e9…` and awaiting judge | local CPU, 40 s |

The same repository-level `.venv`, Python 3.12.11 pin, `pyproject.toml`, and
`uv.lock` are used throughout. No GPU or paid Hugging Face compute was used;
campaign compute cost was $0.

## Run locally

```bash
uv sync --frozen
uv run --frozen python repro/src/verify_mtr.py
```

To explore the embedded tutorial without regenerating formal evidence:

```bash
uv run --frozen marimo edit notebooks/multitask_regression_reproduction.py
uv run --frozen marimo run notebooks/multitask_regression_reproduction.py
```

OpenReview: [`D5Ijcnz1L9`](https://openreview.net/forum?id=D5Ijcnz1L9).
