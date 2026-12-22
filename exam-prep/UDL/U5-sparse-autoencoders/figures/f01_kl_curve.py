from _hdr import *
use_house_style()
import numpy as np
rho=0.2
r=np.linspace(0.005,0.995,800)
kl=rho*np.log(rho/r)+(1-rho)*np.log((1-rho)/(1-r))
dkl=-rho/r+(1-rho)/(1-r)
sq=(r-rho)**2; dsq=2*(r-rho)
fig,ax=plt.subplots(1,2,figsize=(6.6,2.7))
a=ax[0]
a.plot(r,kl,color=PALETTE['blue'],lw=2,label=r'$KL(\rho\,\|\,\hat\rho)$')
a.plot(r,sq,color=PALETTE['muted'],lw=1.6,ls='--',label=r'$(\hat\rho-\rho)^2$')
a.axvline(rho,color=PALETTE['red'],lw=1.2,ls=':')
a.annotate(r'$\rho=0.2$',xy=(rho+0.03,1.9),color=PALETTE['red'],fontsize=8,ha='left')
a.set_ylim(0,3.4); a.set_xlim(0,1)
a.set_xlabel(r'measured average activation  $\hat\rho$',fontsize=8)
a.set_ylabel('penalty',fontsize=8); a.legend(fontsize=7,frameon=False,loc='upper center')
a.set_title('the penalty',fontsize=9)
a.tick_params(labelsize=7)
b=ax[1]
b.plot(r,dkl,color=PALETTE['blue'],lw=2,label=r'$dKL/d\hat\rho$')
b.plot(r,dsq,color=PALETTE['muted'],lw=1.6,ls='--',label='squared')
b.axhline(0,color=PALETTE['grid'],lw=.8)
b.axvline(rho,color=PALETTE['red'],lw=1.2,ls=':')
b.set_ylim(-22,22); b.set_xlim(0,1)
b.set_xlabel(r'$\hat\rho$',fontsize=8); b.set_ylabel('gradient',fontsize=8)
b.legend(fontsize=7,frameon=False,loc='upper left')
b.set_title('its gradient',fontsize=9); b.tick_params(labelsize=7)
b.annotate('too quiet:\npush UP',xy=(0.045,-16),fontsize=7,
           color=PALETTE['green'],ha='left')
b.annotate('too loud:\npush DOWN',xy=(0.47,11),fontsize=7,
           color=PALETTE['amber'],ha='left')
fig.suptitle('KL has a minimum AT the target and diverges at both ends',
             fontsize=9,color=PALETTE['ink'],y=1.00)
fig.subplots_adjust(top=0.78)
save(fig,'f01_kl_curve')
