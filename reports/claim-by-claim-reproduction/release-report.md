# V2 publication report — awaiting judge

## Current external state

- Original judged baseline: **4/12**, Space and judge head
  `d1b760f8924ad96e1cdebe531b9cd89ceadbc8fb`.
- Previous judged Space revision:
  `841c71e9cae14bcef83c6ec1451e1e5f95443796`.
- Current published Space: `DineshAI/D5Ijcnz1L9` at
  `615f505cbe34e903ab2532a11d4fc3c6c2135034`.
- Latest live verdict dataset revision:
  `a48f7abc2e7b3e30d7e0ec13c785d708e50c87d6`.
- Current live assessment of the previous revision: six **TOY** verdicts,
  implying **6/12**. The judge
  explicitly said the detailed campaign code and output were not visible in
  the logbook. No score increase is claimed for this unpublished candidate.

## What changed

The candidate keeps the existing 89-file published Space as an additive base
and inserts a new first logbook section. It exposes:

- every consequential implementation file in full, with SHA-256 hashes;
- a contract, source audit, method, raw aggregation, verifier output,
  independent checker, negative control, limitations, and evidence manifest
  for each claim;
- the complete formal Hugging Face `cpu-upgrade` run receipt;
- a strengthened Claim 2 experiment with 1,920 held-out instances, including a
  1,440-instance factorial over `B={1,2,4}`,
  `delta/rate-knee={0,0.5,1,2}`, `epsilon={0.05,0.1,0.2}`, and 40 seeds;
- an independent recomputation of every term in the displayed Theorem 2 rate.

## Formal compute receipt

- Scientific branch:
  `orx/judge-visible-implementation-and-full-transfer-r`
- Scientific Git SHA:
  `0b0ffd72a50d6879ac96162ab069cf2150996980`
- ORX run: `051234c8-4514-4b0a-9686-17904ae11882`
- Hugging Face job:
  `DineshAI/6a62103dd09dc1f57c6c5284`
- Backend/flavor: Hugging Face `cpu-upgrade`, 8 vCPU, 32 GB RAM
- Image: `ghcr.io/astral-sh/uv:python3.12-bookworm`
- Fixed command:

  ```bash
  uv run --frozen python repro/src/verify_mtr.py
  ```

- Scientific campaign runtime: 7.880 seconds
- Complete successful HF job runtime: 35 seconds
- ORX log SHA-256:
  `66abaf36d8875fbc66b4205315a0964638b53e38b980da55b3886475bf498d3a`
- GPU use: none

The first HF attempt,
`198b9a5d-03af-4421-92a6-a9a9b49e0a30`, stopped before scientific execution
because the generic Python image lacked `uv`. The successful retry used the
official uv image without changing the fixed command or scientific commit.

At the current documented rate of $0.0005 per CPU Upgrade minute, the two
sub-minute HF attempts are approximately $0.001 if each is rounded to one
billed minute. The Hugging Face billing page remains authoritative for the
exact charge. The supervised local materialization run took 2.753 seconds of
scientific runtime.

## Claim-by-claim result

| Claim | Candidate verdict | Direct evidence answering the judge |
|---:|---|---|
| 1 | VERIFIED | 320 held-out instances and 19,200 task evaluations across four covariance regimes; worst normalized safety 1.215; n-slope -0.896, 95% CI [-0.964, -0.823]. |
| 2 | VERIFIED | Full displayed-rate factorial plus m/n scaling; max normalized error 0.452; m-slope -1.007, CI [-1.064, -0.942]; n-slope -1.000, CI [-1.045, -0.951]. |
| 3 | VERIFIED | Exact rank-deficient, zero-task, and k^-4 decaying spectra; finite one-sided B with rho=0 or 1e-8; disjoint-support negative control gives infinite B. |
| 4 | VERIFIED | Worst-direction empirical/population comparability, 100 projection checks, and an intrinsic-dimension fallback when nu is infinite. |
| 5 | VERIFIED | Joint bounded-domain multi-task logistic objective, not per-task IRLS; joint m-slope -1.020 versus independent-task slope -0.012. |
| 6 | VERIFIED | Full objective implementation is visible; exact Huber reduction, ADMM, and independent SciPy minimization agree, while a squared-penalty negative control separates. |

These verdicts apply only to the committed finite machine contracts. They are
not represented as proofs of the paper's universal theorems.

## Experiment tree

| Node | Commit | Outcome |
|---|---|---|
| Judged locked baseline | `b5bd195` | Reproduced the old small-scale checks. |
| Faithful seminorm solver | `abdd4b6` | Fail-closed; Claims 1–2 blocked. |
| Theory-sized q | `4e96575` | Fail-closed; Claims 1–2 still blocked. |
| Held-out constants and analytic control | `f54a78e` | Six finite-contract verifiers and independent checker passed. |
| Durable v1 evidence | `7445b6e` | Published; judge gave six TOY verdicts because code was not visible. |
| Judge-visible v2 | `0b0ffd7` | Full source/output plus strengthened Claim 2; formal HF run passed. |
| Durable v2 release candidate | `e58e04e` | HF receipt embedded; release gate passed; not published. |

## Release-gate result

- Candidate files: 184
- Exact changed text-only upload paths: 96
- Current 89-file published tree is a subset of the candidate.
- All unchanged published files retain their SHA-256 hashes.
- Original 17-file judged revision remains archived and reachable.
- All logbook page targets exist.
- Every consequential source file is embedded and hash-matched.
- All six negative controls fail in their intended direction.
- Independent checker: PASS for all claims.
- Secret-pattern scan: PASS.
- Candidate logbook: valid.
- Candidate gate recorded publication as false before approval, as intended.
- Publication subsequently completed at
  `615f505cbe34e903ab2532a11d4fc3c6c2135034`; an immutable download matched all
  184 manifest files byte-for-byte.

The exact upload allowlist is `release/hf_upload_allowlist.txt`; its per-file
SHA-256 and byte counts are in `release/hf_upload_manifest.json`. The complete
candidate is under `release/hf_space_candidate/`.

- Allowlist SHA-256:
  `eefbceb0cfa34f56dc69a7532e1a4b5f5241bc0b5833e1542697135519c98cb8`
- Upload-manifest SHA-256:
  `e8050c0bb225f8e220e15f665291b160c2069bdb4c484a6f916b4c4de525d29b`

## Compute commands used for the formal and release runs

```bash
orx exp run d68ce490-6dd8-41a1-80e4-ae50b9ed9b49 --backend hf --flavor cpu-upgrade --timeout 2h
orx exp run d68ce490-6dd8-41a1-80e4-ae50b9ed9b49 --backend hf --flavor cpu-upgrade --timeout 2h --image ghcr.io/astral-sh/uv:python3.12-bookworm
orx exp wait d68ce490-6dd8-41a1-80e4-ae50b9ed9b49 --timeout 60
orx logs 051234c8-4514-4b0a-9686-17904ae11882
orx exp run 8cc63016-412e-4235-89d1-ff6d8d8d37af --backend local
orx exp wait 8cc63016-412e-4235-89d1-ff6d8d8d37af --timeout 60
orx logs 4ceb0457-c3e7-4663-9020-3a3e9435d136
```

Every experiment node inherited the same scientific command:

```bash
uv run --frozen python repro/src/verify_mtr.py
```

## Publication status

The explicitly approved 96-path text-only candidate was uploaded only to
`DineshAI/D5Ijcnz1L9`. The exact revision was independently downloaded and
verified, and the paper is marked awaiting judge. No score increase is claimed
until a later live judge verdict exists.
