# V2 Claim 6 — VERIFIED

**Direct target:** Algorithm 1 exact unsquared prediction-space joint objective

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
  "claim_id": 6,
  "direct_target": "Algorithm 1 exact unsquared prediction-space joint objective",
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
    "seminorm equals prediction disagreement for singular designs",
    "positive homogeneity is one, not two",
    "ADMM agrees with independent Huber minimization",
    "objective/KKT residuals meet tolerance",
    "squared-penalty negative control has a positive exact-objective gap"
  ],
  "verdict_if_all_pass": "VERIFIED"
}
```

## Contract checks

- [x] `admm_converged`
- [x] `admm_exact_objective_agreement`
- [x] `exact_solver_gradient_small`
- [x] `independent_scipy_agreement`
- [x] `prediction_space_identity`
- [x] `squared_control_degree_two`
- [x] `squared_negative_has_gap`
- [x] `unsquared_positive_homogeneity`

## Verifier output

```json
{
  "checks": {
    "admm_converged": true,
    "admm_exact_objective_agreement": true,
    "exact_solver_gradient_small": true,
    "independent_scipy_agreement": true,
    "prediction_space_identity": true,
    "squared_control_degree_two": true,
    "squared_negative_has_gap": true,
    "unsquared_positive_homogeneity": true
  },
  "claim": 6,
  "implementation_sha256": "077880ed0f15367b410f632aea25d3e07f5f7b9279f95ba38fcfd03d890533c6",
  "runtime_s": 0.017134666966740042,
  "verdict": "VERIFIED"
}
```

## Independent checker output

```json
{
  "checks": {
    "claim6_implementation_hash_matches": true,
    "claim6_raw_admm_objective": true,
    "claim6_raw_degree_one": true,
    "claim6_raw_prediction_identity": true,
    "claim6_raw_scipy_objective": true,
    "claim6_squared_negative_degree_two": true,
    "claim6_squared_negative_gap": true,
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
  "control": "historical squared Sigma penalty",
  "exact_objective_gap": 5.785453112852327,
  "expected_failure_observed": true,
  "passed_exact_objective": false
}
```

## Detailed raw evidence

### Exact objective and solver outputs

```json
{
  "admm": {
    "converged": true,
    "dual_residual": 5.301502385630757e-07,
    "iterations": 68,
    "objective": 18.006166636514454,
    "primal_residual": 1.3005232409557276e-07
  },
  "admm_theta_omitted_from_json": true,
  "exact_objective": 18.006166636513797,
  "max_prediction_identity_abs_error": 5.329070518200751e-15,
  "scipy_huber_objectives": [
    18.00616663651381,
    18.0061666365138,
    18.006166636513814
  ],
  "squared_candidate_exact_objective": 23.791619749366124,
  "squared_candidate_objective_gap": 5.785453112852327,
  "squared_ratio_p2v_over_pv": 4.0,
  "unsquared_ratio_p2v_over_pv": 2.0
}
```

## Source audit

# Source audit — Claim 6

- Primary source: https://ar5iv.labs.arxiv.org/html/2605.17126
- Retrieved with explicit User-Agent: 2026-07-23T09:32:00Z
- Bytes: 1418944
- SHA-256: `c36d3ae1cfd7ce7a1125083361b632ff3f167bdd641b8f3746594707905e9d33`
- Relevant anchors: {"algorithm_1": "#alg1", "assumption_1": "#Thmassumption1", "glm_assumption": "#Thmassumption2", "task_relatedness": "#Thmdefinition1", "theorem_2": "#Thmtheorem2", "theorem_3": "#Thmtheorem3", "theorem_4": "#Thmtheorem4"}

## Exact statement, assumptions, and quantifiers

Equation 6 and Algorithm 1 define the jointly convex objective sum_j w_j[f_j(theta_j)+lambda_j||theta_j-beta||_{Sigma_j}], where the seminorm is unsquared and exactly equals ||X_j(theta_j-beta)||/sqrt(n_j).

## Interpretation boundary

The hidden universal constants and logarithmic notation are not reverse-engineered
from outcomes. The numerical contracts test the displayed dependence directly
with a fixed q, predeclared normalized thresholds, confidence intervals, singular
and decaying spectra, and negative controls. Deterministic algebraic clauses are
checked to numerical precision. No finite experiment is represented as a formal
proof over every possible distribution.


## Method

# Method

The implementation exposes the exact objective and uses an ADMM group-shrinkage
step for the unsquared seminorm. We verify the prediction-space identity on
singular raw designs, positive homogeneity, agreement between ADMM and the exact
common-geometry Huber reduction, and an independent SciPy minimizer from three
starts. The historical squared-penalty estimator is retained only as a negative
control.


## Limitations

The general production solver in this campaign is specialized to
simultaneously diagonal empirical covariances; the paper objective itself allows
arbitrary PSD matrices. Claim 6's geometry and convex objective are independently
checked on arbitrary singular raw design matrices, while solver agreement is
checked in the diagonal/common submodel.


## Complete evidence file manifest

| file | bytes | SHA-256 |
|---|---|---|
| [EVAL.md](../../evidence/campaign_v2/claim_6/EVAL.md) | 557 | `1d57de6b1dee4e2fc71115620ce77cbbf2575c5256c97c2aee0a8dd9d88f31d9` |
| [claim_contract.json](../../evidence/campaign_v2/claim_6/claim_contract.json) | 1251 | `cbaa961bac9eb4e8e6adb3254edb3b1c840daaa6a774005baa9a41bbeb71dca8` |
| [independent_checker_output.json](../../evidence/campaign_v2/claim_6/independent_checker_output.json) | 677 | `c41ccaaaf8d451874fe9638689f2cc50568c048dafd35d69357c98af66645ad9` |
| [limitations.md](../../evidence/campaign_v2/claim_6/limitations.md) | 346 | `163b84061652bce00c736e1ac61dc34de658056cf889e7408b748d657077e4b0` |
| [method.md](../../evidence/campaign_v2/claim_6/method.md) | 415 | `f17a4a737180528a2a6dab7226979c9f4d1ca0e164ae49cab9d47ea2b5d27615` |
| [negative_control_output.json](../../evidence/campaign_v2/claim_6/negative_control_output.json) | 168 | `aa73215a6e3a8941170d66a077572138529d5ea3a9fc3a857a8448a193b025b3` |
| [raw_results.json](../../evidence/campaign_v2/claim_6/raw_results.json) | 627 | `c4de438fe4cd57a3a132daead3a5542375c9bb18cb1012481e583ed529b22737` |
| [source_audit.md](../../evidence/campaign_v2/claim_6/source_audit.md) | 1219 | `db568d3abf0beb33e06da93fdc46c4410c5ad4d7342f96747099b5586a78c357` |
| [verifier_output.json](../../evidence/campaign_v2/claim_6/verifier_output.json) | 507 | `b5dbedd8215f98d49785af63ca773eeebf281b362c97a108a1dd6a5349142837` |

`VERIFIED` is scoped to this finite contract. It is not represented as a formal
proof of the paper's universally quantified theorem.
