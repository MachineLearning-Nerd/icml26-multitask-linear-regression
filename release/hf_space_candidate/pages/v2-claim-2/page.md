# V2 Claim 2 — VERIFIED

**Direct target:** Theorem 2 inlier transfer/adaptivity rate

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
    "B in {1,2,4} <= min(1/epsilon,m)",
    "same fixed q without epsilon,delta,S inputs",
    "diagonal Gaussian sequence exactly equivalent to orthogonal fixed design"
  ],
  "claim_id": 2,
  "direct_target": "Theorem 2 inlier transfer/adaptivity rate",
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
    "m slope 95% CI lies inside [-1.35,-0.55]",
    "n slope 95% CI lies inside [-1.35,-0.55]",
    "all normalized inlier errors <= 1.0",
    "full displayed B/delta/epsilon rate is instantiated directly",
    "every full-rate case satisfies B <= min(1/epsilon,m)",
    "oracle inputs are absent",
    "non-robust pooling negative control fails"
  ],
  "quantifiers_instantiated": {
    "B": [
      1.0,
      2.0,
      4.0
    ],
    "delta_over_rate_knee": [
      0.0,
      0.5,
      1.0,
      2.0
    ],
    "epsilon": [
      0.0,
      0.05,
      0.1,
      0.2
    ],
    "m": [
      10,
      20,
      40,
      80
    ],
    "n": [
      100,
      200,
      400,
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
    ]
  },
  "verdict_if_all_pass": "VERIFIED"
}
```

## Contract checks

- [x] `all_normalized_inlier_errors_le_1`
- [x] `full_rate_B_condition_holds`
- [x] `full_rate_components_positive`
- [x] `full_rate_factorial_complete`
- [x] `m_slope_ci_in_target`
- [x] `n_slope_ci_in_target`
- [x] `no_oracle_inputs`
- [x] `pooling_negative_control_fails`
- [x] `solvers_converged`

## Verifier output

```json
{
  "checks": {
    "all_normalized_inlier_errors_le_1": true,
    "full_rate_B_condition_holds": true,
    "full_rate_components_positive": true,
    "full_rate_factorial_complete": true,
    "m_slope_ci_in_target": true,
    "n_slope_ci_in_target": true,
    "no_oracle_inputs": true,
    "pooling_negative_control_fails": true,
    "solvers_converged": true
  },
  "claim": 2,
  "full_rate_instances": 1440,
  "full_rate_max_normalized_inlier_error": 0.4516962898136947,
  "instances": 1920,
  "m_slope": -1.007176456853395,
  "m_slope_95ci": [
    -1.0641963217073143,
    -0.9423121764787508
  ],
  "max_normalized_inlier_error": 0.4516962898136947,
  "n_slope": -1.000000000000001,
  "n_slope_95ci": [
    -1.0454770918046952,
    -0.9509086643888384
  ],
  "runtime_s": 1.4825730830198154,
  "verdict": "VERIFIED"
}
```

## Independent checker output

```json
{
  "checks": {
    "claim2_all_solvers_converged": true,
    "claim2_all_sweeps_present": true,
    "claim2_analytic_pooling_negative_fails": true,
    "claim2_complete_rate_recomputed": true,
    "claim2_contamination_component_recomputed": true,
    "claim2_full_rate_B_condition": true,
    "claim2_full_rate_factorial_levels": true,
    "claim2_full_rate_factorial_size": true,
    "claim2_has_1920_heldout_instances": true,
    "claim2_heterogeneity_component_recomputed": true,
    "claim2_no_oracle_inputs": true,
    "claim2_raw_m_slope": true,
    "claim2_raw_n_slope": true,
    "claim2_raw_transfer_threshold": true,
    "claim2_reported_max_matches_raw": true,
    "claim2_transfer_component_recomputed": true,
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
  "control": "non-robust data pooling under radius-8 contaminated tasks",
  "expected_failure_observed": true,
  "max_normalized_inlier_error": 19.814100577446524,
  "passed_as_paper_claim": false
}
```

## Detailed raw evidence

### Complete displayed-rate formula

Every factorial row independently records and checks

```text
[B d/(m n) + min(B delta^2, q^2 d/n)
 + q^2 B^2 epsilon^2 d/n] zeta
```

The independent checker recomputes every component from the raw columns without
importing the campaign or solver.

### Full-rate held-out aggregation

| B | delta / rate knee | epsilon | seeds | worst error / displayed rate |
|---|---|---|---|---|
| 1 | 0 | 0.05 | 40 | 0.300087 |
| 1 | 0 | 0.1 | 40 | 0.283758 |
| 1 | 0 | 0.2 | 40 | 0.256036 |
| 1 | 0.5 | 0.05 | 40 | 0.135311 |
| 1 | 0.5 | 0.1 | 40 | 0.134021 |
| 1 | 0.5 | 0.2 | 40 | 0.150373 |
| 1 | 1 | 0.05 | 40 | 0.110580 |
| 1 | 1 | 0.1 | 40 | 0.113798 |
| 1 | 1 | 0.2 | 40 | 0.121233 |
| 1 | 2 | 0.05 | 40 | 0.416910 |
| 1 | 2 | 0.1 | 40 | 0.417528 |
| 1 | 2 | 0.2 | 40 | 0.451696 |
| 2 | 0 | 0.05 | 40 | 0.193230 |
| 2 | 0 | 0.1 | 40 | 0.143658 |
| 2 | 0 | 0.2 | 40 | 0.125320 |
| 2 | 0.5 | 0.05 | 40 | 0.079068 |
| 2 | 0.5 | 0.1 | 40 | 0.085539 |
| 2 | 0.5 | 0.2 | 40 | 0.092502 |
| 2 | 1 | 0.05 | 40 | 0.060113 |
| 2 | 1 | 0.1 | 40 | 0.069169 |
| 2 | 1 | 0.2 | 40 | 0.074038 |
| 2 | 2 | 0.05 | 40 | 0.210393 |
| 2 | 2 | 0.1 | 40 | 0.219170 |
| 2 | 2 | 0.2 | 40 | 0.217208 |
| 4 | 0 | 0.05 | 40 | 0.115577 |
| 4 | 0 | 0.1 | 40 | 0.074301 |
| 4 | 0 | 0.2 | 40 | 0.050994 |
| 4 | 0.5 | 0.05 | 40 | 0.054445 |
| 4 | 0.5 | 0.1 | 40 | 0.062253 |
| 4 | 0.5 | 0.2 | 40 | 0.052616 |
| 4 | 1 | 0.05 | 40 | 0.034037 |
| 4 | 1 | 0.1 | 40 | 0.045717 |
| 4 | 1 | 0.2 | 40 | 0.043205 |
| 4 | 2 | 0.05 | 40 | 0.112423 |
| 4 | 2 | 0.1 | 40 | 0.115621 |
| 4 | 2 | 0.2 | 40 | 0.095659 |

## Source audit

# Source audit — Claim 2

- Primary source: https://ar5iv.labs.arxiv.org/html/2605.17126
- Retrieved with explicit User-Agent: 2026-07-23T09:32:00Z
- Bytes: 1418944
- SHA-256: `c36d3ae1cfd7ce7a1125083361b632ff3f167bdd641b8f3746594707905e9d33`
- Relevant anchors: {"algorithm_1": "#alg1", "assumption_1": "#Thmassumption1", "glm_assumption": "#Thmassumption2", "task_relatedness": "#Thmdefinition1", "theorem_2": "#Thmtheorem2", "theorem_3": "#Thmtheorem3", "theorem_4": "#Thmtheorem4"}

## Exact statement, assumptions, and quantifiers

Theorem 2 additionally assumes Sigma_j <= B Sigma_S with B <= const min(1/epsilon,m), and states simultaneously for every inlier j in S the rate [Bd/(mn)+min(B delta^2,q^2 d/n)+q^2 B^2 epsilon^2 d/n] zeta. Algorithm 1 receives none of epsilon, delta, or S.

## Interpretation boundary

The hidden universal constants and logarithmic notation are not reverse-engineered
from outcomes. The numerical contracts test the displayed dependence directly
with a fixed q, predeclared normalized thresholds, confidence intervals, singular
and decaying spectra, and negative controls. Deterministic algebraic clauses are
checked to numerical precision. No finite experiment is represented as a formal
proof over every possible distribution.


## Method

# Method

The exact orthogonal-design Gaussian sequence equivalent is solved in common
prediction geometry with the unsquared Algorithm 1 penalty. Separate sweeps vary
`m`, `n`, and `epsilon`. A second held-out factorial uses the exact diagonal
Algorithm 1 solver and varies `B in {1,2,4}`, `epsilon in {0.05,0.1,0.2}`, and
`delta` below, at, and above the heterogeneity-rate knee. Every row records all
three terms in `[Bd/(mn)+min(B delta^2,q^2 d/n)+q^2 B^2 epsilon^2 d/n] zeta`.
The algorithm always receives only observations, dimensions, and the same
formula for lambda with fixed `q=2.0`; the inlier set is used only after fitting.
We fit log-log exponents and bootstrap seed-level 95% confidence intervals.


## Limitations

The displayed theorem has hidden constants, so normalized thresholds
are conservative and preregistered. The full-rate factorial uses scalar diagonal
covariance multiples, which isolates B cleanly but is not the most general
noncommuting covariance family. The study remains a finite statistical
verification rather than a machine-checked proof of the theorem.


## Complete evidence file manifest

| file | bytes | SHA-256 |
|---|---|---|
| [EVAL.md](../../evidence/campaign_v2/claim_2/EVAL.md) | 583 | `ba1d6fc5d4e54435fddaebc38ae3a4d5da46696eeeaa76d5bfb7204d3c23f4cd` |
| [claim_contract.json](../../evidence/campaign_v2/claim_2/claim_contract.json) | 2259 | `15499bf7df07968704bd76fd5ba8b242648cbeeb6ad95081dfe52caa34858163` |
| [independent_checker_output.json](../../evidence/campaign_v2/claim_2/independent_checker_output.json) | 1090 | `27c00e1ac2d359472957c1427681617de06f1eb577008e0d2f893c04580c1399` |
| [limitations.md](../../evidence/campaign_v2/claim_2/limitations.md) | 361 | `4e99ba4716b2d5a67c43e9786135a517d978b0ca380751d00e53cd13098730fb` |
| [method.md](../../evidence/campaign_v2/claim_2/method.md) | 714 | `f214433b0c2c86c99ef1231408f5709e62af17054f96eb8c476e3918204bce3b` |
| [negative_control_output.json](../../evidence/campaign_v2/claim_2/negative_control_output.json) | 201 | `ebe8106191489e711245028154bd766b4be53e224893c62d9fff7fc21fab628e` |
| [negative_control_raw.csv](../../evidence/campaign_v2/claim_2/negative_control_raw.csv) | 10565 | `90753cf67ed02cab3be27ef6726471675063264ba1c6490efddd6e943c9209ab` |
| [raw_results.csv](../../evidence/campaign_v2/claim_2/raw_results.csv) | 493353 | `393e384209b80d615929e368d8fd18bd571088e2cb0eb471d4d155eac23bc3a9` |
| [source_audit.md](../../evidence/campaign_v2/claim_2/source_audit.md) | 1269 | `c6870992598c92bba7578ab4f42830890b86d1d2efcea35ff2c61a2aaec5b7a5` |
| [verifier_output.json](../../evidence/campaign_v2/claim_2/verifier_output.json) | 823 | `351a505583dd74d0ea77d89facbd9b2212ce0218f1fe848c6aae7bdc477d6c9c` |

`VERIFIED` is scoped to this finite contract. It is not represented as a formal
proof of the paper's universally quantified theorem.
