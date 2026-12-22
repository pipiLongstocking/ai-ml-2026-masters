"""Reference solutions for UDL U2 lab. Pure Python + numpy."""
import numpy as np


def centre(X):
    """Subtract the column means. Returns (Xc, mean)."""
    mu = X.mean(axis=0)
    return X - mu, mu


def covariance(Xc, ddof=1):
    """Covariance of already-centred data."""
    n = Xc.shape[0]
    return Xc.T @ Xc / (n - ddof)


def eig_sorted(S):
    """Eigenvalues and eigenvectors of a symmetric matrix, largest first,
    with each eigenvector's largest-magnitude entry made positive."""
    w, V = np.linalg.eigh(S)
    idx = np.argsort(w)[::-1]
    w, V = w[idx], V[:, idx]
    for i in range(V.shape[1]):
        if V[np.argmax(np.abs(V[:, i])), i] < 0:
            V[:, i] = -V[:, i]
    return w, V


def explained_ratio(w):
    """Fraction of total variance each eigenvalue accounts for."""
    return w / w.sum()


def n_components_for(w, threshold):
    """Smallest k whose cumulative explained variance reaches threshold."""
    c = np.cumsum(explained_ratio(w))
    return int(np.searchsorted(c, threshold - 1e-12) + 1)


def project(Xc, V, k):
    """Scores: the first k coordinates in the component basis."""
    return Xc @ V[:, :k]


def reconstruct(Z, V, k, mu):
    """Map scores back to the original space."""
    return Z[:, :k] @ V[:, :k].T + mu


def recon_error(X, Xhat):
    """Mean squared reconstruction error per point."""
    return float(((X - Xhat) ** 2).sum(axis=1).mean())


def pca_via_svd(Xc):
    """Components and eigenvalues from the SVD. Returns (w, V)."""
    n = Xc.shape[0]
    U, sv, Vt = np.linalg.svd(Xc, full_matrices=False)
    V = Vt.T
    for i in range(V.shape[1]):
        if V[np.argmax(np.abs(V[:, i])), i] < 0:
            V[:, i] = -V[:, i]
    return sv ** 2 / (n - 1), V


def randomized_eigs(Xc, k, p=5, q=0, seed=0):
    """Top-k eigenvalues by randomized SVD."""
    r = np.random.default_rng(seed)
    n, d = Xc.shape
    Om = r.standard_normal((d, k + p))
    Y = Xc @ Om
    for _ in range(q):
        Y = Xc @ (Xc.T @ Y)
    Q, _ = np.linalg.qr(Y)
    B = Q.T @ Xc
    sv = np.linalg.svd(B, compute_uv=False)[:k]
    return sv ** 2 / (n - 1)


def merge_scatter(TA, muA, nA, TB, muB, nB):
    """Chan's formula: combine two groups' scatter matrices exactly."""
    d = muB - muA
    T = TA + TB + np.outer(d, d) * nA * nB / (nA + nB)
    mu = (muA * nA + muB * nB) / (nA + nB)
    return T, mu, nA + nB
