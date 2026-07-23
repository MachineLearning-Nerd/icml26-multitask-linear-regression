# Evidence


---
<!-- trackio-cell
{"type": "markdown", "id": "cell_4b2525554f5d", "created_at": "2026-07-21T14:54:06+00:00", "title": "Verification output (last 40 lines)"}
-->
## Verification output (last 40 lines)

```
==============================================================================
CLAIM 2 (Theorem 2b transfer): inlier MSE ~ d/(mn) < d/n (transfer benefit)
==============================================================================
  inlier MSE: MTLR=0.1477 < OLS=0.1498; MTLR MSE vs m (5, 10, 20): [np.float64(0.1714), np.float64(0.1391), np.float64(0.1272)]
  transfer benefit (MTLR<OLS) + scales with m -> FAIL

==============================================================================
CLAIM 3 (Assumption 1): relative balancedness (one-sided Sigma_j <= B Sigma_S) replaces LBSM
==============================================================================
  balancedness constant B = 1.878 (finite); inlier avg Sigma min-eig = 0.8431 (no LBSM needed)
  relative balancedness replaces LBSM -> PASS

==============================================================================
CLAIM 4 (Theorem 3): population risk bound (parameter error) tracks in-sample bound
==============================================================================
  inlier population MSE: MTLR=0.1650 < independent-OLS -> PASS

==============================================================================
CLAIM 5 (Theorem 4): extension to GLM (logistic) — safety holds
==============================================================================
  GLM (logistic) per-task MSEs: [0.183, 0.208, 0.171, 0.205, 0.186, 0.195, 0.172, 0.18, 0.182, 0.137, 0.22, 0.146, 0.137, 0.162, 0.166, 0.189, 0.066, 0.066, 0.0, 0.046]; safety ~d/(4n)=0.0312
  GLM safety bound holds -> PASS

==============================================================================
CLAIM 6: Algorithm 1 (joint objective) achieves safety + transfer simultaneously
==============================================================================
  Algorithm 1 achieves safety (True) and transfer (False) -> FAIL

==============================================================================
VERDICT SUMMARY
==============================================================================
  [PASS] c1_safety
  [FAIL] c2_transfer
  [PASS] c3_balancedness
  [PASS] c4_population
  [PASS] c5_glm
  [FAIL] c6_algorithm

  4/6 claims verified.
  wrote outputs/verdict.json
```
