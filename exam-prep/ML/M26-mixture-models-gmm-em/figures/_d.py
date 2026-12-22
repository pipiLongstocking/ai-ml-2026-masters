import numpy as np, warnings
warnings.filterwarnings('ignore')

# ---------- the lecture's own worked example ----------
DOCS  = np.array([[2.,2.],[4.,5.],[7.,2.]])
NAMES = ["Doc1","Doc2","Doc3"]
MU0   = [np.array([3.,3.]), np.array([4.,4.])]
SD0   = [np.array([4.,0.707]), np.array([0.5,0.707])]   # the slide's "SDs" = sigma
PI0   = [0.5,0.5]
VAR0  = [s*s for s in SD0]

def npdf(x,m,s): return np.exp(-(x-m)**2/(2.0*s*s))/(s*np.sqrt(2*np.pi))

def estep(mu,var,pi,X=DOCS):
    W=np.zeros((len(X),len(pi)))
    for n in range(len(X)):
        for k in range(len(pi)):
            W[n,k]=pi[k]*np.prod(np.exp(-(X[n]-mu[k])**2/(2*var[k]))
                                 /np.sqrt(2*np.pi*var[k]))
    S=W.sum(1)
    return W, S, W/S[:,None], float(np.log(S).sum())

def mstep(R,X=DOCS):
    N=R.sum(0)
    mu=[(R[:,k:k+1]*X).sum(0)/N[k] for k in range(R.shape[1])]
    var=[(R[:,k:k+1]*(X-mu[k])**2).sum(0)/N[k] for k in range(R.shape[1])]
    return N, mu, var, [N[k]/len(X) for k in range(R.shape[1])]

W1, S1, R1, LL1 = estep(MU0, VAR0, PI0)
N1, MU1, VAR1, PI1 = mstep(R1)

# every number the slides print
SLIDE_W11   = 0.01004          # slide 61, Weight1*N1 for Doc1
SLIDE_D2    = (0.0005, 0.0828, 0.0833, 0.006, 0.994)   # slide 64/16, Doc2
SLIDE_LL    = -12.16           # slide 65
SLIDE_N1    = 2.0059           # slide 67
SLIDE_MU1   = (4.49, 2.00)
SLIDE_IT2   = {"mu1":(4.49,2.0),"sd1":(6.32,0.03),"pi1":0.67,
               "mu2":(3.99,4.99),"sd2":(0.001,0.001),"pi2":0.33}

# the "SDs" column of slide 69 holds VARIANCES, not standard deviations
SD_IS_VAR = [(6.32, float(VAR1[0][0]), float(np.sqrt(VAR1[0][0]))),
             (0.03, float(VAR1[0][1]), float(np.sqrt(VAR1[0][1])))]

# rounded-vs-exact log-likelihood
LL_ROUNDED = float(np.log(0.010)+np.log(0.083)+np.log(0.006))   # -12.21

# ---------- the example diverges ----------
def em_path(iters=3, floor=0.0):
    mu=[m.copy() for m in MU0]; var=[v.copy() for v in VAR0]; pi=list(PI0)
    out=[]
    for t in range(iters):
        W,S,R,ll = estep(mu,var,pi)
        N,mu,var,pi = mstep(R)
        if floor>0: var=[np.maximum(v,floor) for v in var]
        out.append({"it":t+1,"ll":ll,"R":R.copy(),
                    "mu":[m.copy() for m in mu],"var":[v.copy() for v in var],
                    "pi":list(pi)})
        if not np.all(np.isfinite(np.concatenate(var))) or np.min(np.concatenate(var))<=0:
            break
    return out

PATH      = em_path(3)
LL_IT1    = PATH[0]["ll"]                 # -12.158
LL_IT2    = PATH[1]["ll"]                 # +0.45  -- already POSITIVE
# the variance slide 69 quotes as "0.001": the output of iteration 1's M-step
VAR2_IT2  = tuple(float(v) for v in PATH[0]["var"][1])
BLOWS_UP_AT = 3
MIN_VAR_IT3 = float(np.min(np.concatenate(PATH[2]["var"]))) if len(PATH)>2 else 0.0

FLOORS = []
for _f in (1e-6,1e-3,1e-2,1e-1):
    _p=em_path(60,floor=_f); FLOORS.append((_f,float(_p[-1]["ll"])))

# ---------- soft vs hard ----------
def overlap_data(seed=3,n=120):
    r=np.random.default_rng(seed)
    return np.vstack([r.normal([0,0],[1,1],(n,2)), r.normal([3,0],[1,1],(n,2))])

def _soft():
    from sklearn.mixture import GaussianMixture
    D=overlap_data(); g=GaussianMixture(2,n_init=10,random_state=0).fit(D)
    P=g.predict_proba(D).max(1)
    return len(D), int((P<0.9).sum()), int((P<0.6).sum())
N_OVER, SOFT_LT90, SOFT_LT60 = _soft()
SOFT_PCT90 = 100.0*SOFT_LT90/N_OVER
SOFT_PCT60 = 100.0*SOFT_LT60/N_OVER

# ---------- elongated clusters: k-means cannot, GMM can ----------
def stripes(seed=7,n=300):
    r=np.random.default_rng(seed); M=np.array([[6.,0.],[0.,0.35]])
    return (np.vstack([r.normal(0,1,(n,2))@M, r.normal(0,1,(n,2))@M+np.array([0,3.0])]),
            np.r_[np.zeros(n),np.ones(n)])

def _acc(p,t): a=float((p==t).mean()); return max(a,1-a)

def _stripes():
    from sklearn.mixture import GaussianMixture
    from sklearn.cluster import KMeans
    E,t=stripes()
    km=KMeans(2,n_init=10,random_state=0).fit(E)
    out={"km":_acc(km.labels_,t)}
    for tag,tol in (("tol3",1e-3),("tol8",1e-8)):
        g=GaussianMixture(2,n_init=10,random_state=0,max_iter=1000,tol=tol).fit(E)
        out[tag]=(_acc(g.predict(E),t), float(g.score(E)), bool(g.converged_), int(g.n_iter_))
    cov={}
    for ct in ("full","diag","tied","spherical"):
        g=GaussianMixture(2,covariance_type=ct,n_init=10,random_state=0,
                          max_iter=1000,tol=1e-8).fit(E)
        cov[ct]=_acc(g.predict(E),t)
    return out,cov
_S, COVTYPE = _stripes()
KM_ACC      = _S["km"]
GMM_TOL3    = _S["tol3"]          # (acc, ll, converged_, n_iter) at sklearn's DEFAULT tol
GMM_TOL8    = _S["tol8"]
LL_GAP      = GMM_TOL8[1]-GMM_TOL3[1]

PALETTE = dict(blue="#2b6cb0", green="#2f855a", amber="#b7791f", red="#c53030",
               purple="#6b46c1", ink="#1a202c", muted="#718096",
               grid="#e2e8f0", fill="#ebf4ff")

def _selfcheck():
    assert abs(W1[0,0]-SLIDE_W11)<5e-5, W1[0,0]
    assert abs(W1[1,0]-SLIDE_D2[0])<5e-5 and abs(W1[1,1]-SLIDE_D2[1])<5e-4
    assert abs(S1[1]-SLIDE_D2[2])<5e-4
    assert abs(R1[1,0]-SLIDE_D2[3])<5e-4 and abs(R1[1,1]-SLIDE_D2[4])<5e-4
    assert abs(R1[0,0]-0.9999)<5e-5 and abs(R1[2,0]-1.0)<1e-6
    assert abs(LL1-SLIDE_LL)<0.02, LL1
    assert abs(N1[0]-SLIDE_N1)<5e-4, N1[0]
    assert abs(MU1[0][0]-4.49)<0.01 and abs(MU1[0][1]-2.00)<0.01
    assert abs(MU1[1][0]-3.99)<0.01 and abs(MU1[1][1]-4.99)<0.01
    assert abs(PI1[0]-0.67)<0.005 and abs(PI1[1]-0.33)<0.005
    # the "SD" column really is the variance
    for quoted, var, sd in SD_IS_VAR:
        assert abs(quoted-var) < abs(quoted-sd), (quoted,var,sd)
    assert abs(LL_ROUNDED+12.21)<0.01, LL_ROUNDED
    assert LL_IT2 > 0, LL_IT2                 # positive log-likelihood at iteration 2
    assert LL_IT2 > LL_IT1
    assert MIN_VAR_IT3 <= 0.0                 # variance hits zero at iteration 3
    assert FLOORS[0][1] > FLOORS[-1][1]
    assert abs(VAR2_IT2[0]-0.001)<0.001 and abs(VAR2_IT2[1]-0.001)<0.001, VAR2_IT2
    assert SOFT_LT90 > SOFT_LT60 > 0
    assert KM_ACC < 0.60, KM_ACC
    assert GMM_TOL8[0] > 0.99, GMM_TOL8
    assert GMM_TOL3[0] < 0.60, GMM_TOL3
    assert GMM_TOL3[2] is True                # and it REPORTS convergence
    assert LL_GAP > 0.5, LL_GAP
    assert COVTYPE["spherical"] < 0.60 and COVTYPE["full"] > 0.99
    assert COVTYPE["diag"] > 0.99 and COVTYPE["tied"] > 0.99
    print("M26 _d.py self-check OK")
    print("  iter-1 log-lik %.4f  (slide -12.16)"%LL1)
    print("  iter-2 params  mu1=(%.4f,%.4f) var1=(%.4f,%.5f) pi1=%.4f"
          %(MU1[0][0],MU1[0][1],VAR1[0][0],VAR1[0][1],PI1[0]))
    print("  iter-2 log-lik %+.4f  (POSITIVE)"%LL_IT2)
    print("  cluster-2 variance entering iter 2: (%.6f, %.6f)  -- slide says 0.001"%VAR2_IT2)
    print("  blows up at iteration %d; min variance %.3g"%(BLOWS_UP_AT,MIN_VAR_IT3))
    print("  floors:", [(f,round(l,3)) for f,l in FLOORS])
    print("  soft: %d of %d below 0.9 (%.1f%%), %d below 0.6 (%.1f%%)"
          %(SOFT_LT90,N_OVER,SOFT_PCT90,SOFT_LT60,SOFT_PCT60))
    print("  stripes: k-means %.3f | GMM tol=1e-3 %s | tol=1e-8 %s"
          %(KM_ACC,GMM_TOL3,GMM_TOL8))
    print("  covariance_type:", {k:round(v,3) for k,v in COVTYPE.items()})

if "PALETTE" not in dir(): _selfcheck()
