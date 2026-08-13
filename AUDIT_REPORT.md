# Claim audit

## Decision

The six finite contracts are **VERIFIED_SCOPED** and the evidence-release gate
is **PASSED**. The strict universal paper-claim gate is **NOT_READY**: a
finite computational audit cannot establish the paper's universal
quantifiers. The independent checker reports `all_passed: true` and does not
import `campaign.py` or `mtr.py`.

## Claim-by-claim ledger

| Claim | Target | Producer | Independent check | Recorded evidence | Boundary |
| --- | --- | --- | --- | --- | --- |
| C1 | Theorem 2 safety for every task, including outliers | `repro/src/campaign.py::run_claim1` | `repro/src/independent_check.py::check_claim1` | 320 instances, 19,200 task evaluations, maximum normalized safety `1.215`, n-slope `-0.896` with 95% CI `[-0.964, -0.823]` | Exact orthogonal fixed-design Gaussian-sequence contracts; calibration seeds 0–19 and held-out seeds 20–59 |
| C2 | Theorem 2 adaptive inlier transfer without oracle inputs | `run_claim2` | `check_claim2` | 1,920 cases, including a 1,440-case `B`/delta/epsilon factorial; m-slope `-1.007`, n-slope `-1.000`, maximum normalized error `0.452` | Scalar diagonal covariance multiples and finite sweeps; no universal rate proof |
| C3 | One-sided balancedness without a minimum-eigenvalue lower bound | `run_claim3` and `_generalized_B` | `check_claim3` | Exact rank-deficient, severe-decay, paper-example, and disjoint-support cases; finite `B` and an infinite negative control | Constructive cases only; not every covariance family |
| C4 | Theorem 3 population-risk comparability and fallback | `run_claim4` and `_sigma_ball_projection` | `check_claim4` | Worst risk ratio over `nu` `1.000`; maximum normalized fallback gap `0.534`; projection checks pass | Bounded synthetic rare-coordinate fallback, not an estimated universal constant |
| C5 | Theorem 4 bounded-domain GLM safety and transfer | `run_claim5` and `_make_logistic_instance` | `check_claim5` | Joint m-slope `-1.020` versus independent-task slope `-0.012`; maximum safety `0.550`; transfer `0.647` | Bounded Hadamard logistic designs and a finite CPU-scale grid |
| C6 | Algorithm 1's unsquared prediction-space objective | `run_claim6` and `repro/src/mtr.py` | `check_claim6` | Prediction identity, ADMM/Huber/SciPy agreement, KKT checks, and positive squared-penalty negative control pass | Production solver specializes to simultaneously diagonal empirical covariances; identity is also checked on singular raw designs |

## Integrity checks

- The source snapshot hash matches the paper hash recorded in every claim
  contract.
- The independent checker recomputes raw metrics and checks claim-local
  contracts, fixed commands, negative controls, and implementation hashes.
- The formal Hugging Face receipt points to the scientific commit and records
  a successful CPU run.
- The v2 release candidate was downloaded and matched byte-for-byte against
  its manifest.
- The old root `outputs/verdict.json` is deliberately retained as a
  historical toy run. It reports 4/6 on the old judged surface and is not the
  authoritative v2 verdict.

## Status vocabulary

| Status | Meaning |
| --- | --- |
| `VERIFIED_SCOPED` | The finite contract and its independent checks pass within the stated scope |
| `FALSIFIED` | A contract-level counterexample passes its assumptions and breaks the target |
| `NOT_READY` | The evidence is insufficient for the stronger claim being asked |

No contract-level `FALSIFIED` result was found. The repository therefore
reports six `VERIFIED_SCOPED` finite contracts while keeping the stronger
universal gate `NOT_READY`.

## Reproduction entrypoint

Run:

```bash
uv sync --frozen
uv run --frozen python repro/src/verify_mtr.py
```

The generated summary and independent checker under
`.openresearch/artifacts/campaign_v2/` are the authoritative machine outputs.
