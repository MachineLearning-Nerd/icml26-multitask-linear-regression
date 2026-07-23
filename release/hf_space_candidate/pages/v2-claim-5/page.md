# V2 Claim 5 — VERIFIED

**Direct target:** Theorem 4 joint bounded-domain GLM safety and transfer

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
  "claim_id": 5,
  "direct_target": "Theorem 4 joint bounded-domain GLM safety and transfer",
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
    "joint Algorithm 1 solver converges",
    "all estimates lie strictly inside C=B(0,xi)",
    "bounded predictors and positive curvature are audited",
    "every normalized safety/transfer error <= 1.5",
    "m-slope upper 95% CI < -0.45",
    "independent-logistic negative control has no m-transfer slope"
  ],
  "verdict_if_all_pass": "VERIFIED"
}
```

## Contract checks

- [x] `bounded_predictors`
- [x] `itl_negative_control_has_no_transfer`
- [x] `joint_improves_inlier_mean`
- [x] `joint_solvers_converged`
- [x] `m_slope_upper_ci_below_minus_0_45`
- [x] `positive_curvature`
- [x] `safety_normalized_le_1_5`
- [x] `strictly_inside_domain`
- [x] `transfer_normalized_le_1_5`

## Verifier output

```json
{
  "alpha_l": 0.07010371654510807,
  "alpha_u": 0.25,
  "checks": {
    "bounded_predictors": true,
    "itl_negative_control_has_no_transfer": true,
    "joint_improves_inlier_mean": true,
    "joint_solvers_converged": true,
    "m_slope_upper_ci_below_minus_0_45": true,
    "positive_curvature": true,
    "safety_normalized_le_1_5": true,
    "strictly_inside_domain": true,
    "transfer_normalized_le_1_5": true
  },
  "claim": 5,
  "itl_m_slope": -0.011589739653756013,
  "itl_m_slope_95ci": [
    -0.068340072631548,
    0.04811281339993882
  ],
  "m_slope": -1.0197039439562734,
  "m_slope_95ci": [
    -1.2539009942958137,
    -0.777950869722496
  ],
  "max_safety_normalized": 0.5502902046170558,
  "max_transfer_normalized": 0.647330389831959,
  "runtime_s": 0.8066874170326628,
  "verdict": "VERIFIED"
}
```

## Independent checker output

```json
{
  "checks": {
    "claim5_all_joint_solvers_converged": true,
    "claim5_has_18_scaling_instances": true,
    "claim5_has_36_factorial_instances": true,
    "claim5_positive_curvature": true,
    "claim5_raw_domain_constraint": true,
    "claim5_raw_itl_negative_slope": true,
    "claim5_raw_joint_m_slope": true,
    "claim5_raw_predictor_bound": true,
    "claim5_raw_safety_threshold": true,
    "claim5_raw_transfer_threshold": true,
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
  "control": "independent per-task logistic regression",
  "expected_failure_observed": true,
  "independent_m_slope": -0.011589739653756013,
  "independent_m_slope_95ci": [
    -0.068340072631548,
    0.04811281339993882
  ],
  "joint_m_slope": -1.0197039439562734,
  "joint_m_slope_95ci": [
    -1.2539009942958137,
    -0.777950869722496
  ],
  "passed_transfer_scaling": false
}
```

## Detailed raw evidence

### Joint-GLM scaling output

| m | seeds | joint Algorithm 1 MSE | independent-task MSE |
|---|---|---|---|
| 10 | 6 | 0.013873 | 0.134276 |
| 20 | 6 | 0.006092 | 0.129736 |
| 40 | 6 | 0.003375 | 0.132136 |

## Source audit

# Source audit — Claim 5

- Primary source: https://ar5iv.labs.arxiv.org/html/2605.17126
- Retrieved with explicit User-Agent: 2026-07-23T09:32:00Z
- Bytes: 1418944
- SHA-256: `c36d3ae1cfd7ce7a1125083361b632ff3f167bdd641b8f3746594707905e9d33`
- Relevant anchors: {"algorithm_1": "#alg1", "assumption_1": "#Thmassumption1", "glm_assumption": "#Thmassumption2", "task_relatedness": "#Thmdefinition1", "theorem_2": "#Thmtheorem2", "theorem_3": "#Thmtheorem3", "theorem_4": "#Thmtheorem4"}

## Exact statement, assumptions, and quantifiers

Theorem 4 assumes (epsilon,delta)-related tasks, bounded C=B(0,xi), bounded predictors, link curvature 0<alpha_l<=psi''<=alpha_u, and 1-sub-Gaussian noise. The joint Algorithm 1 with lambda_j=q sqrt(d zeta/n) obeys simultaneous universal safety and the stated inlier transfer rate.

## Interpretation boundary

The hidden universal constants and logarithmic notation are not reverse-engineered
from outcomes. The numerical contracts test the displayed dependence directly
with a fixed q, predeclared normalized thresholds, confidence intervals, singular
and decaying spectra, and negative controls. Deterministic algebraic clauses are
checked to numerical precision. No finite experiment is represented as a formal
proof over every possible distribution.


## Method

# Method

We use bounded Hadamard covariates (`||x||=1`, exact `Sigma=I/d`) and Bernoulli
logistic responses, so the GLM assumptions are auditable: residuals are bounded
and hence 1-sub-Gaussian, predictors stay in `[-xi,xi]`, and logistic curvature
has an explicit positive lower bound. The *joint* Algorithm 1 objective is
solved by proximal gradient; independent per-task logistic regression is only
the negative control. Safety, transfer normalization, and m-scaling are measured
over deterministic seeds with fixed `q=1.2`, satisfying `q` greater than or
approximately one in Theorem 4.


## Limitations

The bounded-domain constraint is inactive because every returned
parameter is verified strictly inside the predeclared ball `xi=2.5`; therefore
the unconstrained optimum equals the constrained optimum. This CPU campaign uses
`d=16,n=512,m<=40`, the paper's exact bounded design geometry, and reports finite
statistical evidence rather than a universal proof.


## Complete evidence file manifest

| file | bytes | SHA-256 |
|---|---|---|
| [EVAL.md](../../evidence/campaign_v2/claim_5/EVAL.md) | 589 | `247162cd49079cc6c1e7eeac9eaf05e12580b61f1119c1e4eb1fa131163bca5c` |
| [claim_contract.json](../../evidence/campaign_v2/claim_5/claim_contract.json) | 1269 | `a4f93fb74de09b987299f3952aef94d03c37f16c099aa4d0c777483f68bd93e9` |
| [independent_checker_output.json](../../evidence/campaign_v2/claim_5/independent_checker_output.json) | 808 | `f39031a72107248ee4c0cea085c3e3cf061c9134d959ec8ebb20751f8be045e6` |
| [limitations.md](../../evidence/campaign_v2/claim_5/limitations.md) | 359 | `26e9799d70622a2943d007fd2650a838e5836a9ecd9d096eff9e980275e1089c` |
| [method.md](../../evidence/campaign_v2/claim_5/method.md) | 592 | `a88eeb61ed582b05ecd977fa3254c5313b34b3aa019542d04ceb45743468fb0b` |
| [negative_control_output.json](../../evidence/campaign_v2/claim_5/negative_control_output.json) | 385 | `c118ba6d857e65d2fb4f9e87979ab8e85e6890601bd4737d99178334450b8dfd` |
| [raw_results.csv](../../evidence/campaign_v2/claim_5/raw_results.csv) | 7592 | `e4106d7d79ee0c140e0fda732286c56aba6299995051a74e7325e2d1c76328fe` |
| [scaling_raw.csv](../../evidence/campaign_v2/claim_5/scaling_raw.csv) | 964 | `532c612d2b3708025c873c8a03400beee9e52533a567a4078a13a031b88b0a6c` |
| [source_audit.md](../../evidence/campaign_v2/claim_5/source_audit.md) | 1294 | `afbe0d3d3a0bc9998d02aeee2b4a48abfc4edf878590c0e59138853af88c0eff` |
| [verifier_output.json](../../evidence/campaign_v2/claim_5/verifier_output.json) | 819 | `c9c45dd4ba205d81161257cae8e6e8f2e3d2ee0c6346540a7ae62b8d64d3a6bb` |

`VERIFIED` is scoped to this finite contract. It is not represented as a formal
proof of the paper's universally quantified theorem.
