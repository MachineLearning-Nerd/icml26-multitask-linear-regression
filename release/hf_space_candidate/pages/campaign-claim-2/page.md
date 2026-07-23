# Claim 2 — VERIFIED

**Direct target:** Theorem 2 inlier transfer/adaptivity rate

480 held-out instances; m slope `-1.007`, n slope `-1.000`, worst normalized inlier error `0.247`.

## Machine contract

- [x] `all_normalized_inlier_errors_le_1`
- [x] `m_slope_ci_in_target`
- [x] `n_slope_ci_in_target`
- [x] `no_oracle_inputs`
- [x] `pooling_negative_control_fails`
- [x] `solvers_converged`

## Evidence

- [claim contract](../../evidence/campaign_v1/claim_2/claim_contract.json)
- [source audit](../../evidence/campaign_v1/claim_2/source_audit.md)
- [method](../../evidence/campaign_v1/claim_2/method.md)
- [verifier output](../../evidence/campaign_v1/claim_2/verifier_output.json)
- [independent checker output](../../evidence/campaign_v1/claim_2/independent_checker_output.json)
- [negative control](../../evidence/campaign_v1/claim_2/negative_control_output.json)
- [limitations](../../evidence/campaign_v1/claim_2/limitations.md)

`VERIFIED` is scoped to this finite claim contract and is not represented as a
formal proof of a universally quantified theorem.
