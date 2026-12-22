import numpy as np
from sklearn.ensemble import GradientBoostingRegressor
from sklearn.model_selection import train_test_split
from sklearn.datasets import make_friedman1
LRS=(1.0,0.5,0.2,0.1,0.05,0.02); REPS=15
best={lr:[] for lr in LRS}; need={lr:[] for lr in LRS}
fin={lr:[] for lr in LRS}; tr={lr:[] for lr in LRS}
for s in range(REPS):
    Xd,yd=make_friedman1(n_samples=1500,noise=4.0,random_state=s)
    Xtr,Xte,ytr,yte=train_test_split(Xd,yd,test_size=600,random_state=s+900)
    for lr in LRS:
        g=GradientBoostingRegressor(learning_rate=lr,n_estimators=600,
                                    max_depth=3,random_state=s).fit(Xtr,ytr)
        te=np.array([np.sqrt(((p-yte)**2).mean()) for p in g.staged_predict(Xte)])
        best[lr].append(te.min()); need[lr].append(int(te.argmin())+1)
        fin[lr].append(te[-1]); tr[lr].append(np.sqrt(((g.predict(Xtr)-ytr)**2).mean()))
print("Friedman-1, 900 train / 600 test, depth-3 trees, 600 rounds, %d PAIRED repeats"%REPS)
print()
print("  %-6s %16s %10s %16s %16s"%("lr","best test RMSE","at trees","train RMSE @600","test RMSE @600"))
print("  "+"-"*70)
for lr in LRS:
    b=np.array(best[lr]); n=np.array(need[lr]); f=np.array(fin[lr]); t=np.array(tr[lr])
    print("  %-6s %10.4f +-%.4f %10.0f %16.4f %16.4f"
          %(lr,b.mean(),2*b.std(ddof=1)/np.sqrt(REPS),n.mean(),t.mean(),f.mean()))
print()
ref=0.1
print("  paired differences in best test RMSE vs lr = %s (negative = better):"%ref)
for lr in LRS:
    if lr==ref: continue
    d=np.array(best[lr])-np.array(best[ref])
    m=d.mean(); se=2*d.std(ddof=1)/np.sqrt(REPS)
    v="BETTER" if -m>se else ("worse" if m>se else "no difference")
    print("    lr=%-6s %+.4f +- %.4f   %s"%(lr,m,se,v))
print()
print("  overfitting: how much the test RMSE DEGRADES from its best by round 600")
for lr in LRS:
    d=np.array(fin[lr])-np.array(best[lr])
    print("    lr=%-6s +%.4f +- %.4f"%(lr,d.mean(),2*d.std(ddof=1)/np.sqrt(REPS)))
