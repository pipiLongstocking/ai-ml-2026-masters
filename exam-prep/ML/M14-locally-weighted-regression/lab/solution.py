"""
M14 lab -- Locally Weighted Regression.  SOLUTION.

The three TODOs filled in. Run it and read what it prints.

    python3 lab.py

You will reproduce the deck's worked example exactly, then find the two
places where the deck's own slide contradicts itself.
"""
import math

# The deck's training set (slide 40): (size, scaled-down price)
DATA = [(10,5),(5,5),(2,2),(3,3),(5,5),(15,5),(30,9),(20,8),
        (6,9),(2,3),(10,9),(13,8)]
XQ    = 7      # the query: what does a size-7 product cost?
W0    = 3.5    # the starting line, y = 3.5 + 0.8x
W1    = 0.8
ALPHA = 0.2    # learning rate
B     = 1.0    # kernel bandwidth


# ---------------------------------------------------------------- TODO 1
def kernel(d, b=B):
    """The Gaussian kernel  K(d) = exp( -d^2 / (2 b^2) ).

    At d = 0 this is 1.  It falls away fast: the square in the exponent
    means two steps out is already worth about a seventh of one step out.

    Return the weight for a point at distance d.
    """
    return math.exp(-(d * d) / (2.0 * b * b))


# ---------------------------------------------------------------- TODO 2
def gradients(w0, w1, xq=XQ, rows=None):
    """Return (g0, g1), the kernel-weighted gradient sums.

    For each training row (x, y):
        d        = |x - xq|
        k        = kernel(d)
        y_hat    = w0 + w1 * x
        residual = y - y_hat

    Then accumulate, using the deck's sign convention (actual - predicted):
        g0 += k * residual * 1      <- the intercept's attribute is 1
        g1 += k * residual * x      <- the slope's attribute is x

    `rows` is a list of indices into DATA; None means use every row.
    """
    if rows is None:
        rows = range(len(DATA))
    g0 = g1 = 0.0
    for i in rows:
        x, y = DATA[i]
        k = kernel(abs(x - xq))
        residual = y - (w0 + w1 * x)
        g0 += k * residual
        g1 += k * residual * x
    return g0, g1


# ---------------------------------------------------------------- TODO 3
def gd_step(w0, w1, alpha=ALPHA, xq=XQ, rows=None):
    """One gradient-descent step.  Return the NEW (w0, w1).

        w_new = w_old + alpha * gradient

    (Plus, not minus, because gradients() used actual - predicted.  If you
    had used predicted - actual you would subtract here instead.  Both are
    correct; mixing them is not.)
    """
    g0, g1 = gradients(w0, w1, xq, rows)
    return w0 + alpha * g0, w1 + alpha * g1


# ====================================================================
#  Everything below is written for you.
# ====================================================================

def banner(t):
    print("\n" + "=" * 70); print(t); print("=" * 70)


def step1():
    banner("STEP 1  --  what the kernel does to each of the twelve rows")
    print("  query x_q = %d, bandwidth b = %.1f\n" % (XQ, B))
    print("  size   y    d        K       y_hat    y - y_hat")
    for x, y in DATA:
        d = abs(x - XQ); k = kernel(d); yh = W0 + W1 * x
        print("  %4d %3d %4d  %9.6f  %7.2f  %9.2f%s"
              % (x, y, d, k, yh, y - yh, "   <- counts" if k >= 0.01 else ""))
    keep = [x for x, y in DATA if kernel(abs(x - XQ)) >= 0.01]
    print("\n  Rows with K >= 0.01: %s" % keep)
    nn = sorted(range(len(DATA)), key=lambda i: (abs(DATA[i][0]-XQ), i))[:5]
    print("  The 5 nearest neighbours: %s" % [DATA[i][0] for i in nn])
    print("\n  Nobody chose 'five'. The kernel picked out exactly the 5-NN by")
    print("  itself -- which is what makes LWR a soft version of kNN.")


def step2():
    banner("STEP 2  --  one gradient-descent step, the deck's five rows")
    GREEN = [0, 1, 4, 8, 10]          # the rows the deck keeps
    g0, g1 = gradients(W0, W1, rows=GREEN)
    n0, n1 = gd_step(W0, W1, rows=GREEN)
    print("  sum K(y-y_hat)x = %10.6f" % g1)
    print("  sum K(y-y_hat)  = %10.6f\n" % g0)
    print("  w1 = %.1f + %.1f * (%.6f) = %.6f  ->  %.2f" % (W1, ALPHA, g1, n1, round(n1,2)))
    print("  w0 = %.1f + %.1f * (%.6f) = %.6f  ->  %.2f" % (W0, ALPHA, g0, n0, round(n0,2)))
    print("\n  The deck's stated answer: w0 = 3.43, w1 = 0.43")
    ok = round(n0,2) == 3.43 and round(n1,2) == 0.43
    print("  Match: %s" % ok)
    print("\n  prediction at size %d:" % XQ)
    print("    before the step : %.4f" % (W0 + W1*XQ))
    print("    after  the step : %.6f" % (n0 + n1*XQ))
    print("    the deck prints : 6.459515")


def step3():
    banner("STEP 3  --  the deck's table says 0.44. Find out why.")
    GREEN = [0, 1, 4, 8, 10]
    print("  The slide's K*(y-y')*a column reads:")
    print("     -0.65,  -1.75,  -1.75,  2.6,  -0.25     sum = -1.8")
    print("  and 0.8 + 0.2*(-1.8) = %.2f\n" % (0.8 + 0.2*-1.8))
    print("  Now the same five rows at full precision:")
    tot = 0.0
    for i in GREEN:
        x, y = DATA[i]
        k = kernel(abs(x - XQ)); r = y - (W0 + W1*x); t = k*r*x
        tot += t
        print("    size %-3d  K=%.4f  (y-y')=%5.1f  x=%-3d  ->  %10.6f"
              % (x, k, r, x, t))
    print("    %46s sum = %.6f" % ("", tot))
    print("\n  The slide printed 2.6 where the true value is %.6f." 
          % (kernel(1)*0.7*6))
    print("  That one rounding moves the sum from %.4f to -1.8," % tot)
    print("  and 0.44 is what you get from -1.8.")
    print("\n  So 0.44 is not a second answer. It is 0.43 with a rounding")
    print("  error in it -- introduced exactly where the largest weight met")
    print("  the arithmetic, which is where rounding does the most damage.")
    print("\n  Rule: carry full precision through, round only at the end.")


def step4():
    banner("STEP 4  --  the question the deck asks but never answers")
    nn = sorted(range(len(DATA)), key=lambda i: (abs(DATA[i][0]-XQ), i))[:5]
    mean = sum(DATA[i][1] for i in nn) / len(nn)
    ws = sum(kernel(abs(DATA[i][0]-XQ)) * DATA[i][1] for i in nn)
    wd = sum(kernel(abs(DATA[i][0]-XQ)) for i in nn)
    GREEN = [0, 1, 4, 8, 10]
    n0, n1 = gd_step(W0, W1, rows=GREEN)
    print("  'What is the prize of the product with size 7 if 5-NN is")
    print("   considered?'  There are four defensible answers:\n")
    print("    unweighted mean of the 5 nearest    %8.4f" % mean)
    print("    kernel-weighted mean of those 5     %8.4f" % (ws/wd))
    print("    the line BEFORE the gradient step   %8.4f" % (W0 + W1*XQ))
    print("    the line AFTER  one gradient step   %8.4f" % (n0 + n1*XQ))
    print("\n  The deck's answer box gives the last one. But that is the value")
    print("  of a line after ONE step from an arbitrary starting point -- not")
    print("  a converged answer, and not a 5-NN answer.")
    print("\n  And it is worse than 'not converged'. Take more steps:")
    w0, w1 = W0, W1
    for it in range(1, 7):
        w0, w1 = gd_step(w0, w1, rows=GREEN)
        print("    iteration %d:  w0=%12.4f  w1=%12.4f  pred=%14.4f"
              % (it, w0, w1, w0 + w1*XQ))
    print("""
  THIS DIVERGES. The deck's learning rate is too large.

  Gradient descent on a quadratic is stable only while
      alpha  <  2 / (sum of K * x^2)
  and that sum, over the five weighted rows, is about 30.8 -- so alpha
  must stay under about 0.065. The deck uses 0.2, which is three times
  the limit.

  The answer still LOOKS reasonable because the question stops after one
  iteration, and one step from a sensible starting point lands somewhere
  sensible. Keep going and it flies apart.

  Step 5 shows what a stable rate does instead.""")
    print("  In an exam, answer the question as asked -- but know that")
    print("  'one iteration' is doing a lot of work in this problem.")


def step5():
    banner("STEP 5  --  a stable rate, and what bandwidth really controls")
    GREEN = [0, 1, 4, 8, 10]
    print("  First: the same example at a rate inside the stability bound.\n")
    print("     alpha      40 iterations ->  w0        w1       pred")
    for a in (0.2, 0.05, 0.02):
        w0, w1 = W0, W1
        blew = False
        for _ in range(40):
            w0, w1 = gd_step(w0, w1, alpha=a, rows=GREEN)
            if not (abs(w0) < 1e6 and abs(w1) < 1e6):
                blew = True; break
        print("     %5.2f                  %s"
              % (a, "DIVERGED" if blew
                 else "%8.4f  %8.4f  %8.4f" % (w0, w1, w0 + w1*XQ)))
    print("""
  So the converged answer near x_q = 7 is around 8.7, not the 6.4595 the
  single step produced. One step of an unstable descent is not an estimate
  of anything -- it is a number on the way past.

  Now bandwidth. To see what b controls we have to solve the weighted
  regression properly rather than take one step, so this part uses the
  closed-form weighted least-squares fit.""")
    import itertools
    def wls(b):
        # solve the 2x2 weighted normal equations by hand, no numpy needed
        sw = sx = sy = sxx = sxy = 0.0
        for x, y in DATA:
            w = kernel(abs(x - XQ), b)
            sw += w; sx += w*x; sy += w*y; sxx += w*x*x; sxy += w*x*y
        det = sw*sxx - sx*sx
        if abs(det) < 1e-12:
            return None
        w1 = (sw*sxy - sx*sy) / det
        w0 = (sy - w1*sx) / sw
        return w0, w1
    print("\n       b        w0         w1      pred at x=7   rows K>=0.01")
    for b in (0.5, 1.0, 2.0, 5.0, 20.0, 1000.0):
        r = wls(b)
        n = sum(1 for x, y in DATA if kernel(abs(x - XQ), b) >= 0.01)
        if r is None:
            print("  %8.1f   (not enough weighted points to fit a line)" % b)
        else:
            print("  %8.1f  %8.4f  %9.4f  %11.4f   %8d"
                  % (b, r[0], r[1], r[0] + r[1]*XQ, n))
    # the unweighted fit, for comparison
    n = len(DATA)
    sx = sum(x for x, y in DATA); sy = sum(y for x, y in DATA)
    sxx = sum(x*x for x, y in DATA); sxy = sum(x*y for x, y in DATA)
    det = n*sxx - sx*sx
    o1 = (n*sxy - sx*sy)/det; o0 = (sy - o1*sx)/n
    print("\n  ordinary least squares, no weights at all:")
    print("            %8.4f  %9.4f  %11.4f" % (o0, o1, o0 + o1*XQ))
    print("""
  Read the b column downwards and watch LWR turn into ordinary regression.
  By b = 1000 the weighted fit and the unweighted fit agree to four
  decimals, because every row is getting essentially the same weight.

  Small b is the other extreme: at b = 0.5 only ONE row has any real
  weight, so the 'line' is fitted to almost nothing and the prediction
  swings wildly.

  That is the bias-variance trade of M6, with b as the dial. There is no
  neutral setting, and nothing in this unit tells you where to put it.
  That is M15's problem.""")


if __name__ == "__main__":
    step1(); step2(); step3(); step4(); step5()
    print("\n" + "=" * 70)
    print("Done. The through-line: LWR is the LMS rule with one extra factor")
    print("K(d) in it -- and every number above moved because of a choice")
    print("someone made about b, about alpha, or about when to stop.")
    print("=" * 70)
