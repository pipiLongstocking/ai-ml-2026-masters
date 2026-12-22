"""
ML M4 --- SOLUTION. Try lab.py first.

ML M4 --- lab: fit a line three ways and watch them agree.

  1  the least-squares cost J, and the bowl it traces
  2  the two scalar formulas
  3  the normal equation, with the 2x2 inverse written out by hand
  4  what happens when a feature is redundant

No numpy. Every number is one you could check on paper.

Fill in each TODO, then run:    python3 lab.py
"""

# the deck's car data (mileage, price in cr)
CARS_X = [9.80, 9.12, 9.50, 10.00]
CARS_Y = [10.48, 1.75, 6.95, 2.51]

# the deck's house data (size in ft^2, price in $1000s)
HOUSE_X = [2104.0, 1416.0, 1534.0, 852.0]
HOUSE_Y = [460.0, 232.0, 315.0, 178.0]


# ------------------------------------------------------------------ step 1
def cost(t0, t1, X, Y):
    """The least-squares cost

        J = (1 / 2n) * sum_i ( (t0 + t1*x_i) - y_i )^2

    The 1/2 is convenience -- it cancels when you differentiate -- and it
    moves the VALUE of J but never the LOCATION of its minimum."""
    n = len(X)
    return sum(((t0 + t1 * x) - y) ** 2 for x, y in zip(X, Y)) / (2 * n)


# ------------------------------------------------------------------ step 2
def fit_simple(X, Y):
    """Closed form, the two scalar formulas:

        t1 = sum((x - xbar)(y - ybar)) / sum((x - xbar)^2)
        t0 = ybar - t1 * xbar

    Returns (t0, t1)."""
    n = len(X)
    xbar = sum(X) / n
    ybar = sum(Y) / n
    num = sum((x - xbar) * (y - ybar) for x, y in zip(X, Y))
    den = sum((x - xbar) ** 2 for x in X)
    t1 = num / den
    t0 = ybar - t1 * xbar
    return t0, t1


# ------------------------------------------------------------------ step 3
def fit_normal(X, Y):
    """theta = (X'X)^-1 X'y, with the 2x2 inverse written out.

    With one feature plus the intercept column,

        X'X = [[ n      , sum x   ],
               [ sum x  , sum x^2 ]]
        X'y = [  sum y  , sum x*y ]

    and for a 2x2 matrix [[a, b], [c, d]] with determinant D = ad - bc,

        inverse = (1/D) * [[ d, -b], [-c,  a]]

    Returns (t0, t1, determinant)."""
    n = len(X)
    sx = sum(X)
    sxx = sum(x * x for x in X)
    sy = sum(Y)
    sxy = sum(x * y for x, y in zip(X, Y))
    a, b, c, d = float(n), sx, sx, sxx
    det = a * d - b * c
    # inverse = (1/det) * [[d, -b], [-c, a]]
    t0 = (d * sy - b * sxy) / det
    t1 = (-c * sy + a * sxy) / det
    return t0, t1, det


# --------------------------------------------------------------- the checks
def close(a, b, tol=1e-4):
    return a is not None and abs(a - b) < tol


def main():
    if cost(1.0, 0.25, CARS_X, CARS_Y) is None:
        print("TODO 1 not done yet --- cost() returns None.")
        return

    # ---------------------------------------------------------- step 1
    print("step 1  the deck's three car lines, scored\n")
    print("   slope      sum of ABS errors      least-squares J")
    for w in (0.05, 0.25, 0.75):
        sae = sum(abs((1 + w * x) - y) for x, y in zip(CARS_X, CARS_Y))
        print(f"   {w:<10.2f} {sae:<22.3f} {cost(1.0, w, CARS_X, CARS_Y):.3f}")
    print("\n   The deck reports 15.3, 12.4 and 15.7 for the absolute errors.")
    print("   Two of those match what you just computed; the middle one is")
    print("   about 0.7 off. Recompute it yourself -- four subtractions --")
    print("   and note that the SHAPE is identical either way.\n")

    print("   the bowl, 21 slopes across:\n")
    best, bw = None, None
    for i in range(21):
        w = i * 0.06
        j = cost(1.0, w, CARS_X, CARS_Y)
        if best is None or j < best:
            best, bw = j, w
        bar = "#" * max(1, int(j * 0.9))
        print(f"   t1={w:4.2f}  J={j:7.3f}  {bar}")
    print(f"\n   lowest on this grid: t1 = {bw:.2f}")
    print("   Down, then up. ONE bottom. That shape is the entire reason an")
    print("   algorithm can FIND the answer instead of guessing at it.\n")

    # ---------------------------------------------------------- step 2
    got = fit_simple(HOUSE_X, HOUSE_Y)
    if got is None:
        print("TODO 2 not done yet --- fit_simple() returns None.")
        return
    t0, t1 = got
    print("step 2  the house data, by the two scalar formulas\n")
    print(f"   {'ok ' if close(t1, 0.229620) else 'NO '} theta1 = {t1:.6f}   (worked: 0.229620)")
    print(f"   {'ok ' if close(t0, -42.78334, 1e-3) else 'NO '} theta0 = {t0:.5f}   (worked: -42.78334)")
    print(f"\n   h(x) = {t0:.2f} + {t1:.4f} x\n")
    print("   residuals:")
    sse = 0.0
    for x, y in zip(HOUSE_X, HOUSE_Y):
        p = t0 + t1 * x
        sse += (y - p) ** 2
        print(f"     x={x:7.0f}  y={y:6.1f}  h(x)={p:8.2f}  resid={y-p:+8.2f}")
    print(f"\n   SSE = {sse:.1f}   MSE = {sse/4:.1f}   RMSE = {(sse/4)**0.5:.1f}")
    print("   So the model is typically off by about $30,000.\n")
    xbar = sum(HOUSE_X) / 4
    ybar = sum(HOUSE_Y) / 4
    print(f"   check the line passes through (xbar, ybar) = ({xbar}, {ybar}):")
    print(f"     h({xbar}) = {t0 + t1*xbar:.2f}   -- it does, and it always will.\n")
    print(f"   And the intercept: h(0) = {t0:.2f}, i.e. a zero-square-foot house")
    print("   is worth MINUS $42,780. That is not a bug. x = 0 is far outside")
    print("   the data, which runs 852 to 2104. A fitted model means nothing")
    print("   outside the range it was fitted on.\n")

    # ---------------------------------------------------------- step 3
    got = fit_normal(HOUSE_X, HOUSE_Y)
    if got is None:
        print("TODO 3 not done yet --- fit_normal() returns None.")
        return
    n0, n1, det = got
    print("step 3  the same fit, by the normal equation\n")
    print(f"   sum x   = {sum(HOUSE_X):.0f}")
    print(f"   sum x^2 = {sum(x*x for x in HOUSE_X):.0f}")
    print(f"   sum y   = {sum(HOUSE_Y):.0f}")
    print(f"   sum xy  = {sum(x*y for x,y in zip(HOUSE_X,HOUSE_Y)):.0f}")
    print(f"   det     = {det:.0f}")
    sxx_c = sum((x - xbar) ** 2 for x in HOUSE_X)
    print(f"   and 4 * sum (x-xbar)^2 = {4*sxx_c:.0f}   -- the same number, as it must be.\n")
    print(f"   {'ok ' if close(n1, t1, 1e-6) else 'NO '} theta1 = {n1:.6f}   (step 2 gave {t1:.6f})")
    print(f"   {'ok ' if close(n0, t0, 1e-4) else 'NO '} theta0 = {n0:.5f}   (step 2 gave {t0:.5f})")
    print("\n   The matrix form is not a different method. It is the same")
    print("   method written so it works for ANY number of features without")
    print("   new algebra.\n")

    # ---------------------------------------------------------- step 4
    print("step 4  what a redundant feature does\n")
    FT2_PER_M2 = 10.7639
    X2 = [x / FT2_PER_M2 for x in HOUSE_X]       # the SAME size, in square metres
    print("   add a second feature: the same size, in square metres.")
    print("   it carries no new information whatsoever.\n")
    # 3x3 X'X for columns [1, x_ft2, x_m2]
    cols = [[1.0] * 4, HOUSE_X, X2]
    M = [[sum(a[k] * b[k] for k in range(4)) for b in cols] for a in cols]
    d3 = (M[0][0] * (M[1][1] * M[2][2] - M[1][2] * M[2][1])
          - M[0][1] * (M[1][0] * M[2][2] - M[1][2] * M[2][0])
          + M[0][2] * (M[1][0] * M[2][1] - M[1][1] * M[2][0]))
    scale = M[1][1] * M[2][2] * M[0][0]
    print(f"   determinant of the 3x3 X'X = {d3:.6g}")
    print(f"   for scale, a typical product of its diagonal = {scale:.6g}")
    print(f"   ratio = {abs(d3)/scale:.3e}   -- zero, to floating-point noise.\n")
    print("   So (X'X)^-1 DOES NOT EXIST. And here is what that means in")
    print("   practice -- two completely different parameter vectors:\n")
    for (a, b) in ((t1, 0.0), (0.0, t1 * FT2_PER_M2)):
        preds = [t0 + a * x + b * m for x, m in zip(HOUSE_X, X2)]
        print(f"     theta = ({t0:8.3f}, {a:8.5f}, {b:9.5f})  ->  "
              + "  ".join(f"{p:.2f}" for p in preds))
    print("\n   IDENTICAL predictions. Identical cost. Infinitely many answers,")
    print("   and no principled way to choose between them -- the two columns")
    print("   simply trade off against each other.\n")
    print("   The same failure appears when you have more features than")
    print("   examples: X'X is then singular by rank alone.")
    print()
    print("   Both are cured by the same thing, and it is M7's subject:")
    print("   REGULARIZATION.")


if __name__ == "__main__":
    main()
