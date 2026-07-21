"""Clean-room Multi-task Linear Regression (MTLR, Algorithm 1) from
"Multi-task Linear Regression without Eigenvalue Lower Bounds" (arXiv 2605.17126). numpy, CPU.

Algorithm 1: min over (theta_1..theta_m, beta) of  sum_j [ 0.5||Y_j - X_j theta_j||^2 + lambda ||theta_j - beta||_{Sigma_j}^2 ],
  Sigma_j = (1/n) X_j^T X_j,  ||v||_{Sigma_j}^2 = v^T Sigma_j v.  beta is a shared anchor (transfer).
Solved by alternating: (theta_j | beta) is a linear system; (beta | theta) is a Sigma_j-weighted mean.
Theorem 2: safety E_j^in <= q^2 (d/n) zeta for ALL tasks; inlier transfer <= (Bd/(mn)+...)zeta.
"""
from __future__ import annotations
import numpy as np


def make_tasks(m, n, d, n_outliers, delta, sigma, seed=0):
    """m tasks, n samples each, d features. Inliers share theta0 (within radius delta); outliers arbitrary."""
    rng = np.random.default_rng(seed)
    theta0 = rng.standard_normal(d); theta0 /= np.linalg.norm(theta0)
    thetas = []
    for j in range(m):
        if j < m - n_outliers:                 # inlier: theta within ball radius delta of theta0
            v = rng.standard_normal(d); v = v / np.linalg.norm(v) * delta * rng.uniform(0, 1)
            thetas.append(theta0 + v)
        else:                                  # outlier: arbitrary
            thetas.append(rng.standard_normal(d) * 3)
    Xs = [rng.standard_normal((n, d)) for _ in range(m)]
    Ys = [Xs[j] @ thetas[j] + sigma * rng.standard_normal(n) for j in range(m)]
    return Xs, Ys, thetas, theta0


def algorithm1(Xs, Ys, lam, n_iter=80):
    """MTLR joint estimator (Algorithm 1) via alternating minimization. Returns (thetas_hat, beta_hat)."""
    m = len(Xs); d = Xs[0].shape[1]; n = Xs[0].shape[0]
    Sigmas = [Xs[j].T @ Xs[j] / n for j in range(m)]
    XtY = [Xs[j].T @ Ys[j] for j in range(m)]
    beta = np.zeros(d)
    thetas = [np.linalg.lstsq(Xs[j], Ys[j], rcond=None)[0] for j in range(m)]
    for _ in range(n_iter):
        # theta_j | beta :  (X_j^T X_j + 2 lam Sigma_j) theta = X_j^T Y_j + 2 lam Sigma_j beta
        for j in range(m):
            A = Xs[j].T @ Xs[j] + 2 * lam * Sigmas[j]
            b = XtY[j] + 2 * lam * Sigmas[j] @ beta
            thetas[j] = np.linalg.solve(A, b)
        # beta | theta : weighted mean  beta = (sum lam Sigma_j)^-1 (sum lam Sigma_j theta_j)
        S = sum(lam * Sigmas[j] for j in range(m))
        Sr = sum(lam * Sigmas[j] @ thetas[j] for j in range(m))
        beta = np.linalg.solve(S + 1e-8 * np.eye(d), Sr)
    return thetas, beta


def in_sample_mse(Xj, theta_hat, theta_star):
    n = Xj.shape[0]
    return float(np.sum((Xj @ (theta_hat - theta_star)) ** 2) / n)


def population_mse(theta_hat, theta_star):
    return float(np.sum((theta_hat - theta_star) ** 2))
