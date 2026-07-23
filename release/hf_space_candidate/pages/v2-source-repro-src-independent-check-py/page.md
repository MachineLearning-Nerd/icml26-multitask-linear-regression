# Complete source — `repro/src/independent_check.py`

- SHA-256: `34d0e29df0dc6cb7c95c23f839ff3ba952fb3ce4b8740da4c8d2f16ecbdce10f`
- Bytes: `14748`
- [raw source](../../source/campaign_v2/repro/src/independent_check.py)

```python
"""Independent, fail-closed audit of the generated claim evidence.

This checker deliberately does not import campaign.py or mtr.py.  It rebuilds
key statistics directly from the durable CSV/JSON outputs and rejects missing,
malformed, inconsistent, or blocked evidence.
"""
from __future__ import annotations

import csv
import hashlib
import json
import math
from pathlib import Path
import sys
from typing import Any

import numpy as np


ROOT = Path(__file__).resolve().parents[2]
ARTIFACT_ROOT = ROOT / ".openresearch" / "artifacts" / "campaign_v2"
PAPER_SHA256 = "c36d3ae1cfd7ce7a1125083361b632ff3f167bdd641b8f3746594707905e9d33"
FIXED_COMMAND = "uv run --frozen python repro/src/verify_mtr.py"


def read_json(path: Path) -> Any:
    with path.open(encoding="utf-8") as handle:
        return json.load(handle)


def read_csv(path: Path) -> list[dict[str, str]]:
    with path.open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def sha256(path: Path) -> str:
    digest = hashlib.sha256()
    with path.open("rb") as handle:
        for block in iter(lambda: handle.read(1 << 20), b""):
            digest.update(block)
    return digest.hexdigest()


def grouped_slope(
    rows: list[dict[str, str]], x_key: str, y_key: str
) -> float:
    xs = sorted({float(row[x_key]) for row in rows})
    means = [
        float(
            np.mean(
                [float(row[y_key]) for row in rows if float(row[x_key]) == x]
            )
        )
        for x in xs
    ]
    return float(np.polyfit(np.log(xs), np.log(means), 1)[0])


def require(condition: bool, message: str, checks: dict[str, bool]) -> None:
    checks[message] = bool(condition)
    if not condition:
        raise AssertionError(message)


def common_claim_checks(claim: int, checks: dict[str, bool]) -> dict[str, Any]:
    directory = ARTIFACT_ROOT / f"claim_{claim}"
    required = [
        "claim_contract.json",
        "source_audit.md",
        "method.md",
        "limitations.md",
        "negative_control_output.json",
        "verifier_output.json",
        "EVAL.md",
    ]
    require(
        all((directory / name).is_file() for name in required),
        "required_claim_files_present",
        checks,
    )
    contract = read_json(directory / "claim_contract.json")
    verifier = read_json(directory / "verifier_output.json")
    negative = read_json(directory / "negative_control_output.json")
    require(contract["claim_id"] == claim, "contract_claim_id_matches", checks)
    require(verifier["claim"] == claim, "verifier_claim_id_matches", checks)
    require(
        contract["fixed_command"] == FIXED_COMMAND,
        "fixed_command_matches",
        checks,
    )
    require(
        contract["paper"]["sha256"] == PAPER_SHA256,
        "paper_hash_matches",
        checks,
    )
    require(
        verifier["verdict"] in {"VERIFIED", "FALSIFIED", "BLOCKED"},
        "verdict_vocabulary_valid",
        checks,
    )
    require(verifier["verdict"] == "VERIFIED", "claim_is_verified", checks)
    require(
        all(value is True for value in verifier["checks"].values()),
        "reported_checks_all_true",
        checks,
    )
    require(
        negative.get("expected_failure_observed") is True
        or negative.get("worst_eigenvector_violation_observed") is True,
        "negative_control_failed_as_expected",
        checks,
    )
    return verifier


def check_claim1(checks: dict[str, bool]) -> None:
    verifier = common_claim_checks(1, checks)
    rows = read_csv(ARTIFACT_ROOT / "claim_1" / "raw_results.csv")
    require(len(rows) == 320, "claim1_has_320_heldout_instances", checks)
    require(
        {row["mode"] for row in rows}
        == {"rank_deficient", "decaying", "finite_B8", "infinite_B"},
        "claim1_all_geometry_modes_present",
        checks,
    )
    require(
        all(row["converged"] == "True" for row in rows),
        "claim1_all_solvers_converged",
        checks,
    )
    observed_max = max(float(row["max_normalized_safety"]) for row in rows)
    require(observed_max <= 1.25, "claim1_raw_safety_threshold", checks)
    require(
        abs(observed_max - float(verifier["max_normalized_safety"])) <= 1e-12,
        "claim1_reported_max_matches_raw",
        checks,
    )
    require(
        grouped_slope(rows, "n", "mean_task_mse") < -0.55,
        "claim1_raw_n_slope",
        checks,
    )


def check_claim2(checks: dict[str, bool]) -> None:
    verifier = common_claim_checks(2, checks)
    rows = read_csv(ARTIFACT_ROOT / "claim_2" / "raw_results.csv")
    require(len(rows) == 1920, "claim2_has_1920_heldout_instances", checks)
    require(
        {row["sweep"] for row in rows}
        == {"m", "n", "epsilon", "full_rate"},
        "claim2_all_sweeps_present",
        checks,
    )
    require(
        all(row["oracle_inputs_used"] == "False" for row in rows),
        "claim2_no_oracle_inputs",
        checks,
    )
    require(
        all(row["converged"] == "True" for row in rows),
        "claim2_all_solvers_converged",
        checks,
    )
    observed_max = max(float(row["normalized_max"]) for row in rows)
    require(observed_max <= 1.0, "claim2_raw_transfer_threshold", checks)
    require(
        abs(observed_max - float(verifier["max_normalized_inlier_error"]))
        <= 1e-12,
        "claim2_reported_max_matches_raw",
        checks,
    )
    m_rows = [row for row in rows if row["sweep"] == "m"]
    n_rows = [row for row in rows if row["sweep"] == "n"]
    require(
        -1.35 <= grouped_slope(m_rows, "m", "mean_inlier_mse") <= -0.55,
        "claim2_raw_m_slope",
        checks,
    )
    require(
        -1.35 <= grouped_slope(n_rows, "n", "mean_inlier_mse") <= -0.55,
        "claim2_raw_n_slope",
        checks,
    )
    full_rate = [row for row in rows if row["sweep"] == "full_rate"]
    require(len(full_rate) == 1440, "claim2_full_rate_factorial_size", checks)
    require(
        {float(row["B"]) for row in full_rate} == {1.0, 2.0, 4.0}
        and {float(row["delta_over_rate_knee"]) for row in full_rate}
        == {0.0, 0.5, 1.0, 2.0}
        and {float(row["epsilon"]) for row in full_rate}
        == {0.05, 0.1, 0.2},
        "claim2_full_rate_factorial_levels",
        checks,
    )
    require(
        all(row["B_condition_holds"] == "True" for row in full_rate),
        "claim2_full_rate_B_condition",
        checks,
    )
    for row in rows:
        B = float(row["B"])
        m = int(row["m"])
        n = int(row["n"])
        d = int(row["d"])
        epsilon = float(row["epsilon"])
        delta = float(row["delta"])
        transfer = B * d / (m * n)
        heterogeneity = min(B * delta**2, 4.0 * d / n)
        contamination = 4.0 * B**2 * epsilon**2 * d / n
        expected = (
            transfer + heterogeneity + contamination
        ) * math.log(16.0 * m / 0.05)
        require(
            abs(float(row["transfer_component"]) - transfer) <= 1e-12,
            "claim2_transfer_component_recomputed",
            checks,
        )
        require(
            abs(float(row["heterogeneity_component"]) - heterogeneity) <= 1e-12,
            "claim2_heterogeneity_component_recomputed",
            checks,
        )
        require(
            abs(float(row["contamination_component"]) - contamination) <= 1e-12,
            "claim2_contamination_component_recomputed",
            checks,
        )
        require(
            abs(float(row["displayed_transfer_rate"]) - expected) <= 1e-12,
            "claim2_complete_rate_recomputed",
            checks,
        )
    negative_rows = read_csv(
        ARTIFACT_ROOT / "claim_2" / "negative_control_raw.csv"
    )
    require(
        max(float(row["normalized_error"]) for row in negative_rows) > 3.0,
        "claim2_analytic_pooling_negative_fails",
        checks,
    )


def check_claim3(checks: dict[str, bool]) -> None:
    common_claim_checks(3, checks)
    rows = read_json(ARTIFACT_ROOT / "claim_3" / "raw_results.json")
    by_case = {row["case"]: row for row in rows}
    require(
        set(by_case)
        == {
            "shared_rank_deficient",
            "severe_eigendecay",
            "paper_zero_task_example",
        },
        "claim3_constructive_cases_present",
        checks,
    )
    require(
        abs(float(by_case["shared_rank_deficient"]["B"]) - 1.0) < 1e-10
        and float(by_case["shared_rank_deficient"]["rho_min"]) == 0.0,
        "claim3_rank_deficient_exact_B",
        checks,
    )
    require(
        abs(float(by_case["severe_eigendecay"]["B"]) - 1.0) < 1e-8
        and float(by_case["severe_eigendecay"]["prior_inverse_rho_squared"])
        >= 1e15,
        "claim3_eigendecay_exact_B",
        checks,
    )
    require(
        abs(float(by_case["paper_zero_task_example"]["B"]) - 8.0 / 3.0)
        < 1e-9,
        "claim3_paper_example_exact_B",
        checks,
    )


def check_claim4(checks: dict[str, bool]) -> None:
    verifier = common_claim_checks(4, checks)
    comp = read_csv(ARTIFACT_ROOT / "claim_4" / "comparability_raw.csv")
    proj = read_csv(ARTIFACT_ROOT / "claim_4" / "projection_raw.csv")
    fallback = read_csv(ARTIFACT_ROOT / "claim_4" / "fallback_raw.csv")
    require(len(comp) == 50, "claim4_comparability_case_count", checks)
    require(len(proj) == 100, "claim4_projection_case_count", checks)
    require(len(fallback) == 4, "claim4_fallback_case_count", checks)
    max_ratio = max(float(row["max_ratio_over_nu"]) for row in comp)
    require(max_ratio <= 1.0 + 1e-12, "claim4_raw_comparability", checks)
    require(
        all(float(row["after"]) <= float(row["before"]) + 2e-10 for row in proj),
        "claim4_raw_projection_nonincrease",
        checks,
    )
    fallback_max = max(float(row["normalized_gap"]) for row in fallback)
    require(fallback_max <= 0.55, "claim4_raw_fallback_threshold", checks)
    require(
        abs(fallback_max - float(verifier["max_fallback_normalized_gap"]))
        <= 1e-12,
        "claim4_reported_fallback_matches_raw",
        checks,
    )


def check_claim5(checks: dict[str, bool]) -> None:
    verifier = common_claim_checks(5, checks)
    rows = read_csv(ARTIFACT_ROOT / "claim_5" / "raw_results.csv")
    scaling = read_csv(ARTIFACT_ROOT / "claim_5" / "scaling_raw.csv")
    require(len(rows) == 36, "claim5_has_36_factorial_instances", checks)
    require(len(scaling) == 18, "claim5_has_18_scaling_instances", checks)
    require(
        all(row["converged"] == "True" for row in rows + scaling),
        "claim5_all_joint_solvers_converged",
        checks,
    )
    require(
        max(float(row["max_parameter_norm"]) for row in rows) < 2.5,
        "claim5_raw_domain_constraint",
        checks,
    )
    require(
        max(float(row["max_predictor_abs"]) for row in rows) < 2.5,
        "claim5_raw_predictor_bound",
        checks,
    )
    require(
        max(float(row["max_safety_normalized"]) for row in rows) <= 1.5,
        "claim5_raw_safety_threshold",
        checks,
    )
    require(
        max(float(row["max_inlier_transfer_normalized"]) for row in rows)
        <= 1.5,
        "claim5_raw_transfer_threshold",
        checks,
    )
    require(
        grouped_slope(scaling, "m", "mean_inlier_mse") < -0.45,
        "claim5_raw_joint_m_slope",
        checks,
    )
    require(
        grouped_slope(scaling, "m", "itl_mean_inlier_mse") > -0.35,
        "claim5_raw_itl_negative_slope",
        checks,
    )
    require(
        float(verifier["alpha_l"]) > 0.05,
        "claim5_positive_curvature",
        checks,
    )


def check_claim6(checks: dict[str, bool]) -> None:
    verifier = common_claim_checks(6, checks)
    raw = read_json(ARTIFACT_ROOT / "claim_6" / "raw_results.json")
    require(
        float(raw["max_prediction_identity_abs_error"]) <= 2e-12,
        "claim6_raw_prediction_identity",
        checks,
    )
    require(
        abs(float(raw["unsquared_ratio_p2v_over_pv"]) - 2.0) <= 1e-12,
        "claim6_raw_degree_one",
        checks,
    )
    require(
        abs(float(raw["squared_ratio_p2v_over_pv"]) - 4.0) <= 1e-12,
        "claim6_squared_negative_degree_two",
        checks,
    )
    exact = float(raw["exact_objective"])
    require(
        abs(float(raw["admm"]["objective"]) - exact) <= 2e-6,
        "claim6_raw_admm_objective",
        checks,
    )
    require(
        max(abs(float(value) - exact) for value in raw["scipy_huber_objectives"])
        <= 2e-7,
        "claim6_raw_scipy_objective",
        checks,
    )
    require(
        float(raw["squared_candidate_objective_gap"]) > 1e-3,
        "claim6_squared_negative_gap",
        checks,
    )
    require(
        verifier["implementation_sha256"]
        == sha256(ROOT / "repro" / "src" / "mtr.py"),
        "claim6_implementation_hash_matches",
        checks,
    )


def write_outputs(outputs: dict[str, Any]) -> None:
    encoded = json.dumps(outputs, indent=2, sort_keys=True) + "\n"
    (ARTIFACT_ROOT / "independent_checker_output.json").write_text(
        encoded, encoding="utf-8"
    )
    for claim in range(1, 7):
        claim_output = outputs["claims"].get(str(claim), {})
        (ARTIFACT_ROOT / f"claim_{claim}" / "independent_checker_output.json").write_text(
            json.dumps(claim_output, indent=2, sort_keys=True) + "\n",
            encoding="utf-8",
        )


def main() -> int:
    outputs: dict[str, Any] = {
        "checker": "independent_check.py",
        "imports_campaign_or_mtr": False,
        "claims": {},
        "all_passed": False,
    }
    try:
        for claim, checker in enumerate(
            [
                check_claim1,
                check_claim2,
                check_claim3,
                check_claim4,
                check_claim5,
                check_claim6,
            ],
            1,
        ):
            checks: dict[str, bool] = {}
            checker(checks)
            outputs["claims"][str(claim)] = {
                "passed": True,
                "checks": checks,
            }
        outputs["all_passed"] = True
        write_outputs(outputs)
        print("INDEPENDENT_CHECK all_claims=PASS claims=6", flush=True)
        return 0
    except Exception as error:
        outputs["claims"].setdefault(
            str(claim),
            {
                "passed": False,
                "checks": checks,
                "error": f"{type(error).__name__}: {error}",
            },
        )
        write_outputs(outputs)
        print(
            f"INDEPENDENT_CHECK claim={claim} status=FAIL "
            f"error={type(error).__name__}:{error}",
            file=sys.stderr,
            flush=True,
        )
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
```
