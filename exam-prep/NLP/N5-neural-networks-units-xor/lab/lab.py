#!/usr/bin/env python3
"""
NLP Unit N5 -- Guided Lab
Neural Networks: Units, XOR and Feedforward Nets
================================================================

    python3 lab.py

No libraries. Pure Python. Should finish instantly.

Fill in the five TODO functions. The self-check reproduces the companion's
numbers exactly, so if a check fails, your function is wrong -- not the
expected value.

Experiment 2 is the one that teaches: you will search every weight and bias
on a grid for a perceptron that computes XOR, and the search will come back
empty. Being told XOR is impossible is forgettable. Watching 68,921 attempts
all fail is not.
"""
import math, itertools

LINE = "-" * 68

# =============================================================================
# PART 1 -- ACTIVATION FUNCTIONS
# =============================================================================

def sigmoid(z):
    """sigma(z) = 1 / (1 + e^-z).   Range (0, 1)."""
    # TODO
    raise NotImplementedError("implement sigmoid")

def tanh_(z):
    """tanh(z).  Range (-1, 1).  math.tanh is fine."""
    # TODO
    raise NotImplementedError("implement tanh_")

def relu(z):
    """ReLU(z) = max(0, z).  Range [0, inf)."""
    # TODO
    raise NotImplementedError("implement relu")

def d_sigmoid(z):
    """Derivative of the sigmoid.  Hint: it is sigma(z) * (1 - sigma(z))."""
    # TODO
    raise NotImplementedError("implement d_sigmoid")

# =============================================================================
# PART 2 -- THE UNIT
# =============================================================================

def weighted_sum(w, x, b):
    """z = w . x + b   -- the dot product of weights and inputs, plus the bias."""
    # TODO
    raise NotImplementedError("implement weighted_sum")

def unit(w, x, b, f=sigmoid):
    """y = f(z).  One line, using weighted_sum."""
    # TODO
    raise NotImplementedError("implement unit")

# =============================================================================
# PART 3 -- THE PERCEPTRON
# =============================================================================

def perceptron(w, x, b):
    """Binary output and NO activation function -- just a threshold.

    Return 1 if w.x + b > 0, else 0.
    """
    # TODO
    raise NotImplementedError("implement perceptron")

def truth_table(fn):
    """Apply fn to [0,0], [0,1], [1,0], [1,1] and return the four outputs."""
    return [fn([a, b]) for a, b in [(0, 0), (0, 1), (1, 0), (1, 1)]]

# =============================================================================
# PART 4 -- THE XOR NETWORK
# =============================================================================

def xor_network(x, W=((1, 1), (1, 1)), bh=(0, -1), U=(1, -2), g=relu):
    """Two-layer network.  Return (h, y).

    Steps:
      1. z[j] = sum over i of W[j][i] * x[i], plus bh[j]
      2. h[j] = g(z[j])
      3. y    = sum over j of U[j] * h[j]

    Return h as well as y so Experiment 3 can inspect the representation.
    """
    # TODO
    raise NotImplementedError("implement xor_network")

# =============================================================================
# PART 5 -- TRAINING
# =============================================================================

def cross_entropy(yhat, y, eps=1e-12):
    """L = -[ y log(yhat) + (1-y) log(1-yhat) ].  Clamp yhat to avoid log(0)."""
    yhat = min(max(yhat, eps), 1 - eps)
    return -(y * math.log(yhat) + (1 - y) * math.log(1 - yhat))

def gradient(w, x, b, y):
    """Return (dL/dw as a list, dL/db as a scalar) for a sigmoid unit.

    The chain rule collapses to a very clean result:

        dL/dw_i = (yhat - y) * x_i          "error times input"

    The bias acts like a weight on an input fixed at 1, so dL/db = (yhat - y).
    """
    # TODO
    raise NotImplementedError("implement gradient")

def train(data, epochs=200, lr=0.5, seed=1):
    """Plain gradient descent.  data is a list of (x, y).  Returns (w, b, hist)."""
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


# =============================================================================
#                              EXPERIMENTS
# =============================================================================

XOR_TT = [0, 1, 1, 0]
AND_TT = [0, 0, 0, 1]
OR_TT  = [0, 1, 1, 1]
INPUTS = [(0, 0), (0, 1), (1, 0), (1, 1)]


def experiment_1():
    print(LINE); print("EXPERIMENT 1  --  one unit, by hand"); print(LINE)
    w, b, x = [0.2, 0.3, 0.9], 0.5, [0.5, 0.6, 0.1]
    print(f"  w = {w}    b = {b}    x = {x}\n")
    for i in range(3):
        print(f"    w{i+1} * x{i+1} = {w[i]} * {x[i]} = {w[i]*x[i]:.2f}")
    z = weighted_sum(w, x, b)
    print(f"\n    z = 0.10 + 0.18 + 0.09 + {b} = {z:.2f}")
    print(f"    y = sigmoid({z:.2f}) = {unit(w, x, b):.4f}\n")

    print("  the same z through all three activations:")
    print(f"    sigmoid({z:.2f}) = {sigmoid(z):.4f}")
    print(f"    tanh({z:.2f})    = {tanh_(z):.4f}")
    print(f"    ReLU({z:.2f})    = {relu(z):.4f}")

    print("\n  and here is why ReLU replaced the sigmoid in hidden layers:\n")
    print(f"    {'z':>5}{'sigmoid(z)':>14}{'d sigmoid':>14}{'d ReLU':>10}")
    for zz in (0, 2, 4, 6, 10):
        print(f"    {zz:>5}{sigmoid(zz):>14.6f}{d_sigmoid(zz):>14.6f}{1:>10}")
    print("\n  By z = 10 the sigmoid's gradient is 0.000045. Multiply a learning")
    print("  signal by that a few times and it is gone -- the VANISHING GRADIENT")
    print("  problem. ReLU's derivative stays at exactly 1, so the signal survives.")


def experiment_2():
    print(); print(LINE)
    print("EXPERIMENT 2  --  AND, OR, and the wall")
    print(LINE)
    for name, w, b, want in [("AND", [1, 1], -1, AND_TT), ("OR", [1, 1], 0, OR_TT)]:
        got = truth_table(lambda x, w=w, b=b: perceptron(w, x, b))
        ok = "OK" if got == want else "WRONG"
        print(f"  {name}: w = {w}, b = {b:>2}  ->  {got}   {ok}")
    print("\n  Note what distinguishes them: the WEIGHTS ARE IDENTICAL. Only the")
    print("  bias moved, from -1 to 0, sliding the decision boundary across the")
    print("  square. The bias is not a detail.\n")

    print("  Now XOR. Rather than take anyone's word for it, search for a")
    print("  perceptron that computes it -- every weight and bias on a grid")
    print("  from -2 to +2 in steps of 0.1:\n")
    grid = [round(-2 + 0.1 * k, 1) for k in range(41)]
    tried = 0
    found = None
    for w1 in grid:
        for w2 in grid:
            for b in grid:
                tried += 1
                if truth_table(lambda x: perceptron([w1, w2], x, b)) == XOR_TT:
                    found = (w1, w2, b)
                    break
            if found: break
        if found: break
    print(f"    combinations tried : {tried:,}")
    print(f"    solutions found    : {'NONE' if found is None else found}")
    if found is None:
        print("\n  Empty. And it is not that the grid was too coarse -- no setting of")
        print("  any three real numbers can do it. A perceptron's decision boundary")
        print("  is the LINE  w1*x1 + w2*x2 + b = 0,  and XOR needs the two corners")
        print("  (0,1) and (1,0) separated from (0,0) and (1,1). Those pairs sit on")
        print("  opposite diagonals. No straight line can split them.")
        print("\n  XOR IS NOT LINEARLY SEPARABLE. This result stalled neural network")
        print("  research for the better part of two decades.")


def experiment_3():
    print(); print(LINE)
    print("EXPERIMENT 3  --  the layered network, and what the hidden layer did")
    print(LINE)
    print("  W = [[1,1],[1,1]]   b = [0,-1]   U = [1,-2]   activation = ReLU\n")
    print(f"  {'x':<10}{'z = Wx+b':<14}{'h = ReLU(z)':<14}{'y':<6}{'XOR':<6}")
    hs = {}
    allok = True
    for k, x in enumerate(INPUTS):
        h, y = xor_network(list(x))
        z = [sum(x) + bb for bb in (0, -1)]
        hs[x] = tuple(h)
        ok = (round(y) == XOR_TT[k])
        allok = allok and ok
        print(f"  {str(list(x)):<10}{str(z):<14}{str([int(v) for v in h]):<14}"
              f"{y:<6.0f}{XOR_TT[k]:<6}{'OK' if ok else 'MISMATCH'}")
    print(f"\n  all four correct: {allok}")

    print("\n  Now ignore the output and look only at h -- the representation the")
    print("  hidden layer built:\n")
    groups = {}
    for x, h in hs.items():
        groups.setdefault(h, []).append(x)
    for h, xs in sorted(groups.items()):
        names = " and ".join("x=" + str(list(x)) for x in xs)
        tag = "   <-- TWO INPUTS, ONE POINT" if len(xs) > 1 else ""
        print(f"    {names:<30} ->  h = {[int(v) for v in h]}{tag}")

    print("\n  [0,1] and [1,0] -- the two cases where XOR is 1 -- started on")
    print("  OPPOSITE CORNERS of the input square and have been MERGED onto the")
    print("  single point h = [1,0]. In that new space a single line separates")
    print("  the positives from the negatives, so the output unit's one line is")
    print("  now enough.")
    print("\n  That is REPRESENTATION LEARNING. Here the weights were stipulated;")
    print("  in a real network they are learned, which means the hidden layers")
    print("  discover representations like this one on their own.")

    print("\n  One more check -- is the non-linearity really doing the work?")
    print("  Run the SAME weights with g(z) = z, i.e. no activation at all:\n")
    ident = lambda z: z
    got = [round(xor_network(list(x), g=ident)[1], 3) for x in INPUTS]
    print(f"    outputs: {got}")
    print(f"    want   : {XOR_TT}")
    hits = sum(1 for g, t in zip(got, XOR_TT) if round(g) == t)
    print(f"    correct: {hits} of 4")
    print("\n  Careful here -- 3 of 4 is not evidence that it nearly works. Do")
    print("  the algebra. With g(z) = z the network computes")
    print("\n      y = 1*(x1+x2) - 2*(x1+x2-1) = 2 - (x1+x2)")
    print("\n  which is a plain linear function of x1+x2 alone, giving 2, 1, 1, 0.")
    print("  Two of its hits are luck: the middle two inputs must both map to 1")
    print("  and they do, because they have the same sum.")
    print("\n  But that is exactly what dooms it. Any function of (x1+x2) sees")
    print("  [0,0], [0,1], [1,0], [1,1] as the sums 0, 1, 1, 2 -- and XOR needs")
    print("  0, 1, 1, 0. The answer has to go UP and then back DOWN, and no")
    print("  linear function does that. Stack a hundred linear layers and they")
    print("  still multiply out to one linear function. The DEPTH is worthless")
    print("  without the NON-LINEARITY between the layers.")


def experiment_4():
    print(); print(LINE)
    print("EXPERIMENT 4  --  gradient descent, one step at a time")
    print(LINE)
    w, b, x, y = [0.2, 0.3, 0.9], 0.5, [0.5, 0.6, 0.1], 0
    yhat = unit(w, x, b)
    print(f"  unit from Experiment 1:  yhat = {yhat:.4f}, but the true label is y = {y}\n")
    print(f"    loss    L = {cross_entropy(yhat, y):.4f}")
    gw, gb = gradient(w, x, b, y)
    print(f"    error   (yhat - y) = {yhat - y:.4f}")
    print(f"    dL/dw   = error * x = {[round(v, 4) for v in gw]}")
    neww = [w[j] - 0.1 * gw[j] for j in range(3)]
    print(f"    w  <-  w - 0.1 * dL/dw = {[round(v, 4) for v in neww]}\n")
    print("  Every weight fell, because the unit said yes when the answer was no.")
    print(f"  But not equally: w2 fell {0.1*gw[1]:.4f} because x2 = 0.6 was the")
    print(f"  largest input, while w3 fell only {0.1*gw[2]:.4f} because x3 = 0.1")
    print("  barely contributed to the mistake. BLAME IN PROPORTION TO CONTRIBUTION.")

    print("\n  Now train from scratch on a problem a single unit CAN learn (OR):\n")
    data_or = [([float(a), float(bb)], float(v)) for (a, bb), v in zip(INPUTS, OR_TT)]
    w2, b2, hist = train(data_or, epochs=600, lr=0.5)
    for e in (0, 50, 150, 300, 599):
        print(f"    epoch {e:>3}   mean loss {hist[e]:.4f}")
    preds = [round(unit(w2, list(x), b2)) for x in [list(map(float, p)) for p in INPUTS]]
    print(f"\n    learned w = {[round(v,2) for v in w2]}, b = {b2:.2f}")
    print(f"    predictions {preds}   want {OR_TT}   "
          f"{'LEARNED IT' if preds == OR_TT else 'failed'}")

    print("\n  And the same code on XOR:\n")
    data_xor = [([float(a), float(bb)], float(v)) for (a, bb), v in zip(INPUTS, XOR_TT)]
    w3, b3, hist3 = train(data_xor, epochs=600, lr=0.5)
    for e in (0, 50, 150, 300, 599):
        print(f"    epoch {e:>3}   mean loss {hist3[e]:.4f}")
    preds3 = [round(unit(w3, list(x), b3)) for x in [list(map(float, p)) for p in INPUTS]]
    outs = [round(unit(w3, list(map(float, x)), b3), 3) for x in INPUTS]
    print(f"\n    learned w = {[round(v,2) for v in w3]}, b = {b3:.2f}")
    print(f"    raw outputs {outs}")
    acc3 = sum(1 for p, t in zip(preds3, XOR_TT) if p == t)
    print(f"    predictions {preds3}   want {XOR_TT}   "
          f"{'learned it' if preds3 == XOR_TT else 'FAILED'}  ({acc3} of 4)")
    print(f"\n  Compare the two loss curves. On OR it fell from {hist[0]:.3f} to "
          f"{hist[-1]:.3f}")
    print(f"  and kept going. On XOR it moved from {hist3[0]:.3f} to "
          f"{hist3[50]:.3f} in fifty epochs")
    print(f"  and then STOPPED: epoch 150, 300 and 599 all read {hist3[-1]:.4f}.")
    print("  Six hundred more epochs would change nothing.")
    print("\n  Look at the raw outputs. They are all hugging 0.5 -- the unit's")
    print("  way of saying it has no idea. It is not even guessing well: it gets")
    print(f"  {acc3} of 4, where answering 0 to everything would get 2.")
    print("\n  Training is NOT broken. Gradient descent did its job perfectly and")
    print("  found the best single line available. The best single line for XOR")
    print("  is worthless, so a perfect search returns a worthless answer.")
    print("\n  NO AMOUNT OF TRAINING FIXES A MODEL THAT CANNOT REPRESENT THE")
    print("  ANSWER. The fix is not a better optimiser or a lower learning rate.")
    print("  The fix is the hidden layer from Experiment 3.")


def self_check():
    print(); print(LINE); print("SELF-CHECK  --  against the companion's numbers"); print(LINE)
    checks = []
    def chk(name, got, want, tol=5e-4):
        ok = abs(got - want) < tol if isinstance(want, float) else got == want
        checks.append(ok)
        gs = f"{got:.4f}" if isinstance(got, float) else str(got)
        ws = f"{want:.4f}" if isinstance(want, float) else str(want)
        print(f"  [{'PASS' if ok else 'FAIL'}]  {name:<44} {gs:>12}  want {ws}")

    chk("z = w.x + b", weighted_sum([0.2,0.3,0.9], [0.5,0.6,0.1], 0.5), 0.87)
    chk("y = sigmoid(0.87)", unit([0.2,0.3,0.9], [0.5,0.6,0.1], 0.5), 0.7047)
    chk("sigmoid(0)", sigmoid(0.0), 0.5)
    chk("tanh(0.87)", tanh_(0.87), 0.7014)
    chk("ReLU(-3) clips to 0", relu(-3.0), 0.0)
    chk("ReLU(0.87) passes through", relu(0.87), 0.87)
    chk("d_sigmoid(0) is maximal", d_sigmoid(0.0), 0.25)
    chk("d_sigmoid(10) has vanished", d_sigmoid(10.0), 0.0000454, tol=1e-6)
    chk("AND truth table", truth_table(lambda x: perceptron([1,1], x, -1)), AND_TT)
    chk("OR truth table", truth_table(lambda x: perceptron([1,1], x, 0)), OR_TT)
    for k, x in enumerate(INPUTS):
        h, y = xor_network(list(x))
        chk(f"XOR net {list(x)} -> y", round(y), XOR_TT[k])
    chk("hidden rep of [0,1]", [int(v) for v in xor_network([0,1])[0]], [1,0])
    chk("hidden rep of [1,0] (merged)", [int(v) for v in xor_network([1,0])[0]], [1,0])
    chk("hidden rep of [1,1]", [int(v) for v in xor_network([1,1])[0]], [2,1])
    chk("cross-entropy(0.7047, 0)", cross_entropy(0.7047, 0), 1.2199)
    gw, gb = gradient([0.2,0.3,0.9], [0.5,0.6,0.1], 0.5, 0)
    chk("dL/dw1 = error * x1", gw[0], 0.3524)
    chk("dL/db  = error", gb, 0.7047)

    n_ok = sum(checks)
    print(f"\n  {n_ok} / {len(checks)} passed.")
    if n_ok == len(checks):
        print("  Everything matches the companion. Section 3's XOR table is yours now.")
    return n_ok == len(checks)


if __name__ == "__main__":
    print("=" * 68)
    print("  NLP N5 -- Neural Networks: Units, XOR and Feedforward Nets")
    print("=" * 68)
    experiment_1(); experiment_2(); experiment_3(); experiment_4()
    print()
    self_check()
