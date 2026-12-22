"""
ML L08 -- Decision Theory and Logistic Regression
Guided lab.  ~25 minutes.

You will build logistic regression from three small pieces, then use it to
reproduce the two things the deck asserts and this unit checked:

  * least squares BREAKS on a classification problem when you add a point it
    already gets right;
  * squared error on a sigmoid is NON-CONVEX, and cross-entropy is not.

Fill in the three TODOs.  Everything else is written for you.
Run with:   python3 lab.py
(Plain python3 -- NOT python3 -I, which cannot see numpy on this machine.)
"""
import numpy as np

# ---------------------------------------------------------------------------
# TODO 1 -- the sigmoid.
#
#   sigma(z) = 1 / (1 + e^-z)
#
# Use np.exp.  z may be a scalar or an array; numpy handles both if you write
# the formula directly.
# ---------------------------------------------------------------------------
def sigmoid(z):
    # TODO: return 1 / (1 + e^-z)
    raise NotImplementedError("TODO 1: sigmoid")


# ---------------------------------------------------------------------------
# TODO 2 -- the cross-entropy cost.
#
#   J = -(1/m) * sum[ y*log(h) + (1-y)*log(1-h) ]
#
# where h = sigmoid(X @ theta).  X already has its column of ones.
#
# Clip h to [1e-12, 1-1e-12] before taking logs, or a confident-and-correct
# prediction gives log(0) = -inf and the whole thing becomes nan.
# ---------------------------------------------------------------------------
def cost(X, y, theta):
    h = sigmoid(X @ theta)
    # TODO: clip h, then return the cross-entropy above
    raise NotImplementedError("TODO 2: cross-entropy cost")


# ---------------------------------------------------------------------------
# TODO 3 -- the gradient.
#
#   dJ/dtheta_j = (1/m) * sum[ (h - y) * x_j ]
#
# In matrix form that is  X.T @ (h - y) / m  -- one line.
#
# Look at it when you are done: it is M5's linear-regression gradient with a
# different h.  That is the whole relationship between the two models.
# ---------------------------------------------------------------------------
def gradient(X, y, theta):
    h = sigmoid(X @ theta)
    # TODO: return the gradient vector
    raise NotImplementedError("TODO 3: gradient")


# ===========================================================================
# Everything below is written for you.
# ===========================================================================

def fit(X, y, alpha=0.05, iters=120000):
    theta = np.zeros(X.shape[1])
    for _ in range(iters):
        theta = theta - alpha * gradient(X, y, theta)
    return theta

def design(x):
    return np.vstack([np.ones_like(x), x]).T

def least_squares(x, y):
    return np.linalg.lstsq(design(x), y, rcond=None)[0]

def rule(s):
    print("\n" + "=" * 72); print(s); print("=" * 72)


# -- the data ---------------------------------------------------------------
# Eight students, CGPA on one axis, cleanly separated.
x  = np.array([1.0, 1.5, 2.0, 2.5,  3.5, 4.0, 4.5, 5.0])
y  = np.array([0,   0,   0,   0,    1,   1,   1,   1.])
# The same eight, plus one more who also got an offer -- with CGPA 16.
# Note this student is not an error and not mislabelled.  They are the most
# OBVIOUSLY correct class-1 example in the whole set.
x2 = np.append(x, 16.0)
y2 = np.append(y, 1.0)


# -- step 1 -----------------------------------------------------------------
rule("STEP 1  --  the sigmoid behaves as the deck describes")
for z in (-6, -1, 0, 1, 6):
    print(f"  sigma({z:+d}) = {sigmoid(z):.6f}")
assert abs(sigmoid(0) - 0.5) < 1e-12, "sigma(0) must be exactly 0.5"
print("\n  sigma(0) = 0.5 exactly, so the decision boundary h = 0.5 is the")
print("  hyperplane z = 0.  Logistic regression is still a LINEAR classifier.")
print(f"\n  derivative identity  sigma'(z) = sigma(z) * (1 - sigma(z)):")
for n in (7, 101, 10001):
    zz = np.linspace(-6, 6, n)
    gap = np.abs(np.gradient(sigmoid(zz), zz) - sigmoid(zz)*(1-sigmoid(zz))).max()
    print(f"    {n:5d} sample points (spacing {12/(n-1):.5f}):  max gap {gap:.2e}")
print("  The gap shrinks with the spacing, which is how you know it is the")
print("  finite difference being crude and not the identity being wrong.")


# -- step 2 -----------------------------------------------------------------
rule("STEP 2  --  least squares breaks when you ADD A CORRECT POINT")
for label, (xx, yy) in (("eight students      ", (x, y)),
                        ("plus the CGPA-16 one", (x2, y2))):
    w = least_squares(xx, yy)
    boundary = (0.5 - w[0]) / w[1]
    pred = (w[0] + w[1] * xx > 0.5).astype(int)
    wrong = [float(a) for a, b, p in zip(xx, yy, pred) if p != b]
    print(f"  {label}:  boundary at CGPA {boundary:.4f}   "
          f"errors {int((pred != yy).sum())}   wrong at {wrong}")
print("\n  Adding a student the model ALREADY classified correctly moved the")
print("  boundary 0.59 to the right and cost us the student at CGPA 3.5.")
print("  Squared error punishes predicting 2.1 when the target is 1 -- even")
print("  though that is not a mistake, it is emphatically right.")


# -- step 3 -----------------------------------------------------------------
rule("STEP 3  --  logistic regression does not move")
for label, (xx, yy) in (("eight students      ", (x, y)),
                        ("plus the CGPA-16 one", (x2, y2))):
    th = fit(design(xx), yy)
    boundary = -th[0] / th[1]
    pred = (sigmoid(design(xx) @ th) > 0.5).astype(int)
    print(f"  {label}:  boundary at CGPA {boundary:.4f}   "
          f"errors {int((pred != yy).sum())}")
th = fit(design(x), y)
print("\n  Why it does not care -- look at what the new point contributes:")
for xv in (3.5, 16.0):
    p = sigmoid(th[0] + th[1] * xv)
    print(f"    CGPA {xv:5.1f}:  predicted probability {p:.8f},  "
          f"residual (h - y) = {p - 1:+.3e}")
print("\n  At CGPA 16 the residual is EXACTLY zero in double precision.  The")
print("  sigmoid has saturated, so that point contributes nothing at all to")
print("  the gradient.  The student at 3.5 still has a real residual and")
print("  still matters.  That is the entire mechanism.")


# -- step 4 -----------------------------------------------------------------
rule("STEP 4  --  'non-convex' vs 'convex', measured rather than asserted")
xs = np.array([-2.0, -1.2, -0.4, 0.6, 1.4, 2.3])
ys = np.array([1.0, 0, 0, 1, 1, 0.])          # deliberately noisy labels
W = np.linspace(-8, 8, 1200)
J_sq = np.array([np.mean((sigmoid(w * xs) - ys) ** 2) / 2 for w in W])
J_ce = np.array([cost(xs.reshape(-1, 1), ys, np.array([w])) for w in W])
for name, J in (("squared error", J_sq), ("cross-entropy", J_ce)):
    d2 = np.diff(J, 2)
    neg = int((d2 < -1e-14).sum())
    verdict = "NON-CONVEX" if neg > 0 else "convex"
    print(f"  {name}:  second difference negative at {neg:5d} of {len(d2)} "
          f"points  ->  {verdict}")
print("\n  A convex function can never have a negative second difference.")
print("  Squared error on a sigmoid is concave over much of the range -- and")
print("  it is FLATTEST exactly where the model is most wrong, because the")
print("  sigmoid has saturated there.  Gradient descent crawls on that.")


# -- step 5 -----------------------------------------------------------------
rule("STEP 5  --  the deck's own job-offer table")
D = np.array([[5.5, 6.7, 1], [5.0, 7.0, 0], [8.0, 6.0, 1],
              [9.0, 7.0, 1], [6.0, 8.0, 0], [7.5, 7.3, 0]])
Xd = np.hstack([np.ones((6, 1)), D[:, :2]])
yd = D[:, 2]
print("  The deck's sample rule is  IF CGPA < 7 THEN Job = 1 ELSE Job = 0")
r = (D[:, 0] < 7).astype(int)
print(f"    that rule gets {int((r == yd).sum())} of 6 right "
      f"-- worse than a coin.\n")
# features on wildly different scales would need scaling (M3, M5); here they
# are close enough that a small alpha and many iterations will do.
td = fit(Xd, yd, alpha=0.02, iters=400000)
hd = sigmoid(Xd @ td)
pd_ = (hd > 0.5).astype(int)
print(f"  logistic regression:  theta = [{td[0]:+.4f}, {td[1]:+.4f}, {td[2]:+.4f}]")
print(f"    final cost {cost(Xd, yd, td):.6f},  "
       f"gets {int((pd_ == yd).sum())} of 6 right")
print("\n    CGPA   IQ   actual   P(Job=1)   predicted")
for row, p, q in zip(D, hd, pd_):
    print(f"    {row[0]:4.1f} {row[1]:5.1f}      {int(row[2])}      "
          f"{p:.4f}        {int(q)}")
print("\n  Look at the sign on IQ: NEGATIVE, which would say brighter students")
print("  get fewer offers.  That is not a finding, it is six data points and")
print("  three parameters -- the model can place a boundary through almost")
print("  any arrangement of six points, and the coefficients that result mean")
print("  very little individually.  M13 is about not being fooled by this.")
print("  The thing to notice is what you GET: a probability per student, not")
print("  just a label.  That is what lets you move the threshold later when")
print("  the two kinds of mistake turn out to cost different amounts -- the")
print("  whole reason the deck separates inference from decision.")

rule("DONE")
print("""
What you built:
  * sigmoid, cross-entropy and the gradient -- three small functions that are
    all logistic regression actually is;
  * a demonstration that least squares loses a correctly classified point when
    you add another correct point, and logistic regression does not;
  * a measurement showing squared-error-on-a-sigmoid really is non-convex.

The one line worth remembering:

    theta_j  <-  theta_j  -  (alpha/m) * sum (h - y) * x_j

which is M5's update with h = sigmoid(theta.T x) instead of theta.T x.  Every
habit from M5 (scaling, choosing alpha) and M7 (ridge, lasso, lambda on a
validation set) transfers unchanged.

Next: M9 asks how good a classifier actually is -- and why 'accuracy' is a
far more dangerous word than RMSE ever was.
""")
