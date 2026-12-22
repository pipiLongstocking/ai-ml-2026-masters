from _hdr import *
def nonatt(q):
    n=len(q);g=0
    for i in range(n):
        for j in range(i+1,n):
            if q[i]!=q[j] and abs(q[i]-q[j])!=abs(i-j): g+=1
    return g
POP=[(1,4,2,2),(2,1,3,4),(1,4,3,2),(2,1,4,1)]
NAMES=['B1','B2','B3','B4']
KIDS=[(2,4,2,2),(1,1,4,1),(1,4,3,2),(1,4,2,2)]
MUT =[(2,4,1,2),(1,3,4,1),(1,4,2,2),(1,4,2,3)]
fits=[nonatt(p) for p in POP]; tot=sum(fits)

fig,ax=plt.subplots(figsize=(10.2,5.0))
ax.axis('off'); ax.set_xlim(0,100); ax.set_ylim(0,100)
def col(x,y,title,items,c,showfit=True,marks=None):
    ax.text(x+9,y+5,title,fontsize=8.8,ha='center',color=c,weight='bold')
    for i,it in enumerate(items):
        yy=y-i*9
        ax.add_patch(FancyBboxPatch((x,yy-5.4),18,7.0,
            boxstyle="round,pad=0.25,rounding_size=1.0",
            linewidth=1.1,edgecolor=c,facecolor='white'))
        txt=" ".join(str(v) for v in it)
        ax.text(x+6.6,yy-2.6,txt,fontsize=8.4,ha='center',
                color=PALETTE['ink'],family='monospace')
        if showfit:
            f=nonatt(it)
            fc=PALETTE['green'] if f>=5 else (PALETTE['red'] if f<=2
                                              else PALETTE['amber'])
            ax.text(x+15.4,yy-2.6,str(f),fontsize=8.6,ha='center',
                    color=fc,weight='bold')
        if marks and marks[i]:
            ax.text(x-0.8,yy-2.6,marks[i],fontsize=7.4,ha='right',
                    color=PALETTE['muted'],weight='bold')
col(4,86,"population",POP,PALETTE['blue'],
    marks=[f"{n}\n{100*f/tot:.0f}%" for n,f in zip(NAMES,fits)])
col(32,86,"after crossover",KIDS,PALETTE['purple'])
col(58,86,"after mutation",MUT,PALETTE['amber'])
# crossover is NOT a per-row map: name the pairs instead
for rows,lab in (((0,1),"\u27e8B4,B1\u27e9"),((2,3),"\u27e8B1,B3\u27e9")):
    ytop=86-rows[0]*9-0.2; ybot=86-rows[1]*9-5.2
    ax.plot([27.0,28.2,28.2,27.0],[ytop,ytop,ybot,ybot],
            color=PALETTE['muted'],lw=1.1)
    arrow(ax,(28.2,(ytop+ybot)/2),(31,(ytop+ybot)/2),PALETTE['muted'],lw=1.1)
    ax.text(25.4,(ytop+ybot)/2+1.4,lab,fontsize=7.4,ha='center',
            color=PALETTE['muted'],weight='bold')
    ax.text(25.4,(ytop+ybot)/2-2.4,"cut @"+("1" if rows[0]==0 else "2"),
            fontsize=6.8,ha='center',color=PALETTE['muted'])
# mutation IS a per-row map
for i in range(4):
    y0=86-i*9-2.6
    arrow(ax,(50.5,y0),(57,y0),PALETTE['grid'],lw=1.0)
# the three means
means=[sum(nonatt(p) for p in g)/4 for g in (POP,KIDS,MUT)]
bests=[max(nonatt(p) for p in g) for g in (POP,KIDS,MUT)]
ax.text(84,91,"best / mean",fontsize=8.8,ha='center',
        color=PALETTE['ink'],weight='bold')
for i,(b,m) in enumerate(zip(bests,means)):
    ax.text(84,79-i*11,f"{b}  /  {m:.2f}",fontsize=11,ha='center',
            color=PALETTE['ink'],weight='bold',family='monospace')
    ax.text(84,74-i*11,["population","after crossover","after mutation"][i],
            fontsize=7.6,ha='center',color=PALETTE['muted'])
ax.text(50,46,"CROSSOVER MADE THE POPULATION WORSE  (mean 3.25 → 2.75).  "
        "MUTATION RESCUED IT  (→ 3.75, best 5).",
        fontsize=9.6,ha='center',color=PALETTE['red'],weight='bold')
ax.text(50,37,"The slides do not point this out, and it is the most useful "
        "thing in the example: a generation\nis not guaranteed to improve. "
        "Only the trend over many generations is.",
        fontsize=9.0,ha='center',color=PALETTE['muted'])
ax.text(50,22,"Notice too that child 3 = [1 4 3 2] IS B3 and child 4 = "
        "[1 4 2 2] IS B1, unchanged.\nB1 and B3 agree on 3 of their 4 genes, "
        "so cutting after position 2 just swapped the parents back.",
        fontsize=9.0,ha='center',color=PALETTE['ink'])
ax.text(50,7,"Crossover can only recombine what is already in the population. "
        "That is what mutation is for.",
        fontsize=9.4,ha='center',color=PALETTE['amber'],weight='bold')
ax.set_title("One full generation of the slides' 4-queens example "
             "(fitness = non-attacking pairs, threshold 6)",
             fontsize=10.8,color=PALETTE['ink'],weight='bold',pad=4)
fig.tight_layout(); save(fig,"f02_slide_generation.png")
