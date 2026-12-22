"""N5 lab -- SOLUTIONS. Try lab.py first."""
import math, itertools

# ----------------------------------------------------------------- activations
def sigmoid(z):
    return 1.0 / (1.0 + math.exp(-z))

def tanh_(z):
    return math.tanh(z)

def relu(z):
    return z if z > 0 else 0.0

def d_sigmoid(z):
    s = sigmoid(z)
    return s * (1.0 - s)

# ------------------------------------------------------------------- the unit
def weighted_sum(w, x, b):
    """z = w . x + b"""
    return sum(wi * xi for wi, xi in zip(w, x)) + b

def unit(w, x, b, f=sigmoid):
    """y = f(w . x + b)"""
    return f(weighted_sum(w, x, b))

# ----------------------------------------------------------------- perceptron
def perceptron(w, x, b):
    """Binary output, no activation function -- just a threshold at 0."""
    return 1 if weighted_sum(w, x, b) > 0 else 0

def truth_table(fn):
    """Apply fn to all four binary inputs; return the 4 outputs in order."""
    return [fn([a, b]) for a, b in [(0, 0), (0, 1), (1, 0), (1, 1)]]

# ------------------------------------------------------------- the XOR network
def xor_network(x, W=((1, 1), (1, 1)), bh=(0, -1), U=(1, -2), g=relu):
    """Two-layer net. Returns (h, y) so the hidden layer can be inspected."""
    z = [sum(W[j][i] * x[i] for i in range(len(x))) + bh[j] for j in range(len(W))]
    h = [g(v) for v in z]
    y = sum(U[j] * h[j] for j in range(len(h)))
    return h, y

# --------------------------------------------------------------- training bits
def cross_entropy(yhat, y, eps=1e-12):
    yhat = min(max(yhat, eps), 1 - eps)
    return -(y * math.log(yhat) + (1 - y) * math.log(1 - yhat))

def gradient(w, x, b, y):
    """Returns (dL/dw, dL/db) for a sigmoid unit with cross-entropy loss.

    The chain rule collapses to (yhat - y) * x_i, and the bias behaves like a
    weight on an input fixed at 1, so its gradient is just (yhat - y).
    """
    yhat = unit(w, x, b)
    err = yhat - y
    return [err * xi for xi in x], err

def train(data, epochs=200, lr=0.5, seed=1):
    """data: list of (x, y). Returns (w, b, loss_history)."""
    n = len(data[0][0])
    w = [0.0] * n
    b = 0.0
    hist = []
    for _ in range(epochs):
        total = 0.0
        for x, y in data:
            gw, gb = gradient(w, x, b, y)
            for j in range(n):
                w[j] -= lr * gw[j]
            b -= lr * gb
            total += cross_entropy(unit(w, x, b), y)
        hist.append(total / len(data))
    return w, b, hist
