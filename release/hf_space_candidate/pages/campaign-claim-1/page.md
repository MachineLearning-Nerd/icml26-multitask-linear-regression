# Claim 1 — VERIFIED

**Direct target:** Theorem 2 universal in-sample safety

320 held-out instances and 19,200 task evaluations; worst normalized safety error `1.215`; n slope `-0.896`.

## Machine contract

- [x] `all_heldout_normalized_errors_le_1_25`
- [x] `all_modes_present`
- [x] `n_slope_upper_ci_below_minus_0_55`
- [x] `negative_transfer_for_all_tasks_fails`
- [x] `solvers_converged`

## Evidence

- [claim contract](../../evidence/campaign_v1/claim_1/claim_contract.json)
- [source audit](../../evidence/campaign_v1/claim_1/source_audit.md)
- [method](../../evidence/campaign_v1/claim_1/method.md)
- [verifier output](../../evidence/campaign_v1/claim_1/verifier_output.json)
- [independent checker output](../../evidence/campaign_v1/claim_1/independent_checker_output.json)
- [negative control](../../evidence/campaign_v1/claim_1/negative_control_output.json)
- [limitations](../../evidence/campaign_v1/claim_1/limitations.md)

`VERIFIED` is scoped to this finite claim contract and is not represented as a
formal proof of a universally quantified theorem.
