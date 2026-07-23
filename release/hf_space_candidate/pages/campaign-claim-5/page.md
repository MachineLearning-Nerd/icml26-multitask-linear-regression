# Claim 5 — VERIFIED

**Direct target:** Theorem 4 joint bounded-domain GLM safety and transfer

Joint-logistic m slope `-1.020` versus independent `-0.012`; all domain, curvature, safety, and transfer checks pass.

## Machine contract

- [x] `bounded_predictors`
- [x] `itl_negative_control_has_no_transfer`
- [x] `joint_improves_inlier_mean`
- [x] `joint_solvers_converged`
- [x] `m_slope_upper_ci_below_minus_0_45`
- [x] `positive_curvature`
- [x] `safety_normalized_le_1_5`
- [x] `strictly_inside_domain`
- [x] `transfer_normalized_le_1_5`

## Evidence

- [claim contract](../../evidence/campaign_v1/claim_5/claim_contract.json)
- [source audit](../../evidence/campaign_v1/claim_5/source_audit.md)
- [method](../../evidence/campaign_v1/claim_5/method.md)
- [verifier output](../../evidence/campaign_v1/claim_5/verifier_output.json)
- [independent checker output](../../evidence/campaign_v1/claim_5/independent_checker_output.json)
- [negative control](../../evidence/campaign_v1/claim_5/negative_control_output.json)
- [limitations](../../evidence/campaign_v1/claim_5/limitations.md)

`VERIFIED` is scoped to this finite claim contract and is not represented as a
formal proof of a universally quantified theorem.
