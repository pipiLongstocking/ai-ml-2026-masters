from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(6.6,3.5)); ax.axis('off')
ax.set_xlim(0,10); ax.set_ylim(0,6)
def step(x,y,w,h,title,body,col):
    rbox(ax,x,y,w,h,title,col,fs=8)
    ax.text(x+w/2,y-0.12,body,ha='center',va='top',fontsize=7,
            color=PALETTE['ink'],linespacing=1.5)
step(0.1,5.6,2.9,0.5,'1  forward pass',
     r'$z=XW$,  $h=\sigma(z)$'+'\n'+r'$h=(0.549834,$'+'\n'+r'$0.475021, 0.524979)$',
     PALETTE['blue'])
step(3.5,5.6,2.9,0.5,r'2  batch average',
     r'$\hat\rho=\frac{1}{m}\sum h_i$'+'\n'+r'$=0.516611$'+'\n'+r'(target $\rho=0.2$)',
     PALETTE['purple'])
step(6.9,5.6,2.9,0.5,'3  the penalty',
     r'$KL=0.213238$'+'\n'+r'$\frac{dKL}{d\hat\rho}=+1.267845$'+'\n'+'positive: push down',
     PALETTE['amber'])
step(0.1,2.9,2.9,0.5,r'4  per-sample $\delta$',
     r'$\delta_i=\frac{\beta}{m}\frac{dKL}{d\hat\rho}h_i(1-h_i)$'+'\n'+
     r'multiplier $=0.211307$'+'\n'+r'$\delta=(.0523,.0527,.0527)$',
     PALETTE['green'])
step(3.5,2.9,2.9,0.5,'5  weight gradients',
     r'$\partial J/\partial w_j=\sum_i x_{ij}\delta_i$'+'\n'+
     r'$w_1:\ \delta_1+\delta_3=0.104997$'+'\n'+
     r'$w_2:\ \delta_2+\delta_3=0.105390$',
     PALETTE['red'])
step(6.9,2.9,2.9,0.5,'6  update  '+r'($\eta=0.1$)',
     r'$w_1:\ 0.2\to 0.189500$'+'\n'+r'$w_2:\ -0.1\to -0.110539$'+'\n'+
     r'$\hat\rho:\ 0.5166\to 0.5131$',
     PALETTE['ink'])
arrow(ax,(3.05,5.85),(3.45,5.85),PALETTE['muted'],1.3,'-|>')
arrow(ax,(6.45,5.85),(6.85,5.85),PALETTE['muted'],1.3,'-|>')
arrow(ax,(6.8,4.05),(3.2,4.05),PALETTE['muted'],1.3,'-|>')
ax.text(5.0,4.18,'then, with that gradient:',ha='center',va='bottom',
        fontsize=7,color=PALETTE['muted'],style='italic')
arrow(ax,(3.05,3.15),(3.45,3.15),PALETTE['muted'],1.3,'-|>')
arrow(ax,(6.45,3.15),(6.85,3.15),PALETTE['muted'],1.3,'-|>')
ax.text(5.0,0.55,'every figure above reproduces the slide exactly;\n'
        r'$\rho=0.2$,  $\beta=0.5$,  $\eta=0.1$,  $m=3$,  '
        r'$X=[[1,0],[0,1],[1,1]]$,  $W=(0.2,-0.1)$',
        ha='center',va='center',fontsize=7.5,color=PALETTE['muted'],
        linespacing=1.6)
save(fig,'f02_walkthrough')
