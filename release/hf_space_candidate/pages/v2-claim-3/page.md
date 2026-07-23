# V2 Claim 3 — VERIFIED

**Direct target:** one-sided balancedness without an eigenvalue lower bound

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
  "claim_id": 3,
  "direct_target": "one-sided balancedness without an eigenvalue lower bound",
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
    "finite exact B for rank-deficient example",
    "finite exact B for zero-task paper example",
    "finite exact B under severe eigendecay",
    "rho equals zero or tends to zero",
    "disjoint-support negative control returns B=infinity"
  ],
  "verdict_if_all_pass": "VERIFIED"
}
```

## Contract checks

- [x] `decaying_finite_B`
- [x] `negative_disjoint_support_is_infinite`
- [x] `paper_example_exact_B`
- [x] `rank_deficient_finite_B`

## Verifier output

```json
{
  "cases": [
    {
      "B": 1.0,
      "case": "shared_rank_deficient",
      "expected_B": 1.0,
      "rho_min": 0.0
    },
    {
      "B": 1.0000000000000004,
      "case": "severe_eigendecay",
      "expected_B": 1.0,
      "prior_inverse_rho_squared": 1e+16,
      "rho_min": 1e-08
    },
    {
      "B": 2.6666666666666665,
      "case": "paper_zero_task_example",
      "expected_B": 2.6666666666666665,
      "rho_min": 0.0
    }
  ],
  "checks": {
    "decaying_finite_B": true,
    "negative_disjoint_support_is_infinite": true,
    "paper_example_exact_B": true,
    "rank_deficient_finite_B": true
  },
  "claim": 3,
  "runtime_s": 0.017758083005901426,
  "verdict": "VERIFIED"
}
```

## Independent checker output

```json
{
  "checks": {
    "claim3_constructive_cases_present": true,
    "claim3_eigendecay_exact_B": true,
    "claim3_paper_example_exact_B": true,
    "claim3_rank_deficient_exact_B": true,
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
  "B": "infinity",
  "control": "task has an informative direction outside range(Sigma_S)",
  "expected_failure_observed": true,
  "passed_balancedness": false
}
```

## Detailed raw evidence

### Exact constructive outputs

```json
[
  {
    "B": 1.0,
    "case": "shared_rank_deficient",
    "expected_B": 1.0,
    "rho_min": 0.0
  },
  {
    "B": 1.0000000000000004,
    "case": "severe_eigendecay",
    "expected_B": 1.0,
    "prior_inverse_rho_squared": 1e+16,
    "rho_min": 1e-08
  },
  {
    "B": 2.6666666666666665,
    "case": "paper_zero_task_example",
    "expected_B": 2.6666666666666665,
    "rho_min": 0.0
  }
]
```

## Source audit

# Source audit — Claim 3

- Primary source: https://ar5iv.labs.arxiv.org/html/2605.17126
- Retrieved with explicit User-Agent: 2026-07-23T09:32:00Z
- Bytes: 1418944
- SHA-256: `c36d3ae1cfd7ce7a1125083361b632ff3f167bdd641b8f3746594707905e9d33`
- Relevant anchors: {"algorithm_1": "#alg1", "assumption_1": "#Thmassumption1", "glm_assumption": "#Thmassumption2", "task_relatedness": "#Thmdefinition1", "theorem_2": "#Thmtheorem2", "theorem_3": "#Thmtheorem3", "theorem_4": "#Thmtheorem4"}

## Exact statement, assumptions, and quantifiers

Assumption 1 quantifies: there exists B>0 such that Sigma_j <= B Sigma_S for every j in [m]. Section 4 explicitly gives degenerate/low-rank examples and contrasts this with taskwise Sigma_j >= rho I.

## Interpretation boundary

The hidden universal constants and logarithmic notation are not reverse-engineered
from outcomes. The numerical contracts test the displayed dependence directly
with a fixed q, predeclared normalized thresholds, confidence intervals, singular
and decaying spectra, and negative controls. Deterministic algebraic clauses are
checked to numerical precision. No finite experiment is represented as a formal
proof over every possible distribution.


## Method

# Method

We compute the smallest generalized-eigenvalue constant B with explicit nullspace
support checks. Three constructive cases instantiate the paper's quantifiers:
a shared rank-20 covariance in d=80, a d=100 k^-4 spectrum, and the paper's
informative/zero-task Example 3. A disjoint-support matrix is the negative
control and must be classified B=infinity.


## Limitations

This is a constructive verification of the strict logical separation
between balancedness and LBSM. It does not claim every singular task collection
is balanced; the required negative control demonstrates the opposite.


## Complete evidence file manifest

| file | bytes | SHA-256 |
|---|---|---|
| [EVAL.md](../../evidence/campaign_v2/claim_3/EVAL.md) | 416 | `6772ef4e09c317a1eb3d0855fa0c546f409373f85a7442ad15efba3b36043632` |
| [claim_contract.json](../../evidence/campaign_v2/claim_3/claim_contract.json) | 1204 | `c82f3cf07ffc4554c124c36b79eb242293a5ce8ce6d293458f038ae95e946547` |
| [independent_checker_output.json](../../evidence/campaign_v2/claim_3/independent_checker_output.json) | 553 | `aca0ebaad4f23a1586d7c54961051f320cad15592c3fc5dba455d84735518853` |
| [limitations.md](../../evidence/campaign_v2/claim_3/limitations.md) | 219 | `0e93dbe152e629907ef657c57f8a51919c343fffba4d3ac215b9bc8250e3b2c8` |
| [method.md](../../evidence/campaign_v2/claim_3/method.md) | 364 | `d763bc6e1c588ca139080831422fab512365bc8cc67f2aaf39966849b7941e09` |
| [negative_control_output.json](../../evidence/campaign_v2/claim_3/negative_control_output.json) | 164 | `e9c86eb757224c551ea4b34d9aaf0e76e113f4fd01f9877cd2c38a8fe1a50c9a` |
| [raw_results.json](../../evidence/campaign_v2/claim_3/raw_results.json) | 394 | `5ad7b16b068faee5d7462c3fd07d75ebc4249a0babf0223d98ac3943dd5fa5af` |
| [source_audit.md](../../evidence/campaign_v2/claim_3/source_audit.md) | 1212 | `4e22a21e67c04f6973018a51ac0647dc05b8523d3bdfbae2fce88e3e51fd17c7` |
| [verifier_output.json](../../evidence/campaign_v2/claim_3/verifier_output.json) | 697 | `e9457048791be213aaa59475614e7edadd803c70c879f1e3dbb6153cbf456d2e` |

`VERIFIED` is scoped to this finite contract. It is not represented as a formal
proof of the paper's universally quantified theorem.
