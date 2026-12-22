from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
fig,(a1,a2)=plt.subplots(1,2,figsize=(8.6,3.5))
ks=np.arange(0,9)
terms=0.2*1.8**ks
a1.bar(ks,terms,color=PALETTE['red'],alpha=0.85)
a1.set_yscale('log')
a1.set_xlabel("$k$  (number of nonterminating left steps)")
a1.set_ylabel("contribution to  $E_b[(\\rho G)^2]$")
a1.set_title("each term is $0.2(1.8)^k$ — ratio $1.8>1$",fontsize=10)
a1.set_ylim(0.1,160)
for k in [0,4]:
    a1.text(k,terms[k]*1.4,f"{terms[k]:.3g}",ha='center',fontsize=8.5,color=PALETTE['ink'])
a1.text(8,terms[8]*1.4,f"{terms[8]:.3g}",ha='right',fontsize=8.5,color=PALETTE['ink'])
a1.text(2.4,70,"the sum DIVERGES",ha='center',fontsize=11,color=PALETTE['red'],
        fontweight='bold')
rng=np.random.default_rng(7)
for trial,col in zip(range(3),[PALETTE['blue'],PALETTE['green'],PALETTE['purple']]):
    est=[];num=0.0
    for n in range(1,3001):
        k=0
        while True:
            if rng.random()<0.5:                 # b picks left
                if rng.random()<0.1: g=1.0; rho=2.0**(k+1); break
                k+=1
            else: g=0.0; rho=0.0; break          # b picks right -> pi(right)=0
        num+=rho*g; est.append(num/n)
    a2.plot(range(1,3001),est,lw=1.2,color=col,alpha=0.85)
a2.axhline(1.0,color=PALETTE['ink'],lw=1.6,ls='--')
a2.text(3050,1.0,"$v_\\pi(s)=1$",fontsize=9.5,color=PALETTE['ink'],va='center')
a2.set_xscale('log'); a2.set_xlabel("episodes (log scale)")
a2.set_ylabel("ordinary IS estimate")
a2.set_title("three independent runs — none settles",fontsize=10)
a2.set_xlim(1,3000)
save(fig,"f05_variance")
