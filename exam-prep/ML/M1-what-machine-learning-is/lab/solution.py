"""
ML M1 --- SOLUTION. Try lab.py first.

ML M1 --- lab: the whole workflow in forty lines.

You are building the slides' demo case study end to end: predict a used car's
price from its mileage. No libraries. The point today is not the mathematics
(M4 and M5 derive all of it) --- it is the SHAPE of a machine learning program,
so that when the mathematics arrives you already know where it goes.

Fill in each TODO, then run:    python3 lab.py
The file checks itself and tells you what is still wrong.
"""
import random

# ---------------------------------------------------------------- the data
# 40 used cars. x = mileage (km per litre), y = price (lakh rupees).
# Generated from a real-ish relationship plus noise, with a fixed seed so your
# numbers match the ones quoted in the comments below.
def make_cars(seed=11, n=40):
    rng = random.Random(seed)
    rows = []
    for _ in range(n):
        x = rng.uniform(8.0, 24.0)
        y = 14.5 - 0.42 * x + rng.gauss(0, 0.9)      # better mileage, cheaper car
        rows.append((x, y))
    return rows


# ------------------------------------------------------------------ step 1
def train_test_split(rows, frac=0.7, seed=0):
    """Shuffle, then cut at `frac`. Returns (train, test).

    The test rows must not influence ANYTHING until step 4 --- not the fit, not
    a choice of model, not a glance. This habit is worth more than any formula
    in the unit, and M13 is entirely about doing it properly.
    """
    idx = list(range(len(rows)))
    random.Random(seed).shuffle(idx)
    # TODO 1: compute the cut point, then build the two lists.
    #   cut   = how many rows belong to TRAIN (use int(frac * len(rows)))
    #   train = rows at the first `cut` shuffled indices
    #   test  = rows at the remaining shuffled indices
    cut = int(frac * len(rows))
    train = [rows[i] for i in idx[:cut]]
    test = [rows[i] for i in idx[cut:]]
    return train, test


# ------------------------------------------------------------------ step 2
def fit_line(train):
    """Least-squares straight line y = m*x + c through the training points.

    The formula is handed to you; M4 derives it from scratch and M5 finds the
    same answer by gradient descent instead.

        m = sum((x - xbar)(y - ybar)) / sum((x - xbar)^2)
        c = ybar - m * xbar
    """
    n = len(train)
    xbar = sum(x for x, _ in train) / n
    ybar = sum(y for _, y in train) / n
    # TODO 2: compute num, den, then m and c.
    num = sum((x - xbar) * (y - ybar) for x, y in train)
    den = sum((x - xbar) ** 2 for x, _ in train)
    m = num / den
    c = ybar - m * xbar
    return m, c


# ------------------------------------------------------------------ step 3
def rmse(rows, m, c):
    """Root mean squared error --- this project's P, from <T, P, E>.

    Square each miss so that big misses hurt disproportionately, average them,
    then take the square root to get back into the units of y (lakh rupees).
    """
    n = len(rows)
    return (sum((y - (m * x + c)) ** 2 for x, y in rows) / n) ** 0.5


# --------------------------------------------------------------- the checks
def main():
    cars = make_cars()
    train, test = train_test_split(cars)
    if train is None or test is None:
        print("TODO 1 not done yet --- train_test_split still returns None.")
        return
    print(f"step 1  {len(train)} training rows, {len(test)} test rows "
          f"(expected 28 and 12)")
    assert len(train) == 28 and len(test) == 12, "the 70/30 cut is off"
    assert not (set(map(id, train)) & set(map(id, test))), "a row is in both sets"

    m, c = fit_line(train)
    if m is None:
        print("TODO 2 not done yet --- fit_line still returns None.")
        return
    print(f"step 2  fitted line: price = {m:+.3f} * mileage + {c:.3f}")
    print(f"        the slope is negative, as it should be: more mileage, cheaper car")
    assert m < 0, "slope should be negative for this data"

    tr, te = rmse(train, m, c), rmse(test, m, c)
    if tr is None:
        print("TODO 3 not done yet --- rmse still returns None.")
        return
    print(f"step 3  RMSE on train = {tr:.3f} lakh")
    print(f"        RMSE on test  = {te:.3f} lakh")
    print(f"        the test error is the honest one. It is the only number that")
    print(f"        says anything about cars the model has never seen.")

    # ------------------------------------------------------------- step 4
    # Gate 1 of the workflow: IS THERE A PATTERN TO DETECT?
    # Here, deliberately, there is not. y is pure noise, unrelated to x.
    print()
    print("step 4  the same pipeline on data with NO pattern in it")
    rng = random.Random(5)
    noise = [(rng.uniform(8, 24), rng.gauss(6, 2)) for _ in range(40)]
    ntr, nte = train_test_split(noise)
    nm, nc = fit_line(ntr)
    print(f"        fitted line: y = {nm:+.3f} * x + {nc:.3f}   (x tells us nothing)")
    print(f"        RMSE on train = {rmse(ntr, nm, nc):.3f}")
    print(f"        RMSE on test  = {rmse(nte, nm, nc):.3f}")
    print()
    print("        Read those two numbers. The fit SUCCEEDED --- it produced a")
    print("        slope, an intercept and a respectable-looking training error,")
    print("        with absolutely nothing to learn. Nothing in the procedure")
    print("        objected. That is why gate 1 exists: a model will happily")
    print("        report confident predictions about pure noise, and only a")
    print("        held-out set gives you any chance of noticing.")
    print()
    print(f"        For comparison, the real cars: train {tr:.3f}, test {te:.3f}.")
    print("        On the cars the two agree, because there is a real pattern and")
    print("        the model found it. On the noise, agreement means nothing was")
    print("        found --- the line is as bad on data it trained on as on data")
    print("        it did not. The test that actually separates them is below.")
    print()
    print("        Compare each model against the DUMBEST possible predictor:")
    print("        ignore x entirely and always answer with the training mean.")
    print("        A model that cannot beat that has learned nothing at all.")
    print()
    base_car = (sum(y for _, y in train) / len(train))
    base_noi = (sum(y for _, y in ntr) / len(ntr))
    dumb_car = (sum((y - base_car) ** 2 for _, y in test) / len(test)) ** 0.5
    dumb_noi = (sum((y - base_noi) ** 2 for _, y in nte) / len(nte)) ** 0.5
    print(f"        cars : always-the-mean {dumb_car:.3f}  vs  model {te:.3f}"
          f"   -> {100 * (1 - te / dumb_car):.0f}% better")
    print(f"        noise: always-the-mean {dumb_noi:.3f}  vs  model "
          f"{rmse(nte, nm, nc):.3f}   -> {100 * (1 - rmse(nte, nm, nc) / dumb_noi):+.0f}% better")
    print()
    print("        On the cars the line is far better than the mean: x genuinely")
    print("        carries information about price. On the noise it is no better")
    print("        --- and it can even come out WORSE, because the slope it")
    print("        invented from the training rows is actively wrong on the test")
    print("        rows. THAT is how you tell, and the ratio of those two numbers")
    print("        is exactly R-squared, which Unit M6 makes precise.")


if __name__ == "__main__":
    main()
