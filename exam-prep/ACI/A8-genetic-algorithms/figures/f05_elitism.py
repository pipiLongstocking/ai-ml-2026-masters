from _hdr import *
fig,(a1,a2)=plt.subplots(1,2,figsize=(10.2,4.0),
                         gridspec_kw={'width_ratios':[1.15,1]})
# left: one real run -- best fitness with and without elitism
import random
def na(q):
    n=len(q);c=0
    for i in range(n):
        for j in range(i+1,n):
            if q[i]!=q[j] and abs(q[i]-q[j])!=abs(i-j): c+=1
    return c
def trace(elit,seed,gens=90,n=8,k=20,pm=0.2):
    R=random.Random(seed)
    pop=[tuple(R.randrange(1,n+1) for _ in range(n)) for _ in range(k)]
    out=[]
    for g in range(gens):
        fit=[na(p) for p in pop]; out.append(max(fit))
        tot=sum(fit)
        if tot==0: break
        def pick():
            x=R.random()*tot;acc=0
            for p,f in zip(pop,fit):
                acc+=f
                if acc>=x: return p
            return pop[-1]
        nxt=[]
        if elit: nxt.append(pop[fit.index(max(fit))])
        while len(nxt)<k:
            a,b=pick(),pick(); pt=R.randrange(1,n)
            for c in (tuple(a[:pt])+tuple(b[pt:]), tuple(b[:pt])+tuple(a[pt:])):
                c=list(c)
                if R.random()<pm: c[R.randrange(n)]=R.randrange(1,n+1)
                nxt.append(tuple(c))
        pop=nxt[:k]
    while len(out)<gens: out.append(out[-1])
    return out
t0=trace(False,7); t1=trace(True,7)
a1.plot(t0,color=PALETTE['red'],lw=1.7,label="the slides' GA (no elitism)")
a1.plot(t1,color=PALETTE['green'],lw=2.0,label="with elitism")
a1.axhline(28,color=PALETTE['muted'],ls='--',lw=1.0)
a1.text(1,28.25,"goal  C(8,2) = 28",fontsize=7.8,color=PALETTE['muted'])
# mark a fall
drops=[i for i in range(1,len(t0)) if t0[i]<t0[i-1]]
if drops:
    d=drops[len(drops)//3]
    a1.annotate("the best individual\nis simply lost",
                xy=(d,t0[d]),xytext=(d+14,19.4),ha='left',
                fontsize=8.2,color=PALETTE['red'],weight='bold',
                arrowprops=dict(arrowstyle='->',color=PALETTE['red'],lw=1.2))
a1.set_xlabel("generation",fontsize=8.9)
a1.set_ylabel("best fitness in the population",fontsize=9)
a1.set_ylim(17,29.6)
a1.legend(fontsize=8.0,loc='lower right',frameon=False)
a1.set_title("One run, the same seed, one line of difference",
             fontsize=10.2,color=PALETTE['ink'],weight='bold')
a1.text(0.5,-0.25,"8-queens, k = 20, p = 0.2",transform=a1.transAxes,
        ha='center',fontsize=8.0,color=PALETTE['muted'],style='italic')
# right: the measured table as bars
labs=["plain\nk = 20","plain\nk = 50","elitism\nk = 20","elitism\nk = 50"]
vals=[7.7,27.0,29.0,50.0]
cols=[PALETTE['red'],PALETTE['red'],PALETTE['green'],PALETTE['green']]
a2.bar(range(4),vals,color=cols,width=0.62)
for i,v in enumerate(vals):
    a2.text(i,v+1.2,f"{v:.1f}%",ha='center',fontsize=9.2,
            color=cols[i],weight='bold')
a2.set_xticks(range(4)); a2.set_xticklabels(labs,fontsize=8.2)
a2.set_ylabel("8-queens solved  (%)",fontsize=9)
a2.set_ylim(0,60)
a2.set_title("Elitism is one line of code",
             fontsize=10.2,color=PALETTE['ink'],weight='bold')
a2.text(0.5,-0.25,"300 trials, 200-generation cap  ·  "
        "the plain GA loses its best in ~100% of runs",
        transform=a2.transAxes,ha='center',fontsize=8.0,
        color=PALETTE['muted'],style='italic')
save(fig,"f05_elitism")
