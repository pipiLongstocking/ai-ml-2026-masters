import numpy as np
from sklearn.ensemble import RandomForestClassifier, BaggingClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.datasets import make_classification
from sklearn.model_selection import train_test_split
REPS=25
def build(seed,n_inf,n_feat):
    Xd,yd=make_classification(n_samples=2400,n_features=n_feat,n_informative=n_inf,
        n_redundant=0,n_repeated=0,n_clusters_per_class=2,flip_y=0.03,
        class_sep=1.1,random_state=seed)
    return train_test_split(Xd,yd,test_size=800,random_state=seed+500)
def paired(d):
    d=np.array(d); m=d.mean(); se=d.std(ddof=1)/np.sqrt(len(d))
    return m,2*se
def sweep(n_inf,n_feat,label,mfs):
    print("="*76); print(label); print("="*76)
    print("  %d features, %d informative, 100 unpruned trees, %d PAIRED repeats"%(n_feat,n_inf,REPS))
    print()
    per={mf:[] for mf in mfs}; tr={mf:[] for mf in mfs}; co={mf:[] for mf in mfs}
    for s in range(REPS):
        Xtr,Xte,ytr,yte=build(s,n_inf,n_feat)
        for mf in mfs:
            f=RandomForestClassifier(n_estimators=100,max_features=mf,
                                     random_state=s,n_jobs=1).fit(Xtr,ytr)
            P=np.array([t.predict(Xte) for t in f.estimators_])
            tr[mf].append((P==yte).mean(axis=1).mean())
            per[mf].append(f.score(Xte,yte))
            E=(P!=yte).astype(float); cs=[]
            for i in range(24):
                for j in range(i+1,24):
                    if E[i].std()>0 and E[j].std()>0: cs.append(np.corrcoef(E[i],E[j])[0,1])
            co[mf].append(np.mean(cs))
    base=mfs[0]
    print("  %-9s %16s %16s %10s %22s"%("max_feat","mean TREE acc","FOREST acc","tree corr","paired diff vs all"))
    print("  "+"-"*78)
    for mf in mfs:
        d=np.array(per[mf])-np.array(per[base])
        m,se=paired(d)
        verd="" if mf==base else ("  BETTER" if m>se else ("  worse" if -m>se else "  = (ns)"))
        print("  %-9s %16.4f %16.4f %10.4f %12s%+.4f\u00b1%.4f%s"
              %(mf,np.mean(tr[mf]),np.mean(per[mf]),np.mean(co[mf]),"",m,se,verd))
    return per,tr,co
sweep(8,30,"A. Eight informative of thirty",[30,15,8,5,3,2,1])
print()
sweep(2,40,"B. Two informative of forty",[40,20,10,6,3,2,1])
print()
print("="*76); print("C. PAIRED: tree vs bagging vs forest"); print("="*76)
for n_inf,n_feat,nm in [(8,30,"8 informative of 30"),(2,40,"2 informative of 40")]:
    one,bag,rf=[],[],[]
    for s in range(REPS):
        Xtr,Xte,ytr,yte=build(s,n_inf,n_feat)
        one.append(DecisionTreeClassifier(random_state=s).fit(Xtr,ytr).score(Xte,yte))
        bag.append(BaggingClassifier(DecisionTreeClassifier(random_state=s),
                   n_estimators=100,random_state=s).fit(Xtr,ytr).score(Xte,yte))
        rf.append(RandomForestClassifier(n_estimators=100,max_features="sqrt",
                   random_state=s).fit(Xtr,ytr).score(Xte,yte))
    one,bag,rf=map(np.array,(one,bag,rf))
    print("  %s"%nm)
    print("    one tree %.4f   bagging %.4f   forest %.4f"%(one.mean(),bag.mean(),rf.mean()))
    for a,b,na,nb in [(bag,one,"bagging","one tree"),(rf,bag,"forest","bagging"),(rf,one,"forest","one tree")]:
        m,se=paired(a-b)
        print("    %-8s - %-9s %+0.4f \u00b1 %.4f   %s"%(na,nb,m,se,
              "SIGNIFICANT" if abs(m)>se else "not significant"))
    print()
