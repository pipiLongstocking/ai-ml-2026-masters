"""Reference solutions for UDL U1 lab."""
import math
from collections import Counter


def histogram_fit(samples, k):
    """Maximum-likelihood histogram over {0, ..., k-1}."""
    c = Counter(samples)
    n = len(samples)
    return [c[i] / n for i in range(k)]


def total_variation(p, q):
    """TV distance = half the L1 distance."""
    return 0.5 * sum(abs(a - b) for a, b in zip(p, q))


def log_likelihood(model, samples):
    """Sum of log p(x) over the samples. -inf if any has probability 0."""
    total = 0.0
    for x in samples:
        px = model[x]
        if px <= 0.0:
            return float("-inf")
        total += math.log(px)
    return total


def cells(d):
    """Number of distinct values of a d-pixel binary image."""
    return 2 ** d


def samples_for_coverage(d, per_cell):
    """Samples needed to see each cell `per_cell` times on average."""
    return per_cell * cells(d)


def bits_per_dim(log_lik, n, d):
    """Average negative log-likelihood in bits per dimension."""
    return -log_lik / (n * d * math.log(2))


def can_score(family):
    """Can this family evaluate p(x)? Returns 'exact', 'approx' or 'no'."""
    table = {
        "autoregressive": "exact",
        "flow": "exact",
        "vae": "approx",
        "diffusion": "approx",
        "energy": "approx",
        "gan": "no",
    }
    return table[family]


def sample_cost(family, d):
    """Network evaluations needed to draw one sample of dimension d."""
    return d if family == "autoregressive" else 1
