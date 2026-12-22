# Shared data for M21 (CS11 slides 34-39). Everything the companion, figures,
# lab and lecture page quote comes from here.
import math
from fractions import Fraction as F

# ---- slide 38's toy table -------------------------------------------------
TOY = [(2.0, 3.0, 1.0, 1), (-1.2, 2.0, 0.4, 1),
       (1.2, 0.3, 0.0, 0), (2.2, 1.1, 0.0, 1)]

# ---- slide 39's table: Humidity is now a real number ----------------------
# NOTE row 4's Sky is Rainy here; on slide 28 the same row was Sunny, which is
# what removed the zero that unit M20 was about.
CATS = ["AirTemp", "Sky", "Wind", "Forecast"]
ROWS = [("Warm", "Sunny", "Strong", "Same",   85, "Yes"),
        ("Warm", "Sunny", "Strong", "Same",   80, "No"),
        ("Cold", "Rainy", "Strong", "Change", 70, "No"),
        ("Warm", "Rainy", "Breeze", "Same",   83, "Yes"),
        ("Hot",  "Sunny", "Breeze", "Same",   90, "No"),
        ("Cold", "Rainy", "Strong", "Change", 50, "No"),
        ("Warm", "Sunny", "Strong", "Change", 85, "Yes")]
QCAT = ("Warm", "Rainy", "Breeze", "Same")
QHUM = 60.0

YES = [r for r in ROWS if r[5] == "Yes"]
NO  = [r for r in ROWS if r[5] == "No"]
HUM = {"Yes": [r[4] for r in YES], "No": [r[4] for r in NO]}

def mean(v):
    return sum(v) / len(v)

def var(v, ddof=0):
    """ddof=0 is the MLE (/n) variance -- what sklearn's GaussianNB uses.
    ddof=1 is the unbiased sample variance (/(n-1))."""
    m = mean(v)
    return sum((t - m) ** 2 for t in v) / (len(v) - ddof)

def sd(v, ddof=0):
    return math.sqrt(var(v, ddof))

def gauss(x, mu, s):
    """The Gaussian DENSITY. Not a probability -- it can exceed 1."""
    return math.exp(-((x - mu) ** 2) / (2 * s * s)) / (s * math.sqrt(2 * math.pi))

def cat_factor(cls, i):
    rows = YES if cls == "Yes" else NO
    return F(sum(1 for r in rows if r[i] == QCAT[i]), len(rows))

def prior(cls):
    return F(len(YES) if cls == "Yes" else len(NO), len(ROWS))

def score(cls, ddof=0, sd_override=None):
    """The full naive Bayes score: prior x four categorical factors x density."""
    p = float(prior(cls))
    for i in range(len(CATS)):
        p *= float(cat_factor(cls, i))
    s = sd_override if sd_override is not None else sd(HUM[cls], ddof)
    return p * gauss(QHUM, mean(HUM[cls]), s)

def log_score(cls, ddof=0):
    """The same thing in log space -- what every real implementation does."""
    t = math.log(float(prior(cls)))
    for i in range(len(CATS)):
        t += math.log(float(cat_factor(cls, i)))
    return t + math.log(gauss(QHUM, mean(HUM[cls]), sd(HUM[cls], ddof)))

def predict(ddof=0):
    return "Yes" if score("Yes", ddof) > score("No", ddof) else "No"

def sigmas_out(cls, ddof=0):
    """How many standard deviations the query sits from the class mean."""
    return abs(QHUM - mean(HUM[cls])) / sd(HUM[cls], ddof)

def sd_for_density(target, cls="Yes"):
    """The sd that would make the density at QHUM equal `target`."""
    mu, lo, hi = mean(HUM[cls]), 0.3, 6.0
    for _ in range(300):
        m = (lo + hi) / 2
        if gauss(QHUM, mu, m) < target: lo = m
        else: hi = m
    return (lo + hi) / 2

DECK_SD = {"Yes": 1.15, "No": 17.08}     # what slide 39 prints as "sigma^2"
DECK_PRINTED_DENSITY = 0.15e-95          # what slide 39 prints for P(60|Yes)

def _selfcheck():
    x1 = [r[0] for r in TOY if r[3] == 1]
    print("toy  mu=%.4f  var(/n)=%.4f  (slide: 1 and 2.43)" % (mean(x1), var(x1)))
    for c in ("Yes", "No"):
        print("%s  mean=%.4f  sd(/n)=%.4f  sd(/(n-1))=%.4f   slide prints %.2f"
              % (c, mean(HUM[c]), sd(HUM[c]), sd(HUM[c], 1), DECK_SD[c]))
    for d in (0, 1):
        print("ddof=%d  Yes %.4e  No %.4e  -> %s   (%.1f sigmas out)"
              % (d, score("Yes", d), score("No", d), predict(d), sigmas_out("Yes", d)))
    print("sd needed for the deck's 0.15e-95: %.6f" % sd_for_density(DECK_PRINTED_DENSITY))
    print("log scores: Yes %.4f  No %.4f" % (log_score("Yes"), log_score("No")))

if "PALETTE" not in dir():
    _selfcheck()
