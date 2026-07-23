# Method

We use bounded Hadamard covariates (`||x||=1`, exact `Sigma=I/d`) and Bernoulli
logistic responses, so the GLM assumptions are auditable: residuals are bounded
and hence 1-sub-Gaussian, predictors stay in `[-xi,xi]`, and logistic curvature
has an explicit positive lower bound. The *joint* Algorithm 1 objective is
solved by proximal gradient; independent per-task logistic regression is only
the negative control. Safety, transfer normalization, and m-scaling are measured
over deterministic seeds with fixed `q=1.2`, satisfying `q` greater than or
approximately one in Theorem 4.
