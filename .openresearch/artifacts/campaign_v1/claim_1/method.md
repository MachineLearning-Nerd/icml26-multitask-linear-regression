# Method

We instantiate the exact fixed-design Gaussian sequence reduction at paper scale
(`m=60,d=40,n in {200,800}`) and solve the stated unsquared-seminorm objective.
The four geometries directly include rank deficiency, severe eigendecay, finite
`B=8`, and a disjoint-support `B=infinity` case. Every task is evaluated, not
only the inliers. We fix `q=2.0`, satisfying the source's `q` sufficiently-large
constant requirement. Seeds 0--19 were used only to calibrate the unspecified
universal constant; this experiment validates the predeclared 1.25 threshold
on 40 disjoint seeds (20--59). The threshold is normalized by the displayed
`q^2(d/n)zeta` rate.
