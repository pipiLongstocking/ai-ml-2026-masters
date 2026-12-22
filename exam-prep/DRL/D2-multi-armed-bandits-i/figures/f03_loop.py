exec(open("_hdr.py").read())
fig,ax=plt.subplots(figsize=(8.6,4.4)); ax.set_xlim(0,10); ax.set_ylim(0,9); ax.axis("off")
P=PALETTE
ax.text(5,8.6,"One turn of the loop — and note step 4",ha="center",
        fontsize=12,color=P['ink'],weight='bold')
S=[("1. hold estimates\n$Q_t(a)$ for every arm",P['blue'],1.0,5.9),
   ("2. pick one arm\nby some rule",P['purple'],5.8,5.9),
   ("3. observe ONE reward\n$R_t$ for that arm",P['green'],5.8,2.9),
   ("4. update ONLY\nthat arm's estimate",P['amber'],1.0,2.9)]
for t,c,x,y in S: rbox(ax,x,y,3.2,1.9,t,c,fs=10)
arrow(ax,(4.3,6.85),(5.7,6.85),P['muted'],1.8,'-|>')
arrow(ax,(7.4,5.8),(7.4,4.9),P['muted'],1.8,'-|>')
arrow(ax,(5.7,3.85),(4.3,3.85),P['muted'],1.8,'-|>')
arrow(ax,(2.6,4.9),(2.6,5.8),P['muted'],1.8,'-|>')
ax.text(5,1.9,"The other $k-1$ arms learn NOTHING this turn.",ha="center",
        fontsize=11,color=P['red'],weight='bold')
ax.text(5,1.15,"That single fact is what makes a bandit hard. Information arrives\n"
        "one arm at a time, and only for arms you were willing to pull.",
        ha="center",fontsize=10,color=P['muted'])
save(fig,"f03_loop.png")
