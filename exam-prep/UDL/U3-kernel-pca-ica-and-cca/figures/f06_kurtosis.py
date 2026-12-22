from _hdr import *
use_house_style()
import matplotlib.pyplot as plt, numpy as np
fig,(a1,a2)=plt.subplots(1,2,figsize=(8.8,3.6))
x=np.linspace(-4.2,4.2,700)
def norm(z): return np.exp(-z**2/2)/np.sqrt(2*np.pi)
lap=np.exp(-np.abs(x)*np.sqrt(2))/np.sqrt(2)
uni=np.where(np.abs(x)<=np.sqrt(3),1/(2*np.sqrt(3)),0)
a1.plot(x,norm(x),lw=2.6,color=PALETTE['ink'],label="Gaussian  $\\kappa=0$")
a1.plot(x,lap,lw=2.4,color=PALETTE['red'],label="Laplace  $\\kappa=+3$")
a1.plot(x,uni,lw=2.4,color=PALETTE['green'],label="uniform  $\\kappa=-1.2$")
a1.legend(frameon=False,fontsize=9)
a1.set_xlabel("$x$ (all at unit variance)"); a1.set_ylabel("density")
a1.set_title("same variance, different shapes",fontsize=10)
a1.annotate("heavy tails + sharp peak",(0.0,lap[np.argmin(abs(x))]),
            xytext=(42,-6),textcoords="offset points",fontsize=8.5,
            color=PALETTE['red'],ha='left',
            arrowprops=dict(arrowstyle='->',color=PALETTE['red'],lw=1.1))
a1.annotate("no tails at all",(np.sqrt(3),1/(2*np.sqrt(3))),
            xytext=(30,-34),textcoords="offset points",fontsize=8.5,
            color=PALETTE['green'],
            arrowprops=dict(arrowstyle='->',color=PALETTE['green'],lw=1.1))
names=["uniform","Gaussian","Laplace","exponential"]
vals=[-1.2,0.0,3.0,6.0]
meas=[-1.1994,0.0013,2.9421,5.7652]
cols=[PALETTE['green'],PALETTE['ink'],PALETTE['red'],PALETTE['purple']]
ypos=np.arange(len(names))
a2.barh(ypos,vals,color=cols,height=0.55)
a2.axvline(0,lw=1.6,color=PALETTE['muted'])
for i,(v,m) in enumerate(zip(vals,meas)):
    a2.text(v+(0.25 if v>=0 else -0.25),i,f"{v:+.1f}",va='center',
            ha='left' if v>=0 else 'right',fontsize=9.5,color=PALETTE['ink'])
a2.set_yticks(ypos); a2.set_yticklabels(names)
a2.set_xlabel("excess kurtosis $\\kappa$")
a2.set_xlim(-2.9,8.4); a2.set_ylim(-0.95,3.95)
a2.set_title("the distance from Gaussian ICA exploits",fontsize=10)
a2.text(-1.55,-0.80,"sub-Gaussian",fontsize=8.5,color=PALETTE['green'],
        ha='center',fontweight='bold')
a2.text(4.4,-0.80,"super-Gaussian",fontsize=8.5,color=PALETTE['red'],
        ha='center',fontweight='bold')
a2.annotate("$\\kappa=0$: ICA cannot see it",(0.0,1.0),xytext=(40,-30),
            textcoords="offset points",fontsize=8.5,color=PALETTE['red'],
            fontweight='bold',
            arrowprops=dict(arrowstyle='->',color=PALETTE['red'],lw=1.1))
save(fig,"f06_kurtosis")
