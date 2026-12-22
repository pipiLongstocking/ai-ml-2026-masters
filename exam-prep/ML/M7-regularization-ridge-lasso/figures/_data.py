import numpy as np
def make():
    rng = np.random.default_rng(5)
    n, d = 60, 8
    X = rng.normal(0, 1, (n, d))
    X[:, 3] = X[:, 0]*0.93 + rng.normal(0, 0.18, n)   # near-duplicate of feature 0
    true = np.array([2.6, -1.9, 1.3, 0, 0, 0, 0, 0])
    y = X @ true + rng.normal(0, 0.55, n)
    return X - X.mean(0), y - y.mean(), true
# Same convention as the lab and the deck:
#   J = (1/2n) sum (Xw - y)^2  +  (lam/2) ||w||^2        (ridge)
#   J = (1/2n) sum (Xw - y)^2  +  lam ||w||_1            (lasso)
def ridge(Xc, yc, lam):
    n, d = Xc.shape
    return np.linalg.solve(Xc.T@Xc + n*lam*np.eye(d), Xc.T@yc)
def lasso(Xc, yc, lam, iters=9000, lr=0.02):
    n, d = Xc.shape; w = np.zeros(d)
    for _ in range(iters):
        w = w - lr*(Xc.T@(Xc@w - yc))/n
        w = np.sign(w)*np.maximum(np.abs(w) - lr*lam, 0)
    return w
