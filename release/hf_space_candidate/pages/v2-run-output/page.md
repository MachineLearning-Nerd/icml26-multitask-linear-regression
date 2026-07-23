# V2 complete machine-output summary

This page embeds the generated summary and independent audit so the result is
visible without relying on an external link or the historical toy script.

## Campaign summary

```json
{
  "all_claims_terminal": true,
  "git_sha": "e58e04e49a6812f5a585b2a78b85222984966f0b",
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
  "results": [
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
    },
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
    },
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
    },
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
    },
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
    },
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
  ],
  "runtime_s": 2.75295404199278,
  "verified_count": 6
}
```

## Independent audit

```json
{
  "all_passed": true,
  "checker": "independent_check.py",
  "claims": {
    "1": {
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
    },
    "2": {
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
    },
    "3": {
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
    },
    "4": {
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
    },
    "5": {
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
    },
    "6": {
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
  },
  "imports_campaign_or_mtr": false
}
```

## Formal Hugging Face cpu-upgrade run receipt

```json
{
  "backend": "hf",
  "campaign_runtime_seconds": 7.880034258007072,
  "claim_results": [
    {
      "claim": 1,
      "instances": 320,
      "max_normalized_safety": 1.215486425512729,
      "n_slope": -0.8955391413405795,
      "n_slope_ci": [
        -0.9644513751520792,
        -0.8233636153516495
      ],
      "tasks": 19200,
      "verdict": "VERIFIED"
    },
    {
      "claim": 2,
      "full_rate_instances": 1440,
      "instances": 1920,
      "m_slope": -1.0071764568533954,
      "m_slope_ci": [
        -1.0641963217073154,
        -0.9423121764787507
      ],
      "max_normalized_inlier_error": 0.4516962898136946,
      "n_slope": -1.0000000000000009,
      "n_slope_ci": [
        -1.0454770918046945,
        -0.9509086643888368
      ],
      "verdict": "VERIFIED"
    },
    {
      "claim": 3,
      "negative_control_passed": true,
      "verdict": "VERIFIED"
    },
    {
      "claim": 4,
      "intrinsic_dimension_fallback_ratio": 0.5340931211125345,
      "max_population_risk_over_nu_empirical_risk": 1.0,
      "verdict": "VERIFIED"
    },
    {
      "claim": 5,
      "independent_task_slope": -0.011589739653755772,
      "joint_m_slope": -1.0197039439562752,
      "max_normalized_safety": 0.5502902046170559,
      "max_normalized_transfer": 0.6473303898319587,
      "verdict": "VERIFIED"
    },
    {
      "claim": 6,
      "implementation_sha256": "077880ed0f15367b410f632aea25d3e07f5f7b9279f95ba38fcfd03d890533c6",
      "verdict": "VERIFIED"
    }
  ],
  "completed_at": "2026-07-23T13:00:16.567000+00:00",
  "docker_image": "ghcr.io/astral-sh/uv:python3.12-bookworm",
  "experiment_id": "d68ce490-6dd8-41a1-80e4-ae50b9ed9b49",
  "failed_setup_attempt": {
    "reason": "The generic Python image did not contain uv; exit 127 occurred before scientific execution.",
    "run_id": "198b9a5d-03af-4421-92a6-a9a9b49e0a30"
  },
  "fixed_command": "uv run --frozen python repro/src/verify_mtr.py",
  "flavor": "cpu-upgrade",
  "git_sha": "0b0ffd72a50d6879ac96162ab069cf2150996980",
  "hf_job_id": "DineshAI/6a62103dd09dc1f57c6c5284",
  "hf_job_url": "https://huggingface.co/jobs/DineshAI/6a62103dd09dc1f57c6c5284",
  "independent_checker_passed": true,
  "log_bytes": 4987,
  "orx_log_sha256": "66abaf36d8875fbc66b4205315a0964638b53e38b980da55b3886475bf498d3a",
  "orx_run_id": "051234c8-4514-4b0a-9686-17904ae11882",
  "publication_performed": false,
  "running_seconds": 29,
  "started_at": "2026-07-23T12:59:46.888000+00:00",
  "status": "done",
  "total_job_seconds": 35
}
```

## Environment

```json
{
  "calibration_seeds_excluded_from_validation": [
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
  "cpu_count": 8,
  "fixed_command": "uv run --frozen python repro/src/verify_mtr.py",
  "git_sha": "e58e04e49a6812f5a585b2a78b85222984966f0b",
  "machine": "arm64",
  "numpy": "2.5.1",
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
  "platform": "macOS-26.5.2-arm64-arm-64bit",
  "python": "3.12.11 (main, Aug 18 2025, 19:02:39) [Clang 20.1.4 ]",
  "scipy": "1.18.0",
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
  "timestamp_utc": "2026-07-23T13:04:48.377329+00:00",
  "uv_lock_sha256": "d97dd22b493193aa34f67c478f8f38b378e39cf4c4a23e5b6333b71d61923e42"
}
```
