from _hdr import *
use_house_style()
import numpy as np
k=5;c=k//2
A=np.ones((k,k));B=np.ones((k,k))
for i in range(k):
    for j in range(k):
        if i>c or (i==c and j>c): A[i,j]=B[i,j]=0
A[c,c]=0
fig,ax=plt.subplots(1,3,figsize=(6.9,2.5))
def show(a,M,title,sub,hl=None):
    a.imshow(M,cmap='Blues',vmin=0,vmax=1.5)
    for i in range(k):
        for j in range(k):
            txt='1' if M[i,j] else '0'
            col='white' if M[i,j] else PALETTE['muted']
            if hl and (i,j)==hl:
                col=PALETTE['red']; txt='0'
            a.text(j,i,txt,ha='center',va='center',fontsize=9,color=col,
                   weight='bold' if hl and (i,j)==hl else 'normal')
    if hl:
        a.add_patch(plt.Rectangle((hl[1]-.5,hl[0]-.5),1,1,fill=False,
                    edgecolor=PALETTE['red'],lw=2))
    a.set_xticks([]);a.set_yticks([])
    a.set_title(title,fontsize=9,color=PALETTE['ink'])
    a.set_xlabel(sub,fontsize=7.5,color=PALETTE['muted'])
show(ax[0],B,'mask B','every layer after the first')
show(ax[1],A,'mask A','the FIRST layer only',(c,c))
a=ax[2];a.axis('off');a.set_xlim(0,10);a.set_ylim(0,10)
a.text(0,9.3,'Why two masks?',fontsize=9,color=PALETTE['ink'],weight='bold')
a.text(0,7.9,'In the first layer the centre tap sits\n'
       'directly on $x_i$ — the pixel being\n'
       'predicted. Letting it through would\n'
       'let the model read the answer.',fontsize=7.5,
       color=PALETTE['red'],va='top',linespacing=1.6)
a.text(0,4.3,'After the first layer the centre\n'
       'carries only information about\n'
       'EARLIER pixels, so mask B may\n'
       'keep it.',fontsize=7.5,color=PALETTE['green'],va='top',linespacing=1.6)
a.text(0,0.6,'Same idea as MADE\'s strict  $i > m(k)$.',fontsize=7.5,
       color=PALETTE['ink'])
fig.subplots_adjust(wspace=0.3,top=0.84,bottom=0.12)
save(fig,'f03_masks_ab')
