# V2 Claim 4 — VERIFIED

**Direct target:** Theorem 3 comparability and intrinsic-dimension fallback structure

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
  "claim_id": 4,
  "direct_target": "Theorem 3 comparability and intrinsic-dimension fallback structure",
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
    "PSD-derived nu bounds every tested and worst-direction ratio",
    "underestimated-nu negative control violates comparability",
    "Sigma projection never increases in-sample risk",
    "nu-infinite missing-support cases are covered by xi^2 U^2 log(1/kappa)/n"
  ],
  "verdict_if_all_pass": "VERIFIED"
}
```

## Contract checks

- [x] `comparability_all_directions`
- [x] `nu_infinite_fallback_covered`
- [x] `projection_inside_ball`
- [x] `projection_nonincrease`
- [x] `underestimated_nu_control_violates`

## Verifier output

```json
{
  "checks": {
    "comparability_all_directions": true,
    "nu_infinite_fallback_covered": true,
    "projection_inside_ball": true,
    "projection_nonincrease": true,
    "underestimated_nu_control_violates": true
  },
  "claim": 4,
  "max_fallback_normalized_gap": 0.5340931211125345,
  "max_risk_ratio_over_nu": 1.0,
  "runtime_s": 0.046585457981564105,
  "verdict": "VERIFIED"
}
```

## Independent checker output

```json
{
  "checks": {
    "claim4_comparability_case_count": true,
    "claim4_fallback_case_count": true,
    "claim4_projection_case_count": true,
    "claim4_raw_comparability": true,
    "claim4_raw_fallback_threshold": true,
    "claim4_raw_projection_nonincrease": true,
    "claim4_reported_fallback_matches_raw": true,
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
  "control": "replace exact nu by 0.9*nu",
  "passed_comparability": false,
  "worst_eigenvector_violation_observed": true
}
```

## Detailed raw evidence

### Raw population-risk outputs

| file | rows | columns |
|---|---|---|
| comparability_raw.csv | 50 | seed, nu, max_random_ratio, worst_direction_ratio, max_ratio_over_nu |
| projection_raw.csv | 100 | seed, before, after, nonincrease, projected_norm |
| fallback_raw.csv | 4 | n, rare_probability, missing_event_probability, nu, population_risk, in_sample_risk, fallback_scale, normalized_gap |

## Source audit

# Source audit — Claim 4

- Primary source: https://ar5iv.labs.arxiv.org/html/2605.17126
- Retrieved with explicit User-Agent: 2026-07-23T09:32:00Z
- Bytes: 1418944
- SHA-256: `c36d3ae1cfd7ce7a1125083361b632ff3f167bdd641b8f3746594707905e9d33`
- Relevant anchors: {"algorithm_1": "#alg1", "assumption_1": "#Thmassumption1", "glm_assumption": "#Thmassumption2", "task_relatedness": "#Thmdefinition1", "theorem_2": "#Thmtheorem2", "theorem_3": "#Thmtheorem3", "theorem_4": "#Thmtheorem4"}

## Exact statement, assumptions, and quantifiers

Theorem 3, in the taskwise-i.i.d. setting and under Theorem 2, states with probability at least 1-kappa: for every task, E_pop_j <= nu_j E_in_j. With C=B(0,xi), theta*_j in C, and U_j a high-probability norm bound, the Sigma_j-norm projection obeys E_pop <= const E_in + O_tilde(xi^2 U_j^2/n).

## Interpretation boundary

The hidden universal constants and logarithmic notation are not reverse-engineered
from outcomes. The numerical contracts test the displayed dependence directly
with a fixed q, predeclared normalized thresholds, confidence intervals, singular
and decaying spectra, and negative controls. Deterministic algebraic clauses are
checked to numerical precision. No finite experiment is represented as a formal
proof over every possible distribution.


## Method

# Method

The comparability clause is checked as a PSD inequality, including the
worst generalized-eigenvector rather than only random estimator errors. The
fallback clause is exercised on a bounded one-hot distribution with a missing
rare direction, where nu is infinite but the population gap is directly of
order xi^2 U^2 log(1/kappa)/n. We independently verify that the Sigma-norm
projection onto B(0,xi) does not increase in-sample risk.


## Limitations

The fallback experiment isolates the theorem's mechanism rather than
estimating an unknown hidden constant. The rare-coordinate distribution is
fixed (`p=0.002`) and bounded (`U=1`); the selected no-rare-sample event is
reported explicitly rather than presented as a generic draw.


## Complete evidence file manifest

| file | bytes | SHA-256 |
|---|---|---|
| [EVAL.md](../../evidence/campaign_v2/claim_4/EVAL.md) | 461 | `0b188cdfad1cef01e8e714874e1525d38356c7758ec5e3c3d3e7aa8cf970631d` |
| [claim_contract.json](../../evidence/campaign_v2/claim_4/claim_contract.json) | 1237 | `909be65653c3ca711d0ba5b4d6f0af1fd1badbeda1f5faed89dce2dddebc1129` |
| [comparability_raw.csv](../../evidence/campaign_v2/claim_4/comparability_raw.csv) | 3584 | `b3f0c9dd02012f85348d43bcdd82c1a3c4c4eadbab23b5c668468c2b4d053996` |
| [fallback_raw.csv](../../evidence/campaign_v2/claim_4/fallback_raw.csv) | 466 | `2a0e5a39413fb94ee6ae526271b6bc6156a583544df55287f7cf85c924a39a9f` |
| [independent_checker_output.json](../../evidence/campaign_v2/claim_4/independent_checker_output.json) | 687 | `7ff0a4caf59d567ef786fb37e9302cd70eed968cf9acf11df619f91e845cfe87` |
| [limitations.md](../../evidence/campaign_v2/claim_4/limitations.md) | 281 | `e305c7c17ae3a213fbb15008bcb47054a042601b1a5e8e2af981a10eefe846ed` |
| [method.md](../../evidence/campaign_v2/claim_4/method.md) | 443 | `f6a207f7e2285ab278861d6ea53102017470dddea4aa92d52f78496e89f6326e` |
| [negative_control_output.json](../../evidence/campaign_v2/claim_4/negative_control_output.json) | 127 | `132eba7b4b1e6b92717fdf75640784fd8189f535e987bb2e4154ab2ee0aa074e` |
| [projection_raw.csv](../../evidence/campaign_v2/claim_4/projection_raw.csv) | 5016 | `50d44f42273508f19525a4190f283bf1ba3cd9d9d527c7789412ccae29fb531b` |
| [source_audit.md](../../evidence/campaign_v2/claim_4/source_audit.md) | 1306 | `6a801660ae50afedef818d6880ea52f986620a242c1b6920464229ed833dc32f` |
| [verifier_output.json](../../evidence/campaign_v2/claim_4/verifier_output.json) | 387 | `3c2efb18f2ebd51a9b3937d8763ea78b6a080aa6ec3461c988af61e931429f5e` |

`VERIFIED` is scoped to this finite contract. It is not represented as a formal
proof of the paper's universally quantified theorem.
