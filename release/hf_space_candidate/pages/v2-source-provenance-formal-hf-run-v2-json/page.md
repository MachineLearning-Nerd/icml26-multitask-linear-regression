# Complete source — `provenance/formal_hf_run_v2.json`

- SHA-256: `55fe09f659b3b40fd5c5ec6c371ff2620d1afef8fa82d5310bece369bfd8d73b`
- Bytes: `2520`
- [raw source](../../source/campaign_v2/provenance/formal_hf_run_v2.json)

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
