from _hdr import *
use_house_style()
import numpy as np
rs=np.random.default_rng(0)
D,H=5,8
order=np.arange(1,D+1); m1=rs.integers(1,D,size=H)
M1=(m1[:,None]>=order[None,:]).astype(float)
M2=(order[:,None]> m1[None,:]).astype(float)
W1=rs.normal(size=(H,D)); W2=rs.normal(size=(D,H))
J=(W2*M2)@(W1*M1)
fig,ax=plt.subplots(1,3,figsize=(6.9,2.5))
def grid(a,M,xl,yl,title,xt,yt):
    a.imshow(M,cmap='Blues',vmin=0,vmax=1.4,aspect='auto')
    for i in range(M.shape[0]):
        for j in range(M.shape[1]):
            a.text(j,i,'1' if M[i,j] else '0',ha='center',va='center',
                   fontsize=6.5,color='white' if M[i,j] else PALETTE['muted'])
    a.set_xticks(range(M.shape[1])); a.set_yticks(range(M.shape[0]))
    a.set_xticklabels(xt,fontsize=6); a.set_yticklabels(yt,fontsize=6)
    a.set_xlabel(xl,fontsize=7.5); a.set_ylabel(yl,fontsize=7.5)
    a.set_title(title,fontsize=8,color=PALETTE['ink'])
grid(ax[0],M1,'input $x_j$','hidden unit, by degree $m(k)$',
     r'$M^1_{kj}=\mathbb{1}[m(k)\geq j]$',
     [str(v) for v in order],[str(v) for v in m1])
grid(ax[1],M2,'hidden unit, by degree $m(k)$','output $\\hat{x}_i$',
     r'$M^2_{ik}=\mathbb{1}[i> m(k)]$',
     [str(v) for v in m1],[str(v) for v in order])
a=ax[2]
im=a.imshow(np.abs(J),cmap='Reds',aspect='auto')
for i in range(D):
    for j in range(D):
        a.text(j,i,'%.1f'%abs(J[i,j]),ha='center',va='center',fontsize=6,
               color='white' if abs(J[i,j])>1.4 else PALETTE['muted'])
a.set_xticks(range(D)); a.set_yticks(range(D))
a.set_xticklabels(range(1,D+1),fontsize=6); a.set_yticklabels(range(1,D+1),fontsize=6)
a.set_xlabel('input $x_j$',fontsize=7.5); a.set_ylabel('output $\\hat{x}_i$',fontsize=7.5)
a.set_title(r'$|\partial\hat{x}_i/\partial x_j|$: strictly lower triangular',
            fontsize=8,color=PALETTE['red'])
fig.subplots_adjust(wspace=0.52,top=0.80,bottom=0.20)
fig.suptitle('MADE: multiply the weights by a 0/1 mask, and one forward pass '
             'gives every conditional',fontsize=8.5,color=PALETTE['ink'],y=0.99)
save(fig,'f01_made_masks')
