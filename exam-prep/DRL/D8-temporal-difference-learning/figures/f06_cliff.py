from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
fig,(a1,a2)=plt.subplots(1,2,figsize=(8.8,3.5),gridspec_kw={'width_ratios':[1.15,1]})
R,C=4,12
a1.set_xlim(-0.5,C-0.5); a1.set_ylim(-0.9,R+0.6); a1.set_aspect('equal'); a1.axis('off')
for r in range(R):
    for c in range(C):
        cliff=(r==0 and 0<c<C-1)
        a1.add_patch(Rectangle((c-0.5,r-0.5),1,1,
            fc=(PALETTE['red'] if cliff else PALETTE['fill']),alpha=0.8 if cliff else 0.55,
            ec='white',lw=1.2))
a1.text(5.5,-0.72,"THE CLIFF:  fall in, go back to S, $-100$",ha='center',va='center',fontsize=9.5,color=PALETTE['red'],
        fontweight='bold')
a1.text(0,0,"S",ha='center',va='center',fontsize=11,color=PALETTE['ink'],fontweight='bold')
a1.text(C-1,0,"G",ha='center',va='center',fontsize=11,color=PALETTE['green'],fontweight='bold')
a1.plot(range(C),[1]*C,'-',color=PALETTE['amber'],lw=2.4)
a1.plot([0,0],[0,1],'-',color=PALETTE['amber'],lw=2.4)
a1.plot([C-1,C-1],[1,0],'-',color=PALETTE['amber'],lw=2.4)
a1.plot(range(C),[3]*C,'-',color=PALETTE['blue'],lw=2.4)
a1.plot([0,0],[0,3],'-',color=PALETTE['blue'],lw=2.4)
a1.plot([C-1,C-1],[3,0],'-',color=PALETTE['blue'],lw=2.4)
a1.text(C/2,1.28,"Q-learning: the optimal path",ha='center',fontsize=9,color=PALETTE['amber'])
a1.text(C/2,3.30,"Sarsa: the safe path",ha='center',fontsize=9,color=PALETTE['blue'])
a1.text(C/2-0.5,4.35,"same experience, two different routes",ha='center',
        fontsize=10,color=PALETTE['ink'],fontweight='bold')
def run(method,eps=0.1,al=0.5,n=500,seed=0):
    rng=np.random.default_rng(seed)
    Q=np.zeros((R,C,4)); rews=[]
    mv=[(1,0),(-1,0),(0,1),(0,-1)]
    for ep in range(n):
        r,c=0,0; tot=0
        def pick(r,c):
            if rng.random()<eps: return rng.integers(4)
            return int(np.argmax(Q[r,c]))
        a=pick(r,c)
        for _ in range(400):
            dr,dc=mv[a]
            nr,nc=min(max(r+dr,0),R-1),min(max(c+dc,0),C-1)
            if nr==0 and 0<nc<C-1: rew=-100; nr,nc=0,0
            elif nr==0 and nc==C-1: rew=-1
            else: rew=-1
            tot+=rew
            done=(nr==0 and nc==C-1)
            na=pick(nr,nc)
            if method=='sarsa': tgt=rew+(0 if done else Q[nr,nc,na])
            else: tgt=rew+(0 if done else Q[nr,nc].max())
            Q[r,c,a]+=al*(tgt-Q[r,c,a])
            r,c,a=nr,nc,na
            if done: break
        rews.append(tot)
    return rews
for m,c,l in [('sarsa',PALETTE['blue'],'Sarsa'),('q',PALETTE['amber'],'Q-learning')]:
    runs=np.array([run(m,seed=s) for s in range(12)])
    mn=runs.mean(axis=0)
    sm=np.convolve(mn,np.ones(20)/20,mode='valid')
    a2.plot(sm,color=c,lw=1.9,label=l)
a2.set_ylim(-120,0); a2.set_xlabel("episodes"); a2.set_ylabel("reward per episode")
a2.legend(frameon=False,fontsize=9.5,loc='lower right')
a2.set_title("$\\epsilon=0.1$ throughout, 12 runs averaged",fontsize=10)
save(fig,"f06_cliff")
