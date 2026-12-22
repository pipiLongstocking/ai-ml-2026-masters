"""N6 lab -- SOLUTIONS. Try lab.py first."""
import math, random

def one_hot(idx, V):
    v = [0.0] * V
    v[idx] = 1.0
    return v

def lookup(E, idx):
    """E is d x V (a list of d rows). Return column `idx` -- the word's vector."""
    return [row[idx] for row in E]

def matvec_onehot(E, oh):
    """The honest matrix multiply, to prove it equals lookup()."""
    return [sum(row[c] * oh[c] for c in range(len(oh))) for row in E]

def concat(vecs):
    out = []
    for v in vecs:
        out.extend(v)
    return out

def softmax(z):
    m = max(z)
    e = [math.exp(v - m) for v in z]          # shift for numerical stability
    s = sum(e)
    return [v / s for v in e]

def forward(E, W, b, U, ctx):
    """ctx: list of N word indices. Returns (e, h, z, yhat)."""
    e = concat([lookup(E, i) for i in ctx])
    h = [1.0 / (1.0 + math.exp(-(sum(W[j][k] * e[k] for k in range(len(e))) + b[j])))
         for j in range(len(W))]
    z = [sum(U[v][j] * h[j] for j in range(len(h))) for v in range(len(U))]
    return e, h, z, softmax(z)

def backward(E, W, b, U, ctx, target, lr, update_E=True):
    """One SGD step. Returns the loss."""
    e, h, z, yhat = forward(E, W, b, U, ctx)
    dh_n, V, d = len(h), len(U), len(E)
    # dL/dz = yhat - y  (one-hot y)
    dz = list(yhat)
    dz[target] -= 1.0
    # dL/dh = U^T dz
    dh = [sum(U[v][j] * dz[v] for v in range(V)) for j in range(dh_n)]
    # through the sigmoid
    dzh = [dh[j] * h[j] * (1 - h[j]) for j in range(dh_n)]
    # dL/de = W^T dzh   (needed only if E is being learned)
    de = [sum(W[j][k] * dzh[j] for j in range(dh_n)) for k in range(len(e))]
    # --- updates ---
    for v in range(V):
        if dz[v]:
            for j in range(dh_n):
                U[v][j] -= lr * dz[v] * h[j]
    for j in range(dh_n):
        for k in range(len(e)):
            W[j][k] -= lr * dzh[j] * e[k]
        b[j] -= lr * dzh[j]
    if update_E:
        for n, widx in enumerate(ctx):
            for r in range(d):
                E[r][widx] -= lr * de[n * d + r]
    return -math.log(max(yhat[target], 1e-12))

def perplexity(E, W, b, U, examples):
    tot = 0.0
    for ctx, tgt in examples:
        _, _, _, yhat = forward(E, W, b, U, ctx)
        tot += -math.log(max(yhat[tgt], 1e-12))
    return math.exp(tot / len(examples))
