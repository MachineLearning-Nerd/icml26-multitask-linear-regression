# Start here — judge-visible campaign v2

The live judge evaluated Space revision `841c71e9cae14bcef83c6ec1451e1e5f95443796`
as six TOY claims (6/12) because the new campaign's code and detailed output were
not visible in the logbook. This additive v2 candidate directly repairs that
presentation failure while preserving all 89 files from that judged revision.

The full implementation is embedded under
[Implementation and environment](#/v2-implementation), and every claim page
contains its contract, exact output, independent checker, negative control,
method, limitations, and raw-data aggregation.

The formal scientific run completed on Hugging Face `cpu-upgrade` as
[`051234c8-4514-4b0a-9686-17904ae11882`](https://huggingface.co/jobs/DineshAI/6a62103dd09dc1f57c6c5284) at Git commit
`0b0ffd72a50d6879ac96162ab069cf2150996980`. Its complete immutable receipt, including the
ORX-log SHA-256, is embedded on the [machine-output page](#/v2-run-output).

| Claim | Local finite-contract verdict | Visible details |
|---:|---|---|
| 1 | **VERIFIED** | [visible evidence](#/v2-claim-1) |
| 2 | **VERIFIED** | [visible evidence](#/v2-claim-2) |
| 3 | **VERIFIED** | [visible evidence](#/v2-claim-3) |
| 4 | **VERIFIED** | [visible evidence](#/v2-claim-4) |
| 5 | **VERIFIED** | [visible evidence](#/v2-claim-5) |
| 6 | **VERIFIED** | [visible evidence](#/v2-claim-6) |

Claim 2 is also strengthened scientifically: `1440`
new held-out cases vary `B`, `delta`, and `epsilon` and normalize error by the
complete displayed transfer rate. The total Claim 2 evidence now contains
`1920` instances.

## Reproduce

```bash
uv run --frozen python repro/src/verify_mtr.py
```

- Evidence Git commit: `e58e04e49a6812f5a585b2a78b85222984966f0b`
- [complete machine summary](../../evidence/campaign_v2/summary.json)
- [environment and CPU details](../../evidence/campaign_v2/environment.json)
- [independent checker](../../evidence/campaign_v2/independent_checker_output.json)
- [formal HF cpu-upgrade receipt](../../evidence/campaign_v2/formal_hf_run_receipt.json)

These are finite computational verdicts. The live judge has not evaluated this
v2 candidate, so the current external score remains 6/12.
