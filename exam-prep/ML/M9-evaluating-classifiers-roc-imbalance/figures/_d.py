S={'low':   {'T1':[50,50,1,99],   'T2':[99,1,10,90],   'T3':[99,1,1,99]},
   'medium':{'T1':[50,50,10,990], 'T2':[99,1,100,900], 'T3':[99,1,10,990]},
   'high':  {'T1':[50,50,100,9900],'T2':[99,1,1000,9000],'T3':[99,1,100,9900]}}
def met(tp,fn,fp,tn):
    n=tp+fn+fp+tn
    acc=(tp+tn)/n
    prec=tp/(tp+fp) if tp+fp else 0.0
    rec=tp/(tp+fn) if tp+fn else 0.0
    f1=2*prec*rec/(prec+rec) if prec+rec else 0.0
    fpr=fp/(fp+tn) if fp+tn else 0.0
    return dict(acc=acc,prec=prec,rec=rec,f1=f1,tpr=rec,fpr=fpr,n=n)
ROWS=[(0.95,1),(0.93,1),(0.87,0),(0.85,0),(0.85,0),(0.85,1),(0.76,0),(0.53,1),(0.43,0),(0.25,1)]
def roc(rows):
    P=sum(c for _,c in rows); N=len(rows)-P
    pts=[(0.0,0.0)]; tab=[]
    for t in sorted({s for s,_ in rows}, reverse=True):
        tp=sum(1 for s,c in rows if s>=t and c==1)
        fp=sum(1 for s,c in rows if s>=t and c==0)
        tab.append((t,tp,fp,N-fp,P-tp,tp/P,fp/N))
        pts.append((fp/N,tp/P))
    pts.append((1.0,1.0)); pts=sorted(set(pts))
    auc=sum((pts[i+1][0]-pts[i][0])*(pts[i+1][1]+pts[i][1])/2 for i in range(len(pts)-1))
    return pts,tab,auc
