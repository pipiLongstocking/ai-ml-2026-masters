exec(open("_hdr.py").read())
fig,ax=plt.subplots(figsize=(8.8,5.0)); ax.set_xlim(0,10); ax.set_ylim(0,10); ax.axis("off")
P=PALETTE
ax.text(5,9.6,"From a sum to an update, in five steps",ha="center",
        fontsize=12.5,color=P['ink'],weight='bold')
L=[(r"$Q_{n+1} = \dfrac{1}{n}\sum_{i=1}^{n} R_i$","the average of all $n$ rewards",P['blue']),
   (r"$= \dfrac{1}{n}\left(R_n + \sum_{i=1}^{n-1} R_i\right)$","separate the newest reward",P['blue']),
   (r"$= \dfrac{1}{n}\left(R_n + (n-1)\dfrac{1}{n-1}\sum_{i=1}^{n-1} R_i\right)$",
    "write the old sum through its average",P['purple']),
   (r"$= \dfrac{1}{n}\left(R_n + (n-1)Q_n\right)$","that average IS $Q_n$",P['purple']),
   (r"$= \dfrac{1}{n}\left(R_n + nQ_n - Q_n\right)$","expand",P['amber']),
   (r"$= Q_n + \dfrac{1}{n}\left[R_n - Q_n\right]$","old estimate plus a correction",P['green'])]
for k,(eq,note,c) in enumerate(L):
    y=8.5-k*1.32
    ax.text(0.45,y,eq,fontsize=13,color=c,va='center')
    ax.text(6.1,y,note,fontsize=9.5,color=P['muted'],va='center',style='italic')
    if k<len(L)-1:
        ax.plot([0.25,0.25],[y-0.25,y-1.05],color=P['grid'],lw=1.2)
ax.add_patch(FancyBboxPatch((0.25,0.15),9.3,1.0,boxstyle="round,pad=0.07",
        fc=P['fill'],ec=P['green'],lw=1.7))
ax.text(4.9,0.65,"The learner no longer stores the rewards — only $Q_n$ and $n$.",
        ha="center",fontsize=11,color=P['green'],weight='bold')
save(fig,"f02_derivation.png")
