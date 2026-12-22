from _hdr import *
use_house_style()
import numpy as np
N=41;cy=cx=N//2;c=2
TRUE=np.zeros((N,N),bool)
for y in range(N):
    for x in range(N):
        if y<cy or (y==cy and x<cx): TRUE[y,x]=True
def single(L):
    r=np.zeros((N,N),bool); r[cy,cx]=True
    for layer in range(L):
        first=(layer==L-1); new=np.zeros((N,N),bool)
        for (y,x) in zip(*np.nonzero(r)):
            for di in range(-c,1):
                for dj in range(-c,c+1):
                    if di==0 and dj>0: continue
                    if first and di==0 and dj==0: continue
                    yy,xx=y+di,x+dj
                    if 0<=yy<N and 0<=xx<N: new[yy,xx]=True
        r=new
    return r
def two(L):
    r=np.zeros((N,N),bool)
    for x in range(max(cx-L*c,0),cx): r[cy,x]=True
    for y in range(max(cy-L*c,0),cy):
        for x in range(max(cx-L*c,0),min(cx+L*c+1,N)): r[y,x]=True
    return r
fig,ax=plt.subplots(1,3,figsize=(6.9,2.6))
W=9
def panel(a,r,title,col):
    ys,xs=np.nonzero(r)
    box=np.zeros((N,N),bool)
    box[ys.min():ys.max()+1, xs.min():xs.max()+1]=True
    img=np.zeros((W+1,2*W+1,3))
    for yy in range(W+1):
        for xx in range(2*W+1):
            y=cy-W+yy; x=cx-W+xx
            if (y,x)==(cy,cx): img[yy,xx]=[0.70,0.16,0.22]
            elif not TRUE[y,x]: img[yy,xx]=[1,1,1]
            elif r[y,x]: img[yy,xx]=[0.17,0.35,0.63]
            elif box[y,x]: img[yy,xx]=[0.95,0.80,0.30]
            else: img[yy,xx]=[0.90,0.92,0.95]
    a.imshow(img,interpolation='nearest')
    a.add_patch(plt.Rectangle((max(xs.min()-cx+W,0)-.5,
                               max(ys.min()-cy+W,0)-.5),
                 min(xs.max(),cx+W)-max(xs.min(),cx-W)+1,
                 min(ys.max(),cy)-max(ys.min(),cy-W)+1,
                 fill=False,edgecolor='#555',lw=0.9,ls=':'))
    a.set_xticks([]);a.set_yticks([])
    a.set_title(title,fontsize=8.5,color=col)
panel(ax[0],single(4),'single stack, 4 layers',PALETTE['ink'])
panel(ax[1],single(6),'single stack, 6 layers',PALETTE['red'])
panel(ax[2],two(6),'two streams, 6 layers',PALETTE['green'])
for a,t in zip(ax,['12 blind','30 blind','0 blind']):
    a.set_xlabel(t,fontsize=8,color=PALETTE['muted'])
L=np.arange(1,11)
fig.text(0.5,0.035,'blue = seen   amber = BLIND SPOT (causal, inside the receptive field, unseen)\n'
         'pale grey = causal but outside the receptive field   red = the pixel predicted   white = the future',
         ha='center',fontsize=7,color=PALETTE['muted'])
fig.suptitle('The blind spot grows as $L(L-1)$ and never closes — '
             'until the two streams close it',
             fontsize=8.5,color=PALETTE['ink'],y=0.99)
fig.subplots_adjust(top=0.80,bottom=0.20,wspace=0.18)
save(fig,'f04_blindspot')
