# Method

The exact orthogonal-design Gaussian sequence equivalent is solved in common
prediction geometry with the unsquared Algorithm 1 penalty. Separate sweeps vary
`m`, `n`, and `epsilon`. A second held-out factorial uses the exact diagonal
Algorithm 1 solver and varies `B in {1,2,4}`, `epsilon in {0.05,0.1,0.2}`, and
`delta` below, at, and above the heterogeneity-rate knee. Every row records all
three terms in `[Bd/(mn)+min(B delta^2,q^2 d/n)+q^2 B^2 epsilon^2 d/n] zeta`.
The algorithm always receives only observations, dimensions, and the same
formula for lambda with fixed `q=2.0`; the inlier set is used only after fitting.
We fit log-log exponents and bootstrap seed-level 95% confidence intervals.
