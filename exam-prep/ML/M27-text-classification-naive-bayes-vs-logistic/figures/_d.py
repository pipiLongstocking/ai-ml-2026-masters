import numpy as np, warnings
from collections import Counter
warnings.filterwarnings('ignore')

# ---------------- Example 1: the five-sentence Sports example ----------------
TRAIN1 = [("a great game","S"), ("the election was over","N"),
          ("very clean match","S"), ("a clean but forgettable game","S"),
          ("it was a close election","N")]
TEST1  = "a very close game".split()
DOCS1  = {k:[d for d,t in TRAIN1 if t==k] for k in "SN"}
TOK1   = {k:[w for d in DOCS1[k] for w in d.split()] for k in "SN"}
CNT1   = {k:Counter(TOK1[k]) for k in "SN"}
V1     = sorted({w for d,_ in TRAIN1 for w in d.split()})
PRI1   = {k:len(DOCS1[k])/len(TRAIN1) for k in "SN"}
NTOK1  = {k:len(TOK1[k]) for k in "SN"}          # S=11, N=9  -- the slide's denominators

def post1(k, alpha=1.0):
    d = NTOK1[k] + alpha*len(V1)
    p = PRI1[k]
    for w in TEST1: p *= (CNT1[k][w] + alpha)/d
    return p

P1_S, P1_N = post1("S",1.0), post1("N",1.0)
P1_NORM    = P1_S/(P1_S+P1_N)
SLIDE1_S, SLIDE1_N = 0.00002765, 0.00002396
SLIDE1_NORM = SLIDE1_S/(SLIDE1_S+SLIDE1_N)
P1_S0, P1_N0 = post1("S",0.0), post1("N",0.0)    # both exactly zero
ALPHAS = [0.01,0.1,0.5,1.0,2.0,5.0,20.0]
ALPHA_CURVE = [(a, post1("S",a)/(post1("S",a)+post1("N",a))) for a in ALPHAS]

# ---------------- Example 2: the Stanford IR-book China example --------------
TRAIN2 = [("chinese beijing chinese","c"), ("chinese chinese shanghai","c"),
          ("chinese macao","c"), ("tokyo japan chinese","n")]
TEST2  = "chinese chinese chinese tokyo japan".split()
DOCS2  = {k:[d for d,t in TRAIN2 if t==k] for k in "cn"}
TOK2   = {k:[w for d in DOCS2[k] for w in d.split()] for k in "cn"}
CNT2   = {k:Counter(TOK2[k]) for k in "cn"}
V2     = sorted({w for d,_ in TRAIN2 for w in d.split()})
PRI2   = {"c":3/4, "n":1/4}

def mnb2(k, alpha=1.0):
    d = len(TOK2[k]) + alpha*len(V2); p = PRI2[k]
    for w in TEST2: p *= (CNT2[k][w]+alpha)/d
    return p

def bnb2(k, alpha=1.0):
    """Bernoulli NB: presence/absence over the whole vocabulary."""
    present = set(TEST2); nd = len(DOCS2[k]); p = PRI2[k]
    df = Counter(w for d in DOCS2[k] for w in set(d.split()))
    for w in V2:
        pw = (df[w]+alpha)/(nd+2*alpha)
        p *= pw if w in present else (1-pw)
    return p

P2_C, P2_N   = mnb2("c"), mnb2("n")
B2_C, B2_N   = bnb2("c"), bnb2("n")
MNB_WINNER   = "China" if P2_C > P2_N else "not China"
BNB_WINNER   = "China" if B2_C > B2_N else "not China"
BERNOULLI_FLIPS = (MNB_WINNER != BNB_WINNER)

# ---------------- the GNB -> logistic form, checked numerically --------------
class SharedVarGNB:
    """Gaussian NB with sigma_i independent of the class -- the slide's assumption."""
    def fit(self, X, y):
        self.pi = float((y==1).mean())
        self.m  = [X[y==k].mean(0) for k in (0,1)]
        self.v  = np.average([X[y==k].var(0) for k in (0,1)], axis=0,
                             weights=[(y==0).sum(), (y==1).sum()])
        self.v  = np.maximum(self.v, 1e-9)
        return self
    def _lp(self, X):
        out=[]
        for k in (0,1):
            lp = np.log(max(self.pi,1e-12) if k else max(1-self.pi,1e-12))
            lp = lp - 0.5*(((X-self.m[k])**2)/self.v + np.log(2*np.pi*self.v)).sum(1)
            out.append(lp)
        return np.array(out).T
    def proba1(self, X):
        L=self._lp(X); L=L-L.max(1,keepdims=True); e=np.exp(L)
        return e[:,1]/e.sum(1)
    def predict(self, X): return self._lp(X).argmax(1)
    def theta(self):
        """P(Y=1|X) = 1 / (1 + exp(th0 + sum_i th_i X_i))   -- the slide's form."""
        th  = (self.m[0]-self.m[1])/self.v
        th0 = np.log((1-self.pi)/self.pi) + ((self.m[1]**2-self.m[0]**2)/(2*self.v)).sum()
        return float(th0), th

def _gnb_demo():
    r=np.random.default_rng(0); n=4000; d=4
    mu1=np.array([1.2,-0.8,0.5,1.0]); sd=np.array([1.,1.5,0.8,1.2])
    y=r.integers(0,2,n)
    X=np.where(y[:,None]==1, mu1, 0.0) + r.normal(0,1,(n,d))*sd
    g=SharedVarGNB().fit(X,y); th0,th=g.theta()
    form=1.0/(1.0+np.exp(th0 + X@th))
    gap=float(np.abs(form-g.proba1(X)).max())
    from sklearn.linear_model import LogisticRegression
    lr=LogisticRegression(C=1e6,max_iter=5000).fit(X,y)
    return gap, th0, th, float(lr.intercept_[0]), lr.coef_[0], \
           float(((g.proba1(X)>0.5)==y).mean()), float(lr.score(X,y))
FORM_GAP, TH0, TH, LR_B0, LR_B, GNB_ACC, LR_ACC = _gnb_demo()
WEIGHT_GAP = float(np.abs(-TH - LR_B).mean())

# ---------------- generative vs discriminative -------------------------------
def _race(d, ns, rho=0.0, reps=25, seed0=7000):
    from sklearn.linear_model import LogisticRegression
    mu1=np.r_[np.full(min(d,8),0.9), np.zeros(max(0,d-8))][:d]
    sd=np.linspace(0.8,1.6,d)
    rows=[]
    for ntr in ns:
        ds=[];A=[];B=[]
        for s in range(reps):
            r=np.random.default_rng(seed0+s*53); N=ntr+3000
            yy=r.integers(0,2,N)
            if rho>0:
                z=r.normal(0,1,(N,1)); e=r.normal(0,1,(N,d))
                XX=np.where(yy[:,None]==1,mu1,0.0)+np.sqrt(rho)*z+np.sqrt(1-rho)*e
            else:
                XX=np.where(yy[:,None]==1,mu1,0.0)+r.normal(0,1,(N,d))*sd
            Xtr,ytr,Xte,yte=XX[:ntr],yy[:ntr],XX[ntr:],yy[ntr:]
            if len(set(ytr))<2: continue
            a=float((SharedVarGNB().fit(Xtr,ytr).predict(Xte)==yte).mean())
            b=float(LogisticRegression(max_iter=5000).fit(Xtr,ytr).score(Xte,yte))
            A.append(a);B.append(b);ds.append(a-b)
        ds=np.array(ds); se=float(ds.std(ddof=1)/np.sqrt(len(ds)))
        rows.append((ntr,float(np.mean(A)),float(np.mean(B)),float(ds.mean()),2*se))
    return rows

NS_RACE = [10,20,40,80,160,400,1500]
RACE_OK  = _race(20, NS_RACE, rho=0.0)        # independence HOLDS
RACE_BAD = _race(20, NS_RACE, rho=0.9, seed0=9000)  # independence FAILS
OK_FIRST, OK_LAST = RACE_OK[0][3], RACE_OK[-1][3]
BAD_LAST = RACE_BAD[-1]

PALETTE = dict(blue="#2b6cb0", green="#2f855a", amber="#b7791f", red="#c53030",
               purple="#6b46c1", ink="#1a202c", muted="#718096",
               grid="#e2e8f0", fill="#ebf4ff")

def _selfcheck():
    assert NTOK1["S"]==11 and NTOK1["N"]==9 and len(V1)==14
    assert (CNT1["S"]["a"],CNT1["S"]["very"],CNT1["S"]["close"],CNT1["S"]["game"])==(2,1,0,2)
    assert CNT1["N"]["a"]==1
    assert abs(P1_S-SLIDE1_S) < 5e-9, P1_S           # the slide's Sports value is right
    assert abs(P1_N-SLIDE1_N) > 1e-5, P1_N           # its Not-Sports value is not
    assert P1_S > P1_N and SLIDE1_S > SLIDE1_N       # same verdict either way
    assert P1_NORM > 0.8 and SLIDE1_NORM < 0.6       # very different confidence
    assert P1_S0 == 0.0 and P1_N0 == 0.0             # BOTH classes vanish unsmoothed
    assert ALPHA_CURVE[0][1] > 0.99 and ALPHA_CURVE[-1][1] < 0.70
    assert len(V2)==6 and len(TOK2["c"])==8 and len(TOK2["n"])==3
    assert abs((CNT2["c"]["chinese"]+1)/(8+6) - 3/7) < 1e-12
    assert abs(P2_C-0.0003)<5e-5 and abs(P2_N-0.0001)<5e-5
    assert MNB_WINNER=="China" and BERNOULLI_FLIPS
    assert FORM_GAP < 1e-10, FORM_GAP                # the derivation is exact
    assert WEIGHT_GAP > 1e-3                         # but the weights differ
    assert OK_FIRST > 0 and OK_FIRST > OK_LAST       # NB ahead, advantage decays
    for n,a,b,dm,se in RACE_OK: assert dm > se, (n,dm,se)
    assert BAD_LAST[3] < -0.2 and abs(BAD_LAST[3]) > BAD_LAST[4]
    print("M27 _d.py self-check OK")
    print("  Ex1 alpha=1: P(S)=%.10f (slide %.8f)  P(N)=%.10f (slide %.8f)"
          %(P1_S,SLIDE1_S,P1_N,SLIDE1_N))
    print("      ratio ours %.3f vs slide %.3f ; P(Sports) %.4f vs %.4f"
          %(P1_S/P1_N, SLIDE1_S/SLIDE1_N, P1_NORM, SLIDE1_NORM))
    print("  Ex1 alpha=0: P(S)=%g  P(N)=%g  -- BOTH zero"%(P1_S0,P1_N0))
    print("  Ex2 multinomial %.6f vs %.6f -> %s"%(P2_C,P2_N,MNB_WINNER))
    print("  Ex2 Bernoulli   %.6f vs %.6f -> %s  (flips: %s)"
          %(B2_C,B2_N,BNB_WINNER,BERNOULLI_FLIPS))
    print("  GNB closed form matches its own posterior to %.2e"%FORM_GAP)
    print("  mean |slope difference| vs fitted logistic regression: %.4f"%WEIGHT_GAP)
    print("  race, assumptions hold : n=%d %+.4f -> n=%d %+.4f"
          %(RACE_OK[0][0],OK_FIRST,RACE_OK[-1][0],OK_LAST))
    print("  race, assumptions fail : n=%d GNB %.4f LR %.4f diff %+.4f"
          %(BAD_LAST[0],BAD_LAST[1],BAD_LAST[2],BAD_LAST[3]))

if "PALETTE" not in dir(): _selfcheck()
