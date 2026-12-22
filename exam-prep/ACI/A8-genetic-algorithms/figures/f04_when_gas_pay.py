from _hdr import *
fig,ax=plt.subplots(figsize=(10.2,4.4))
ax.axis('off'); ax.set_xlim(0,100); ax.set_ylim(0,100)
# left: 4-queens
rbox(ax,3,62,44,32,"",PALETTE['red'],fs=8)
ax.text(25,90,"4-QUEENS",fontsize=10.4,ha='center',
        color=PALETTE['red'],weight='bold')
rows4=[("state space","256"),("solutions","2"),
       ("random sampling needs","128 guesses"),
       ("GA (k=4) evaluations","286"),("GA solved","85.0%")]
for i,(a,b) in enumerate(rows4):
    ax.text(6,83-i*4.6,a,fontsize=8.2,color=PALETTE['muted'])
    ax.text(44,83-i*4.6,b,fontsize=8.4,ha='right',
            color=PALETTE['ink'],weight='bold',family='monospace')
ax.text(25,54,"the GA is 2.2× MORE EXPENSIVE\nthan guessing at random",
        fontsize=9.4,ha='center',color=PALETTE['red'],weight='bold')
# right: 8-queens
rbox(ax,53,62,44,32,"",PALETTE['green'],fs=8)
ax.text(75,90,"8-QUEENS",fontsize=10.4,ha='center',
        color=PALETTE['green'],weight='bold')
rows8=[("state space","16,777,216"),("solutions","92"),
       ("random sampling needs","182,361 guesses"),
       ("GA (k=20) evaluations","1,638"),("GA solved","7.7%")]
for i,(a,b) in enumerate(rows8):
    ax.text(56,83-i*4.6,a,fontsize=8.2,color=PALETTE['muted'])
    ax.text(94,83-i*4.6,b,fontsize=8.4,ha='right',
            color=PALETTE['ink'],weight='bold',family='monospace')
ax.text(75,54,"the GA is 111× CHEAPER\nthan guessing at random",
        fontsize=9.4,ha='center',color=PALETTE['green'],weight='bold')
ax.text(50,40,"A GENETIC ALGORITHM PAYS FOR ITS MACHINERY ONLY WHEN THE "
        "SPACE IS TOO BIG TO SAMPLE.",
        fontsize=10.0,ha='center',color=PALETTE['ink'],weight='bold')
ax.text(50,31,"On 256 states, maintaining a population, spinning a roulette "
        "wheel and splicing chromosomes\nis more work than simply trying "
        "boards at random until one works.",
        fontsize=9.0,ha='center',color=PALETTE['muted'])
ax.text(50,16,"AND IT IS STILL NOT THE BEST TOOL HERE. On 8-queens: hill "
        "climbing with sideways moves 95.7%, local beam (k=8) 83.5%,\n"
        "stochastic beam 100%  \u2014  this GA 7.7%, or 29% once you add "
        "elitism.",
        fontsize=9.0,ha='center',color=PALETTE['amber'],weight='bold')
ax.text(50,4,"8-queens has a cheap, informative neighbour relation — "
        "exactly what the GA throws away.",
        fontsize=9.0,ha='center',color=PALETTE['muted'],style='italic')
ax.set_title("When is a genetic algorithm worth it?",
             fontsize=11.5,color=PALETTE['ink'],weight='bold',pad=4)
fig.tight_layout(); save(fig,"f04_when_gas_pay.png")
