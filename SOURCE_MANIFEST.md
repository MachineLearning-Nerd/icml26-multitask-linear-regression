# Source manifest

This file identifies the paper snapshot, scientific source, and evidence
artifacts behind the current finite-contract verdicts. A hash or receipt
proves what was run; it does not turn a finite experiment into a proof of a
universal theorem.

## Paper source

| Field | Value |
| --- | --- |
| Title | *Multi-task Linear Regression without Eigenvalue Lower Bounds: Adaptivity, Robustness, and Safety* |
| Author | Seok-Jin Kim |
| Official record | [arXiv:2605.17126v2](https://arxiv.org/abs/2605.17126) |
| Official PDF | [arxiv.org/pdf/2605.17126](https://arxiv.org/pdf/2605.17126) |
| OpenReview | [D5Ijcnz1L9](https://openreview.net/forum?id=D5Ijcnz1L9) |
| Retrieved source | https://ar5iv.labs.arxiv.org/html/2605.17126 |
| Retrieved at | `2026-07-23T09:32:00Z` |
| Bytes | `1,418,944` |
| SHA-256 | `c36d3ae1cfd7ce7a1125083361b632ff3f167bdd641b8f3746594707905e9d33` |

The source anchors preserved by the contracts are Algorithm 1, Assumption 1,
the GLM assumption, the task-relatedness definition, and Theorems 2–4. The
machine-readable copy is
[the paper-source manifest](provenance/paper_source.json).

## Scientific source

| Field | Value |
| --- | --- |
| Judge-visible implementation commit | `0b0ffd72a50d6879ac96162ab069cf2150996980` |
| Durable v2 evidence commit | `e58e04e49a6812f5a585b2a78b85222984966f0b` |
| Fixed command | `uv run --frozen python repro/src/verify_mtr.py` |
| Environment | Python 3.12, locked by `uv.lock` |
| Formal image | `ghcr.io/astral-sh/uv:python3.12-bookworm` |
| Formal backend | Hugging Face `cpu-upgrade`; no GPU |

The [formal HF receipt](provenance/formal_hf_run_v2.json) records the
successful job, runtime, ORX run, log hash, and independent-check result.

## Evidence artifacts

The authoritative finite-contract release is
`.openresearch/artifacts/campaign_v2/`. Each claim has a contract, source
audit, method, raw aggregation, verifier output, independent check, negative
control, and limitations. The key files are:

- `summary.json` — six claim results and headline metrics;
- `independent_checker_output.json` — independent recomputation result;
- `claim_1/` through `claim_6/` — claim-local contracts and evidence;
- `raw/` — machine-generated CSV/JSON observations;
- `negative_controls/` — controls that must fail in the intended direction.

The current release summary is [publication_gate.json](publication_gate.json).
The claim-by-claim interpretation and boundaries are in
[AUDIT_REPORT.md](AUDIT_REPORT.md).

## External receipt

- Successful Hugging Face job:
  [DineshAI/6a62103dd09dc1f57c6c5284](https://huggingface.co/jobs/DineshAI/6a62103dd09dc1f57c6c5284)
- ORX run: `051234c8-4514-4b0a-9686-17904ae11882`
- ORX log SHA-256: `66abaf36d8875fbc66b4205315a0964638b53e38b980da55b3886475bf498d3a`
- Published judge-visible Space revision:
  `615f505cbe34e903ab2532a11d4fc3c6c2135034`

The Space is still awaiting a new judge evaluation. Its prior judged revision
is recorded as `6/12`; this repository does not claim an improved external
score.

## Interpretation

`VERIFIED_SCOPED` means that the committed finite machine contract passed its
producer, independent checker, and negative controls. It does not mean that
Claims 1–6 have been proved for every covariance, design, task population, or
optimization instance in the paper.
