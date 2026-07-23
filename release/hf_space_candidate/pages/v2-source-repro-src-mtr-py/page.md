# Complete source — `repro/src/mtr.py`

- SHA-256: `077880ed0f15367b410f632aea25d3e07f5f7b9279f95ba38fcfd03d890533c6`
- Bytes: `13829`
- [raw source](../../source/campaign_v2/repro/src/mtr.py)

```python
"""Faithful CPU implementations for arXiv:2605.17126.

The paper's Algorithm 1 uses the *unsquared* empirical-covariance seminorm

    sum_j f_j(theta_j) + lambda_j ||theta_j - beta||_{Sigma_j}.

The original judged reproduction accidentally squared this penalty.  This
module implements the stated objective for diagonal linear designs with ADMM,
an exact common-geometry reduction used for large rate sweeps, and a proximal
gradient solver for the bounded logistic GLM experiment.
"""
from __future__ import annotations

from dataclasses import dataclass
import math
from typing import Iterable

import numpy as np
from scipy.linalg import hadamard
from scipy.special import expit


def _row_shrink(values: np.ndarray, thresholds: np.ndarray | float) -> np.ndarray:
    """Row-wise proximal map of weighted Euclidean norms."""
    values = np.asarray(values, dtype=float)
    norms = np.linalg.norm(values, axis=1)
    thresholds = np.broadcast_to(np.asarray(thresholds, dtype=float), norms.shape)
    scale = np.maximum(0.0, 1.0 - thresholds / np.maximum(norms, 1e-300))
    return values * scale[:, None]


def linear_objective(
    sufficient: np.ndarray,
    variances: np.ndarray,
    theta: np.ndarray,
    beta: np.ndarray,
    lam: np.ndarray | float,
) -> float:
    """Algorithm 1's equal-sample linear objective, up to a data-only constant."""
    sufficient = np.asarray(sufficient, dtype=float)
    variances = np.asarray(variances, dtype=float)
    theta = np.asarray(theta, dtype=float)
    beta = np.asarray(beta, dtype=float)
    lam = np.broadcast_to(np.asarray(lam, dtype=float), (len(theta),))
    loss = 0.5 * np.sum(variances * (theta - sufficient) ** 2)
    disagreement = np.sqrt(np.sum(variances * (theta - beta) ** 2, axis=1))
    return float(loss + np.dot(lam, disagreement))


@dataclass
class LinearADMMResult:
    theta: np.ndarray
    beta: np.ndarray
    objective: float
    iterations: int
    primal_residual: float
    dual_residual: float
    converged: bool


def solve_linear_diagonal_admm(
    sufficient: np.ndarray,
    variances: np.ndarray,
    lam: np.ndarray | float,
    *,
    rho: float = 1.0,
    max_iter: int = 4_000,
    atol: float = 2e-8,
    rtol: float = 2e-7,
) -> LinearADMMResult:
    """Solve the exact nonsmooth Algorithm 1 objective for diagonal Sigmas.

    `sufficient[j]` is a minimum-norm taskwise least-squares sufficient
    statistic and `variances[j]` is diag(Sigma_j).  The x-update is solved
    coordinate-wise in closed form; the z-update is exact group shrinkage.
    Zero-variance directions are retained and therefore exercise singular
    empirical covariance matrices without adding an eigenvalue floor.
    """
    sufficient = np.asarray(sufficient, dtype=float)
    variances = np.asarray(variances, dtype=float)
    if sufficient.shape != variances.shape or sufficient.ndim != 2:
        raise ValueError("sufficient and variances must have matching (m,d) shape")
    if np.any(variances < 0):
        raise ValueError("variances must be nonnegative")
    m, d = sufficient.shape
    lam_vec = np.broadcast_to(np.asarray(lam, dtype=float), (m,)).copy()
    if np.any(lam_vec < 0):
        raise ValueError("lambda must be nonnegative")

    observed = variances > 0
    sqrt_var = np.sqrt(variances)
    denom = np.sum(variances, axis=0)
    beta = np.divide(
        np.sum(variances * sufficient, axis=0),
        denom,
        out=np.zeros(d),
        where=denom > 0,
    )
    theta = np.where(observed, sufficient, beta)
    z = sqrt_var * (theta - beta)
    u = np.zeros_like(z)
    primal = dual = math.inf
    converged = False

    for iteration in range(1, max_iter + 1):
        # Exact joint (theta, beta) update.  h = z-u and c=L^+h.
        h = z - u
        c = np.divide(h, sqrt_var, out=np.zeros_like(h), where=observed)
        beta = np.divide(
            np.sum(variances * (sufficient - c), axis=0),
            denom,
            out=np.zeros(d),
            where=denom > 0,
        )
        theta = np.where(
            observed,
            (sufficient + rho * beta + rho * c) / (1.0 + rho),
            beta,
        )

        linear_disagreement = sqrt_var * (theta - beta)
        z_old = z.copy()
        z = _row_shrink(linear_disagreement + u, lam_vec / rho)
        u += linear_disagreement - z

        primal = float(np.linalg.norm(linear_disagreement - z))
        dual = float(rho * np.linalg.norm(sqrt_var * (z - z_old)))
        scale_p = max(
            float(np.linalg.norm(linear_disagreement)),
            float(np.linalg.norm(z)),
            1.0,
        )
        scale_d = max(float(np.linalg.norm(sqrt_var * u)), 1.0)
        if primal <= atol * math.sqrt(m * d) + rtol * scale_p and dual <= (
            atol * math.sqrt(m * d) + rtol * scale_d
        ):
            converged = True
            break

    return LinearADMMResult(
        theta=theta,
        beta=beta,
        objective=linear_objective(sufficient, variances, theta, beta, lam_vec),
        iterations=iteration,
        primal_residual=primal,
        dual_residual=dual,
        converged=converged,
    )


@dataclass
class SharedGeometryResult:
    theta_z: np.ndarray
    beta_z: np.ndarray
    objective: float
    iterations: int
    gradient_norm: float
    converged: bool


def _huber_radial_objective(points: np.ndarray, center: np.ndarray, lam: float) -> float:
    radii = np.linalg.norm(points - center, axis=1)
    values = np.where(
        radii <= lam,
        0.5 * radii**2,
        lam * radii - 0.5 * lam**2,
    )
    return float(np.sum(values))


def solve_shared_geometry(
    sufficient_z: np.ndarray,
    lam: float,
    *,
    max_iter: int = 20_000,
    tol: float = 2e-11,
) -> SharedGeometryResult:
    """Exact common-Sigma reduction of Algorithm 1.

    In prediction-normalized coordinates z=Sigma^(1/2)theta, eliminating each
    task parameter turns the beta problem into a convex radial Huber location
    problem.  Fixed-point IRLS solves that problem and task parameters are then
    recovered by the exact group-shrinkage proximal map.
    """
    points = np.asarray(sufficient_z, dtype=float)
    if points.ndim != 2 or len(points) == 0 or lam <= 0:
        raise ValueError("points must be nonempty 2-D and lambda positive")
    center = np.median(points, axis=0)
    converged = False
    for iteration in range(1, max_iter + 1):
        delta = center - points
        radii = np.linalg.norm(delta, axis=1)
        weights = np.minimum(1.0, lam / np.maximum(radii, 1e-300))
        updated = np.sum(weights[:, None] * points, axis=0) / np.sum(weights)
        if np.linalg.norm(updated - center) <= tol * max(1.0, np.linalg.norm(center)):
            center = updated
            converged = True
            break
        center = updated

    delta = points - center
    theta = center + _row_shrink(delta, lam)
    residual = center - points
    radii = np.linalg.norm(residual, axis=1)
    weights = np.minimum(1.0, lam / np.maximum(radii, 1e-300))
    gradient = np.sum(weights[:, None] * residual, axis=0)
    objective = 0.5 * np.sum((theta - points) ** 2) + lam * np.sum(
        np.linalg.norm(theta - center, axis=1)
    )
    return SharedGeometryResult(
        theta_z=theta,
        beta_z=center,
        objective=float(objective),
        iterations=iteration,
        gradient_norm=float(np.linalg.norm(gradient)),
        converged=converged,
    )


def exact_balancedness(variances: np.ndarray, inliers: Iterable[int]) -> float:
    """Smallest B for diagonal Sigma_j <= B Sigma_S, including infinity."""
    variances = np.asarray(variances, dtype=float)
    inliers = np.asarray(list(inliers), dtype=int)
    sigma_s = np.mean(variances[inliers], axis=0)
    if np.any((variances > 1e-14) & (sigma_s[None, :] <= 1e-14)):
        return float("inf")
    ratios = np.divide(
        variances,
        sigma_s,
        out=np.zeros_like(variances),
        where=sigma_s[None, :] > 1e-14,
    )
    return float(np.max(ratios))


def make_shared_linear_sequence(
    *,
    seed: int,
    m: int,
    n: int,
    d: int,
    rank: int,
    delta: float,
    epsilon: float,
    sigma: float = 1.0,
    decay: float = 0.0,
    outlier_radius: float = 4.0,
) -> dict[str, np.ndarray | float | int]:
    """Generate the exact Gaussian-sequence form of an orthogonal fixed design.

    This is not a proxy: for X^T X/n=Sigma and Gaussian observation noise,
    Sigma^(1/2) theta_OLS = Sigma^(1/2) theta* + N(0,I_rank/n), exactly.
    """
    if not (0 < rank <= d <= n):
        raise ValueError("require 0 < rank <= d <= n")
    rng = np.random.default_rng(seed)
    eigenvalues = np.zeros(d)
    if decay == 0:
        eigenvalues[:rank] = 1.0
    else:
        eigenvalues[:rank] = np.arange(1, rank + 1, dtype=float) ** (-decay)
    sqrt_eigs = np.sqrt(eigenvalues[:rank])
    centroid = rng.normal(size=rank)
    centroid /= max(np.linalg.norm(centroid), 1e-300)
    centroid *= 0.8
    n_out = int(round(m * epsilon))
    n_in = m - n_out
    theta_obs = np.zeros((m, rank))
    for j in range(n_in):
        direction = rng.normal(size=rank)
        direction /= max(np.linalg.norm(direction), 1e-300)
        radius = delta * rng.uniform(0.0, 1.0)
        theta_obs[j] = centroid + radius * direction
    for j in range(n_in, m):
        direction = rng.normal(size=rank)
        direction /= max(np.linalg.norm(direction), 1e-300)
        theta_obs[j] = outlier_radius * direction
    truth_z = theta_obs * sqrt_eigs
    sufficient_z = truth_z + sigma / math.sqrt(n) * rng.normal(size=(m, rank))
    return {
        "truth_z": truth_z,
        "sufficient_z": sufficient_z,
        "eigenvalues": eigenvalues,
        "n_inliers": n_in,
        "rank": rank,
        "d": d,
        "n": n,
        "m": m,
    }


def hadamard_design(n: int, d: int, *, seed: int) -> np.ndarray:
    """Bounded design with every row norm one and X^T X/n = I/d exactly."""
    if d < 1 or d & (d - 1):
        raise ValueError("d must be a power of two")
    if n % d:
        raise ValueError("n must be a multiple of d")
    base = hadamard(d, dtype=float) / math.sqrt(d)
    design = np.tile(base, (n // d, 1))
    rng = np.random.default_rng(seed)
    return design[rng.permutation(n)]


def logistic_objective(
    Xs: list[np.ndarray],
    ys: list[np.ndarray],
    theta: np.ndarray,
    beta: np.ndarray,
    lam: float,
) -> float:
    m, d = theta.shape
    loss = 0.0
    for j in range(m):
        logits = Xs[j] @ theta[j]
        loss += float(np.mean(np.logaddexp(0.0, logits) - ys[j] * logits))
    sigma_scale = 1.0 / math.sqrt(d)
    return loss + lam * sigma_scale * float(
        np.sum(np.linalg.norm(theta - beta, axis=1))
    )


@dataclass
class LogisticResult:
    theta: np.ndarray
    beta: np.ndarray
    objective: float
    iterations: int
    prox_gradient_norm: float
    converged: bool


def solve_logistic_shared(
    Xs: list[np.ndarray],
    ys: list[np.ndarray],
    lam: float,
    *,
    max_iter: int = 12_000,
    tol: float = 3e-7,
) -> LogisticResult:
    """Proximal-gradient solve of Algorithm 1 for Sigma_j=I/d.

    The caller verifies that the unconstrained solution lies strictly inside
    the paper's Euclidean ball C=B(0,xi), making it also the bounded-domain
    solution required by Theorem 4.
    """
    if len(Xs) != len(ys) or not Xs:
        raise ValueError("Xs and ys must be nonempty task lists")
    m = len(Xs)
    d = Xs[0].shape[1]
    if any(X.shape[1] != d for X in Xs):
        raise ValueError("all designs must share d")
    beta = np.zeros(d)
    deviations = np.zeros((m, d))
    # Exact conservative smoothness bound for the joint (beta,v) parameter.
    step = 0.9 / ((m + 1.0) / (4.0 * d))
    threshold = step * lam / math.sqrt(d)
    prox_norm = math.inf
    converged = False

    for iteration in range(1, max_iter + 1):
        theta = beta + deviations
        gradients = np.empty_like(theta)
        for j in range(m):
            probabilities = expit(Xs[j] @ theta[j])
            gradients[j] = Xs[j].T @ (probabilities - ys[j]) / len(ys[j])
        beta_next = beta - step * np.sum(gradients, axis=0)
        deviations_next = _row_shrink(deviations - step * gradients, threshold)
        prox_norm = float(
            math.sqrt(
                np.sum((beta_next - beta) ** 2)
                + np.sum((deviations_next - deviations) ** 2)
            )
            / step
        )
        beta, deviations = beta_next, deviations_next
        if prox_norm <= tol:
            converged = True
            break

    theta = beta + deviations
    return LogisticResult(
        theta=theta,
        beta=beta,
        objective=logistic_objective(Xs, ys, theta, beta, lam),
        iterations=iteration,
        prox_gradient_norm=prox_norm,
        converged=converged,
    )


def logistic_itl(
    Xs: list[np.ndarray],
    ys: list[np.ndarray],
    *,
    max_iter: int = 8_000,
    tol: float = 2e-8,
) -> np.ndarray:
    """Independent-task logistic gradient descent for the exact Hadamard design."""
    m = len(Xs)
    d = Xs[0].shape[1]
    theta = np.zeros((m, d))
    # Logistic Hessian <= Sigma/4 = I/(4d), so step <= 4d.
    step = 3.6 * d
    for _ in range(max_iter):
        gradients = np.empty_like(theta)
        for j in range(m):
            gradients[j] = (
                Xs[j].T @ (expit(Xs[j] @ theta[j]) - ys[j]) / len(ys[j])
            )
        theta_next = theta - step * gradients
        if np.linalg.norm(theta_next - theta) <= tol * max(1.0, np.linalg.norm(theta)):
            theta = theta_next
            break
        theta = theta_next
    return theta


def prediction_mse_diagonal(
    theta: np.ndarray, truth: np.ndarray, variances: np.ndarray
) -> np.ndarray:
    return np.sum(variances * (theta - truth) ** 2, axis=1)
```
