# Status — D5Ijcnz1L9

## Current decision

- Overall repository status: **VERIFIED_SCOPED**
- Finite claim vector: **6/6 VERIFIED_SCOPED**
- Evidence-release gate: **PASSED**
- Strict universal paper-claim gate: **NOT_READY**
- External judge state: v2 candidate published and **awaiting judge**
- Current live score to report: **6/12** on the previous judged revision

The finite verdicts certify the committed machine contracts and their
independent checks. They do not certify the paper's universal theorem
quantifiers, arbitrary covariance families, or unrestricted reproduction.

## Paper and source contract

- Title: *Multi-task Linear Regression without Eigenvalue Lower Bounds:
  Adaptivity, Robustness, and Safety*
- Author: Seok-Jin Kim
- Official source: [arXiv:2605.17126v2](https://arxiv.org/abs/2605.17126)
- OpenReview identifier: `D5Ijcnz1L9`
- Paper-source snapshot:
  `https://ar5iv.labs.arxiv.org/html/2605.17126`
- Paper-source SHA-256:
  `c36d3ae1cfd7ce7a1125083361b632ff3f167bdd641b8f3746594707905e9d33`
- Source anchors: Algorithm 1, Assumption 1, GLM Assumption, Definition 1,
  Theorems 2–4.

## Claim vector

| Claim | Status | Primary producer | Independent check |
| --- | --- | --- | --- |
| C1 | `VERIFIED_SCOPED` | `campaign.py::run_claim1` | `independent_check.py::check_claim1` |
| C2 | `VERIFIED_SCOPED` | `campaign.py::run_claim2` | `independent_check.py::check_claim2` |
| C3 | `VERIFIED_SCOPED` | `campaign.py::run_claim3` | `independent_check.py::check_claim3` |
| C4 | `VERIFIED_SCOPED` | `campaign.py::run_claim4` | `independent_check.py::check_claim4` |
| C5 | `VERIFIED_SCOPED` | `campaign.py::run_claim5` | `independent_check.py::check_claim5` |
| C6 | `VERIFIED_SCOPED` | `campaign.py::run_claim6` and `mtr.py` | `independent_check.py::check_claim6` |

## Evidence completed

- Campaign v2 runs on held-out seeds 20–59, excluding calibration seeds 0–19.
- Claim 1 covers 320 instances and 19,200 task evaluations across full-rank,
  rank-deficient, decaying, finite-balancedness, and infinite-balancedness
  geometries.
- Claim 2 covers 1,920 instances, including a 1,440-case factorial over
  `B`, epsilon, and delta relative to the displayed Theorem 2 rate.
- Claim 3 uses exact generalized-eigenvalue and nullspace support checks.
- Claim 4 checks worst PSD directions, projection monotonicity, and a
  bounded missing-support fallback.
- Claim 5 checks a joint bounded-domain logistic objective and an independent
  per-task negative control.
- Claim 6 checks the prediction-space identity on singular raw designs and
  solver agreement among ADMM, the Huber reduction, and independent SciPy.
- Every claim has a machine contract, source audit, method, limitations,
  verifier output, independent checker, negative control, and raw evidence
  under `.openresearch/artifacts/campaign_v2/`.
- The formal Hugging Face `cpu-upgrade` receipt is stored at
  `provenance/formal_hf_run_v2.json`.

## External publication state

The previous Space revision
`841c71e9cae14bcef83c6ec1451e1e5f95443796` received six `TOY` verdicts
(`6/12`) because the judge could not see the implementation and detailed
outputs. The v2 candidate at
`615f505cbe34e903ab2532a11d4fc3c6c2135034` embeds the source and evidence and
was independently downloaded and hash-checked. It is awaiting a later judge
evaluation; no improved score is claimed.

## Boundaries

- Theorem verdicts are finite contract checks, not formal proofs.
- Claims 1 and 2 use an exact orthogonal fixed-design Gaussian-sequence
  representation and do not cover every non-orthogonal design.
- The general production solver specializes to simultaneously diagonal
  empirical covariances; Claim 6 separately checks the objective identity on
  arbitrary singular raw designs.
- Claim 1's threshold was calibrated on seeds 0–19 and validated on disjoint
  seeds 20–59.
- Claim 2's direct factorial uses scalar diagonal covariance multiples.
- Claim 4's fallback isolates a bounded rare-coordinate mechanism rather than
  estimating an unknown universal constant.
- Claim 5 uses bounded Hadamard logistic designs with a finite CPU-scale grid.
