"""
ML M5 LAB -- SOLUTION. Gradient descent, from scratch.

Today you write the algorithm itself. It is about fifteen lines of real code.
By the end you will have:

  * reproduced every number in the lecture's worked example, exactly;
  * watched your own loop arrive at the answer M4's closed form gives;
  * found, by measurement, the learning rate at which the run falls apart;
  * seen feature scaling turn a hopeless run into a fast one.

This is the worked version. Try lab.py first.

    python3 solution.py
"""

# ----------------------------------------------------------------------
# the deck's data: predict relative CHD risk from BMI and diastolic pressure
# ----------------------------------------------------------------------
PATIENTS = [
    # BMI,  DP,   actual risk
    (35.0,  80.0, 1.81),
    (25.0,  80.0, 1.22),
    (30.0, 100.0, 1.71),
]

W_START = [5.0, -0.03, -0.03]   # the deck's starting weights: w0, w1, w2
ALPHA   = 0.02                  # the deck's learning rate


def rows(data):
    """Turn the patient tuples into (x, y) with a leading 1.0 for the intercept."""
    return [([1.0, a, b], y) for a, b, y in data]


# ======================================================================
# TODO 1 -- predict
# ----------------------------------------------------------------------
# h(x) = w0*x0 + w1*x1 + w2*x2, where x0 is always 1.0.
# Return a single float.
# ======================================================================
def predict(w, x):
    return sum(wj * xj for wj, xj in zip(w, x))


# ======================================================================
# TODO 2 -- the gradient
# ----------------------------------------------------------------------
# For each weight j, the partial derivative of J is
#
#       dJ/dw_j  =  (1/n) * SUM over examples of  (predicted - actual) * x_j
#
# Build and return a list of length len(w).
#
# TWO THINGS THAT COST MARKS AND CORRECTNESS:
#   * the error is (predicted - actual), in that order;
#   * every partial derivative uses the SAME w -- do not update as you go.
# ======================================================================
def gradient(w, data):
    n = len(data)
    g = [0.0] * len(w)
    for x, y in data:
        e = predict(w, x) - y          # prediction minus actual, in that order
        for j in range(len(w)):
            g[j] += e * x[j]           # every term uses the SAME w
    return [gj / n for gj in g]


# ======================================================================
# TODO 3 -- one step of gradient descent
# ----------------------------------------------------------------------
# w_j := w_j - alpha * dJ/dw_j,  for every j, simultaneously.
# Return a NEW list; do not modify the one you were given.
# ======================================================================
def step(w, data, alpha):
    g = gradient(w, data)
    return [wj - alpha * gj for wj, gj in zip(w, g)]   # all at once


# ----------------------------------------------------------------------
# given: the cost, and a runner. nothing to do here.
# ----------------------------------------------------------------------
def cost(w, data):
    n = len(data)
    return sum((predict(w, x) - y) ** 2 for x, y in data) / (2 * n)


def run(w, data, alpha, iters):
    w = list(w)
    history = [cost(w, data)]
    for _ in range(iters):
        w = step(w, data, alpha)
        c = cost(w, data)
        if c != c or c > 1e12:          # NaN or exploded
            return w, history, False
        history.append(c)
    return w, history, True


def solve3(A, b):
    """Solve a 3x3 system by Gaussian elimination. Given -- not a TODO."""
    M = [row[:] + [bi] for row, bi in zip(A, b)]
    for c in range(3):
        p = max(range(c, 3), key=lambda r: abs(M[r][c]))
        M[c], M[p] = M[p], M[c]
        for r in range(3):
            if r != c and M[c][c] != 0:
                f = M[r][c] / M[c][c]
                M[r] = [u - f * v for u, v in zip(M[r], M[c])]
    return [M[i][3] / M[i][i] for i in range(3)]


def bar(v, lo, hi, width=34):
    if hi <= lo:
        return ""
    k = int(round((v - lo) / (hi - lo) * width))
    return "#" * max(0, min(width, k))


def main():
    data = rows(PATIENTS)
    ok = lambda c: "ok " if c else "NO "

    # ---------------- step 1: reproduce the deck's first iteration ----------
    print("=" * 66)
    print("STEP 1 -- the deck's worked first iteration")
    print("=" * 66)
    print(f"  starting weights  w = {W_START}")
    print(f"  learning rate     alpha = {ALPHA}")
    print()
    print("  patient   BMI     DP     predicted   actual    error")
    for i, (x, y) in enumerate(data, 1):
        p = predict(W_START, x)
        print(f"     {i}     {x[1]:5.0f}  {x[2]:5.0f}    {p:8.2f}  {y:7.2f}  {p-y:+7.2f}")

    g = gradient(W_START, data)
    n = len(data)
    sums = [gi * n for gi in g]            # undo the 1/n to get the deck's Sums
    print()
    print(f"  Sum A (for w0)  = {sums[0]:+8.2f}    deck: -0.24")
    print(f"  Sum B (for w1)  = {sums[1]:+8.2f}    deck: -11.65")
    print(f"  Sum C (for w2)  = {sums[2]:+8.2f}    deck: -31.40")
    print(f"  alpha / n       = {ALPHA/n:.6f}    deck: 0.006667")

    w1 = step(W_START, data, ALPHA)
    print()
    print(f"  {ok(abs(w1[0]-5.0016)<5e-4)}w0: {W_START[0]:+.4f} -> {w1[0]:+.4f}   deck: 5.0016")
    print(f"  {ok(abs(w1[1]-0.0477)<5e-4)}w1: {W_START[1]:+.4f} -> {w1[1]:+.4f}   deck: 0.0477")
    print(f"  {ok(abs(w1[2]-0.1793)<5e-4)}w2: {W_START[2]:+.4f} -> {w1[2]:+.4f}   deck: 0.1793")
    print()
    print("  Both feature weights FLIPPED SIGN in a single step. The starting")
    print("  model claimed that higher BMI and higher pressure LOWER the risk;")
    print("  one look at three patients was enough to overturn that.")

    # ---------------- step 2: let it run, honestly ------------------------
    print()
    print("=" * 66)
    print("STEP 2 -- now just let it run")
    print("=" * 66)
    print("  Three patients, three weights. The system is square, so a model")
    print("  that fits all three EXACTLY exists -- the cost can reach zero.")
    print("  Give the loop 400,000 iterations and see how close it gets.")
    print()
    w, hist, fine = run(W_START, data, 0.0002, 400000)
    for k in (0, 1, 10, 100, 1000, 10000, 100000, 399999):
        if k < len(hist):
            print(f"    iter {k:>6}   J = {hist[k]:12.8f}")
    print()
    print(f"  final weights:  w0={w[0]:+.4f}  w1={w[1]:+.4f}  w2={w[2]:+.4f}")
    for i, (x, y) in enumerate(data, 1):
        print(f"    patient {i}:  predicted {predict(w,x):6.3f}   actual {y:5.2f}")
    print()
    print(f"  After 400,000 iterations the cost is {hist[-1]:.4f}.")
    print(f"  It started at {hist[0]:.4f}. In four hundred thousand steps it has")
    print(f"  covered {100*(1-hist[-1]/hist[0]):.0f}% of the way to a minimum it could have")
    print("  reached exactly.")
    print()
    print("  THAT IS A FAILURE, and it is the one worth understanding. The")
    print("  algorithm is correct -- you checked it against the deck in step 1.")
    print("  Nothing is buggy. It is simply crawling, and the next two steps")
    print("  show you why, and how to fix it.")

    # ---------------- step 3: find where alpha breaks -----------------------
    print()
    print("=" * 66)
    print("STEP 3 -- find the learning rate at which the run falls apart")
    print("=" * 66)
    print("  Same data, same start, 300 iterations each. The only change is alpha.")
    print()
    print("   alpha        final J          verdict")
    last_good = None
    first_bad = None
    for a in (1e-6, 1e-5, 1e-4, 2e-4, 3e-4, 5e-4, 1e-3, 1e-2):
        _, h, fine = run(W_START, data, a, 300)
        if not fine or h[-1] > h[0]:
            verdict = "DIVERGED" if not fine else "cost went UP -- diverging"
            if first_bad is None:
                first_bad = a
        else:
            verdict = "converging"
            last_good = a
        end = "overflow" if not fine else f"{h[-1]:12.6f}"
        print(f"  {a:<10.0e} {end:>14}   {verdict}")
    print()
    print(f"  largest alpha that still worked: {last_good:.0e}")
    print(f"  smallest alpha that failed:      {first_bad:.0e}")
    print()
    print("  The boundary sits between those two values -- a 50% change in")
    print("  alpha is the difference between converging and overflowing.")
    print("  And look at where it is: the deck's own alpha of 0.02, which")
    print("  produced a perfectly sensible-looking FIRST step in step 1, is")
    print("  a hundred times past the edge. One good-looking iteration tells")
    print("  you nothing about the run.")

    # ---------------- step 4: scale the features ----------------------------
    print()
    print("=" * 66)
    print("STEP 4 -- why that window was so narrow: the features")
    print("=" * 66)
    cols = list(zip(*[x for x, _ in data]))
    print("  the raw feature columns:")
    for j, c in enumerate(cols):
        print(f"    x{j}:  min {min(c):7.2f}   max {max(c):7.2f}   mean {sum(c)/len(c):7.2f}")
    print()
    print("  x1 and x2 are in the tens and hundreds while x0 is 1. The partial")
    print("  derivative for each weight is weighted by its own column, so the")
    print("  three derivatives come out on three different scales -- and ONE")
    print("  alpha has to serve all three.")
    print()
    print(f"    the gradient at the start:  {[f'{v:+.3f}' for v in g]}")
    print(f"    largest / smallest in size: {max(abs(v) for v in g)/min(abs(v) for v in g):.1f} x")
    print()

    # z-score the two real features; leave the intercept column alone
    mus, sds = [0.0, 0.0, 0.0], [1.0, 1.0, 1.0]
    for j in (1, 2):
        c = cols[j]
        mus[j] = sum(c) / len(c)
        var = sum((v - mus[j]) ** 2 for v in c) / len(c)
        sds[j] = var ** 0.5
    sdata = [([x[0]] + [(x[j] - mus[j]) / sds[j] for j in (1, 2)], y) for x, y in data]

    print("  now z-score both features and run again, same starting cost:")
    print()
    ws = [1.0, 0.0, 0.0]
    for a in (0.0002, 0.01, 0.1, 0.3):
        _, h, fine = run(ws, sdata, a, 300)
        state = "DIVERGED" if not fine else f"J = {h[-1]:.3e}"
        print(f"    alpha {a:<7} after 300 iters   {state}")
    print()
    _, hraw, _ = run(W_START, data, 0.0002, 300)
    _, hsc, _ = run(ws, sdata, 0.3, 300)
    print(f"    unscaled, best workable alpha (2e-4):  J = {hraw[-1]:.3e} after 300")
    print(f"    scaled,   alpha 0.3:                   J = {hsc[-1]:.3e} after 300")
    print()
    print("  SAME ALGORITHM. SAME DATA. The only difference is the units the")
    print("  features were measured in -- and scaling let the run use an alpha")
    print(f"  {0.3/0.0002:.0f} times larger -- and get to machine zero in 300 steps")
    print("  instead of crawling 70% of the way in four hundred thousand.")
    print()
    print("  This is M3's scaling section cashing out. In M4 it would have")
    print("  changed nothing at all: the closed form never takes a step, so it")
    print("  never has to pick a step size.")
    print()
    print("  Run the scaled version properly and compare with the exact answer.")
    print()
    wsc, hsc2, _ = run(ws, sdata, 0.3, 20000)
    print(f"    scaled gradient descent, 20,000 iterations:  J = {hsc2[-1]:.3e}")
    back = [wsc[0] - sum(wsc[j] * mus[j] / sds[j] for j in (1, 2))] + \
           [wsc[j] / sds[j] for j in (1, 2)]
    exact = solve3([[x[0], x[1], x[2]] for x, _ in data], [y for _, y in data])
    print()
    print("                        w0          w1          w2")
    print(f"    gradient descent  {back[0]:+10.5f}  {back[1]:+10.5f}  {back[2]:+10.5f}")
    print(f"    exact solution    {exact[0]:+10.5f}  {exact[1]:+10.5f}  {exact[2]:+10.5f}")
    agree = max(abs(b - e) for b, e in zip(back, exact))
    print()
    print(f"  {ok(agree < 1e-3)}largest disagreement: {agree:.2e}")
    print()
    print("  Your loop found, by stepping downhill in the dark, the same answer")
    print("  the closed form writes down in one line. That is the point of")
    print("  learning it here: this is the last model in the course where you")
    print("  will be able to check it against a known answer.")

    # ---------------- step 5: the shape of the cost -------------------------
    print()
    print("=" * 66)
    print("STEP 5 -- look at the bowl you have been walking down")
    print("=" * 66)
    print("  Hold w0 and w2 at the exact solution and sweep w1 around it.")
    print()
    w = exact
    lo = w[1] - 0.05
    hi = w[1] + 0.05
    vals = []
    for i in range(21):
        t = lo + (hi - lo) * i / 20
        probe = [w[0], t, w[2]]
        vals.append((t, cost(probe, data)))
    cmin = min(v for _, v in vals)
    cmax = max(v for _, v in vals)
    for t, c in vals:
        print(f"    w1={t:+7.4f}  J={c:9.6f}  {bar(c, cmin, cmax)}")
    print()
    best = min(vals, key=lambda p: p[1])
    print(f"  {ok(abs(best[0]-w[1]) <= (hi-lo)/20 + 1e-9)}the lowest point of the sweep is at w1 = {best[0]:+.4f},")
    print(f"      and the exact solution is       w1 = {w[1]:+.4f}")
    print()
    print("  One bottom, no second dip, no flat shelf. That is convexity, and")
    print("  it is the reason the loop you wrote could be this simple: there")
    print("  was never any question of which minimum it would find.")
    print()
    print("  Every model from M8 onward gives up that guarantee. The algorithm")
    print("  stays the same; what changes is that you can no longer be sure")
    print("  where it lands.")


if __name__ == "__main__":
    main()
