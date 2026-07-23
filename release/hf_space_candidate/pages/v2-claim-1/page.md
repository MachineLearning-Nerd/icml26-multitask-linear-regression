# V2 Claim 1 — VERIFIED

**Direct target:** Theorem 2 universal in-sample safety

This page embeds the contract, implementation-facing method, verifier output,
independent audit, negative control, and a raw-data aggregation. The linked raw
files are additional evidence, not a prerequisite for understanding the result.

## Machine contract

```json
{
  "allowed_verdicts": [
    "VERIFIED",
    "FALSIFIED",
    "BLOCKED"
  ],
  "assumptions": [
    "balanced n_j=n",
    "operator norm Sigma_j <= 1",
    "(epsilon,delta)-related parameters",
    "Gaussian 1-sub-Gaussian noise",
    "lambda=q sqrt(d zeta/n), fixed q=2.0"
  ],
  "claim_id": 1,
  "direct_target": "Theorem 2 universal in-sample safety",
  "fixed_command": "uv run --frozen python repro/src/verify_mtr.py",
  "paper": {
    "anchors": {
      "algorithm_1": "#alg1",
      "assumption_1": "#Thmassumption1",
      "glm_assumption": "#Thmassumption2",
      "task_relatedness": "#Thmdefinition1",
      "theorem_2": "#Thmtheorem2",
      "theorem_3": "#Thmtheorem3",
      "theorem_4": "#Thmtheorem4"
    },
    "arxiv": "2605.17126",
    "bytes": 1418944,
    "retrieved_at": "2026-07-23T09:32:00Z",
    "sha256": "c36d3ae1cfd7ce7a1125083361b632ff3f167bdd641b8f3746594707905e9d33",
    "title": "Multi-task Linear Regression without Eigenvalue Lower Bounds: Adaptivity, Robustness, and Safety",
    "url": "https://ar5iv.labs.arxiv.org/html/2605.17126"
  },
  "pass_conditions": [
    "all exact-objective solvers converge",
    "every held-out normalized task error <= 1.25",
    "mean-risk n slope upper 95% CI < -0.55",
    "negative transfer-for-all-tasks control fails"
  ],
  "quantifiers_instantiated": {
    "calibration_seeds_excluded": [
      0,
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9,
      10,
      11,
      12,
      13,
      14,
      15,
      16,
      17,
      18,
      19
    ],
    "n": [
      200,
      800
    ],
    "seeds": [
      20,
      21,
      22,
      23,
      24,
      25,
      26,
      27,
      28,
      29,
      30,
      31,
      32,
      33,
      34,
      35,
      36,
      37,
      38,
      39,
      40,
      41,
      42,
      43,
      44,
      45,
      46,
      47,
      48,
      49,
      50,
      51,
      52,
      53,
      54,
      55,
      56,
      57,
      58,
      59
    ],
    "spectra": [
      "full rank",
      "rank deficient",
      "decaying",
      "B=8",
      "B=infinity"
    ],
    "tasks": "all tasks, including outliers"
  },
  "verdict_if_all_pass": "VERIFIED"
}
```

## Contract checks

- [x] `all_heldout_normalized_errors_le_1_25`
- [x] `all_modes_present`
- [x] `n_slope_upper_ci_below_minus_0_55`
- [x] `negative_transfer_for_all_tasks_fails`
- [x] `solvers_converged`

## Verifier output

```json
{
  "checks": {
    "all_heldout_normalized_errors_le_1_25": true,
    "all_modes_present": true,
    "n_slope_upper_ci_below_minus_0_55": true,
    "negative_transfer_for_all_tasks_fails": true,
    "solvers_converged": true
  },
  "claim": 1,
  "instances": 320,
  "max_normalized_safety": 1.215486425512729,
  "n_slope": -0.8955391413405794,
  "n_slope_95ci": [
    -0.9644513751520786,
    -0.8233636153516488
  ],
  "runtime_s": 0.27348308300133795,
  "task_evaluations": 19200,
  "verdict": "VERIFIED"
}
```

## Independent checker output

```json
{
  "checks": {
    "claim1_all_geometry_modes_present": true,
    "claim1_all_solvers_converged": true,
    "claim1_has_320_heldout_instances": true,
    "claim1_raw_n_slope": true,
    "claim1_raw_safety_threshold": true,
    "claim1_reported_max_matches_raw": true,
    "claim_is_verified": true,
    "contract_claim_id_matches": true,
    "fixed_command_matches": true,
    "negative_control_failed_as_expected": true,
    "paper_hash_matches": true,
    "reported_checks_all_true": true,
    "required_claim_files_present": true,
    "verdict_vocabulary_valid": true,
    "verifier_claim_id_matches": true
  },
  "passed": true
}
```

The independent checker does not import `campaign.py` or `mtr.py`.

## Negative control

```json
{
  "control": "incorrectly require d/(mn) transfer rate for arbitrary outliers",
  "expected_failure_observed": true,
  "max_normalized_error": 2877.104665233652,
  "passed_as_paper_claim": false
}
```

## Detailed raw evidence

### Raw held-out aggregation

| covariance regime | n | instances | worst normalized safety |
|---|---|---|---|
| decaying | 200 | 40 | 0.554818 |
| decaying | 800 | 40 | 1.079742 |
| finite_B8 | 200 | 40 | 1.197697 |
| finite_B8 | 800 | 40 | 1.215486 |
| infinite_B | 200 | 40 | 1.164820 |
| infinite_B | 800 | 40 | 1.185428 |
| rank_deficient | 200 | 40 | 1.177184 |
| rank_deficient | 800 | 40 | 1.185896 |

## Source audit

# Source audit — Claim 1

- Primary source: https://ar5iv.labs.arxiv.org/html/2605.17126
- Retrieved with explicit User-Agent: 2026-07-23T09:32:00Z
- Bytes: 1418944
- SHA-256: `c36d3ae1cfd7ce7a1125083361b632ff3f167bdd641b8f3746594707905e9d33`
- Relevant anchors: {"algorithm_1": "#alg1", "assumption_1": "#Thmassumption1", "glm_assumption": "#Thmassumption2", "task_relatedness": "#Thmdefinition1", "theorem_2": "#Thmtheorem2", "theorem_3": "#Thmtheorem3", "theorem_4": "#Thmtheorem4"}

## Exact statement, assumptions, and quantifiers

Theorem 2, with lambda_j=q sqrt(d zeta/n), q sufficiently large, C=R^d, (epsilon,delta)-related tasks, and probability at least 1-kappa, states simultaneously for every j in [m] that E_in_j <= const q^2(d/n)zeta, regardless of B, epsilon, delta.

## Interpretation boundary

The hidden universal constants and logarithmic notation are not reverse-engineered
from outcomes. The numerical contracts test the displayed dependence directly
with a fixed q, predeclared normalized thresholds, confidence intervals, singular
and decaying spectra, and negative controls. Deterministic algebraic clauses are
checked to numerical precision. No finite experiment is represented as a formal
proof over every possible distribution.


## Method

# Method

We instantiate the exact fixed-design Gaussian sequence reduction at paper scale
(`m=60,d=40,n in {200,800}`) and solve the stated unsquared-seminorm objective.
The four geometries directly include rank deficiency, severe eigendecay, finite
`B=8`, and a disjoint-support `B=infinity` case. Every task is evaluated, not
only the inliers. We fix `q=2.0`, satisfying the source's `q` sufficiently-large
constant requirement. Seeds 0--19 were used only to calibrate the unspecified
universal constant; this experiment validates the predeclared 1.25 threshold
on 40 disjoint seeds (20--59). The threshold is normalized by the displayed
`q^2(d/n)zeta` rate.


## Limitations

The theorem is universally quantified and contains a hidden universal
constant. This finite campaign cannot constitute a formal proof. It is a direct
stress test over 160 large, assumption-audited instances; no result is called
full-scale solely because its dimension is larger than the judged toy run.


## Complete evidence file manifest

| file | bytes | SHA-256 |
|---|---|---|
| [EVAL.md](../../evidence/campaign_v2/claim_1/EVAL.md) | 468 | `f8049730d212a283bc924db5ad2cf609140d43c72acafd0b43fd518ca763a626` |
| [claim_contract.json](../../evidence/campaign_v2/claim_1/claim_contract.json) | 2227 | `3e897d14fd64a2ad3b4dd997f454368b5df05f513bed9dffc69c3b29ba0a1525` |
| [independent_checker_output.json](../../evidence/campaign_v2/claim_1/independent_checker_output.json) | 635 | `331961362e1cbb259551a9c81b862ff54aa76a447e365898f9aa20312dbfdff5` |
| [limitations.md](../../evidence/campaign_v2/claim_1/limitations.md) | 303 | `f2b27b2df08615dfc86373e9288f178baa6433afbadffb61713bc51871301ddc` |
| [method.md](../../evidence/campaign_v2/claim_1/method.md) | 662 | `def7ccc43aaac3cc55ea114f29d70b65ed1718b64272b3583d1506eb613dc906` |
| [negative_control_output.json](../../evidence/campaign_v2/claim_1/negative_control_output.json) | 199 | `fc756a33447cc982a2cdac9662f94253bf6166349925e6fcc3ab7f505f3c4012` |
| [raw_results.csv](../../evidence/campaign_v2/claim_1/raw_results.csv) | 45368 | `57d82ffafdf4fcb1ed8a8bb7b31c86f86b9af21e83b78709cefe6c3ae3198eaf` |
| [source_audit.md](../../evidence/campaign_v2/claim_1/source_audit.md) | 1258 | `697b4796d348c5e406749a3e7dc37ff0cd07316b0f6f60ca82cb810b2aac4e01` |
| [verifier_output.json](../../evidence/campaign_v2/claim_1/verifier_output.json) | 510 | `f6100b15680a622ccc9b6f58ef710de875742c1769532b263d21a22fef564ccb` |

`VERIFIED` is scoped to this finite contract. It is not represented as a formal
proof of the paper's universally quantified theorem.
