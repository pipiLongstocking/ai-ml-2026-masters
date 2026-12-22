exec(open("/Users/raviteja/Documents/MTech/sem-1-2/_exam-prep/NLP/N5-neural-networks-units-xor/figures/_hdr.py").read())
fig, axes = plt.subplots(1, 2, figsize=(7.4, 3.1))
XOR = {(0,0):0,(0,1):1,(1,0):1,(1,1):0}
H   = {(0,0):(0,0),(0,1):(1,0),(1,0):(1,0),(1,1):(2,1)}
# left: input space
ax = axes[0]
for (a,b),v in XOR.items():
    col = PALETTE['green'] if v else PALETTE['red']
    ax.scatter([a],[b],s=200,c=col,zorder=4,edgecolors="white",linewidths=1.7)
    ax.text(a+0.09,b+0.09,f"({a},{b})",fontsize=8.5,color=col)
for (m,c) in [(-1,0.5),(-1,1.5),(1,0.2)]:
    xs=np.linspace(-0.45,1.45,10); ax.plot(xs,m*xs+c,color=PALETTE['red'],lw=1.2,ls=":",alpha=.5)
ax.set_title("input space  x", fontsize=11, color=PALETTE['ink'], fontweight="bold")
ax.text(0.5,-0.42,"not linearly separable",ha="center",fontsize=9.5,
        color=PALETTE['red'],fontweight="bold",transform=ax.transData)
ax.set_xlim(-0.5,1.6); ax.set_ylim(-0.6,1.6); ax.grid(alpha=.25)
ax.set_xlabel("x$_1$"); ax.set_ylabel("x$_2$")
# right: hidden space
ax = axes[1]
seen={}
for k,v in XOR.items():
    h=H[k]; seen.setdefault(h,[]).append(k)
for h,ks in seen.items():
    v=XOR[ks[0]]; col=PALETTE['green'] if v else PALETTE['red']
    ax.scatter([h[0]],[h[1]],s=260 if len(ks)>1 else 200,c=col,zorder=4,
               edgecolors="white",linewidths=1.7)
    lbl=" = ".join(f"({a},{b})" for a,b in ks)
    ax.text(h[0]+0.10,h[1]+0.12,lbl,fontsize=8.5,color=col)
xs=np.linspace(-0.4,2.4,10)
ax.plot(xs,0.5*xs-0.15,color=PALETTE['ink'],lw=2.1,ls="--")
ax.set_title("hidden space  h", fontsize=11, color=PALETTE['ink'], fontweight="bold")
ax.text(1.0,-0.52,"one line is enough",ha="center",fontsize=9.5,
        color=PALETTE['green'],fontweight="bold",transform=ax.transData)
ax.set_xlim(-0.4,2.5); ax.set_ylim(-0.7,1.6); ax.grid(alpha=.25)
ax.set_xlabel("h$_1$"); ax.set_ylabel("h$_2$")
fig.tight_layout(); save(fig,"f06_hidden_space.png")
