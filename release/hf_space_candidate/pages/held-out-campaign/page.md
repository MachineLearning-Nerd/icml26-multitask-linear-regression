# Held-out claim campaign

This additive campaign addresses every criticism in the 4/12 judge record while
preserving all historical pages. It uses the paper's unsquared joint
prediction-space objective, held-out seeds, direct singular/decaying covariance
cases, the Theorem 3 comparability and fallback structure, and the joint
Algorithm 1 for the GLM.

| Claim | Local contract verdict | Details |
|---:|---|---|
| 1 | **VERIFIED** | [evidence](#/campaign-claim-1) |
| 2 | **VERIFIED** | [evidence](#/campaign-claim-2) |
| 3 | **VERIFIED** | [evidence](#/campaign-claim-3) |
| 4 | **VERIFIED** | [evidence](#/campaign-claim-4) |
| 5 | **VERIFIED** | [evidence](#/campaign-claim-5) |
| 6 | **VERIFIED** | [evidence](#/campaign-claim-6) |

The independent checker reports **PASS for all six claims**. These are local,
finite-scope verdicts. The live judge has not evaluated this candidate, so no
score increase is claimed.

## Reproduce

```bash
uv run --frozen python repro/src/verify_mtr.py
```

- Winning evidence commit: `f54a78e664a5151ef9df1522c107efbff95c8c7c`
- Formal local run wall time: 55 seconds
- Hardware: local CPU; no GPU and no Hugging Face compute
- Compute cost: $0
- [environment](../../evidence/campaign_v1/environment.json)
- [campaign summary](../../evidence/campaign_v1/summary.json)
- [independent checker](../../evidence/campaign_v1/independent_checker_output.json)

The exact judged revision remains preserved at
`DineshAI/D5Ijcnz1L9@d1b760f8924ad96e1cdebe531b9cd89ceadbc8fb`.
