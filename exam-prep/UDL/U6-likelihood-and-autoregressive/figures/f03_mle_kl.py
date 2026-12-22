from _hdr import *
use_house_style()
import numpy as np
mu=np.linspace(0.2,0.8,200)
# the measured family: Gaussian with sigma fixed at the MLE value
sig=0.2228
rng=np.random.default_rng(0)
# reproduce the same training sample used in the text
def truepdf(x):
    return 0.6*np.exp(-0.5*((x-0.3)/0.08)**2)/(0.08*np.sqrt(2*np.pi)) + \
           0.4*np.exp(-0.5*((x-0.7)/0.12)**2)/(0.12*np.sqrt(2*np.pi))
out=[]
while len(out)<200:
    x=rng.random(600); u=rng.random(600)*3.6
    out+=list(x[u<truepdf(x)])
tr=np.array(out[:200])
ll=np.array([(-0.5*np.log(2*np.pi*sig*sig)-0.5*((tr-m)/sig)**2).mean() for m in mu])
fig,ax=plt.subplots(1,2,figsize=(6.6,2.7))
a=ax[0]
a.plot(mu,ll,color=PALETTE['blue'],lw=2)
a.axvline(tr.mean(),color=PALETTE['red'],lw=1.2,ls=':')
a.plot([tr.mean()],[ll.max()],'o',color=PALETTE['red'],ms=6)
a.set_title('maximise this',fontsize=9)
a.set_ylabel(r'average $\log p_\theta(x)$',fontsize=8)
a.set_xlabel(r'$\mu$',fontsize=8); a.tick_params(labelsize=7)
a.annotate('MAXIMUM',xy=(tr.mean()+0.02,ll.max()-0.12),fontsize=7.5,
           color=PALETTE['red'])
b=ax[1]
b.plot(mu,-ll,color=PALETTE['green'],lw=2)
b.axvline(tr.mean(),color=PALETTE['red'],lw=1.2,ls=':')
b.plot([tr.mean()],[-ll.max()],'o',color=PALETTE['red'],ms=6)
b.set_title('or minimise this',fontsize=9)
b.set_ylabel(r'$\mathrm{KL}(\hat p_{\mathrm{data}}\,\|\,p_\theta)$ + const',fontsize=8)
b.set_xlabel(r'$\mu$',fontsize=8); b.tick_params(labelsize=7)
b.annotate('MINIMUM',xy=(tr.mean()+0.02,-ll.max()+0.12),fontsize=7.5,
           color=PALETTE['red'])
fig.suptitle(r'$\mathrm{KL}(q\|p)=\mathbb{E}_q[\log q]-\mathbb{E}_q[\log p]$,'
             r' and the first term does not depend on $\theta$',
             fontsize=8.5,color=PALETTE['ink'],y=1.00)
fig.subplots_adjust(top=0.74,wspace=0.42)
save(fig,'f03_mle_kl')
