from _hdr import *
use_house_style()
fig,ax=plt.subplots(1,2,figsize=(6.8,2.9))
a=ax[0]; a.axis('off'); a.set_xlim(0,10); a.set_ylim(0,6)
a.set_title('TRAINING: fully parallel',fontsize=9,color=PALETTE['green'])
for i in range(4):
    y=4.5-i*1.05
    rbox(a,0.3,y,3.3,0.52,'prefix known',PALETTE['blue'],fs=7)
    arrow(a,(3.8,y+0.26),(4.6,y+0.26),PALETTE['muted'],1.1,'-|>')
    rbox(a,4.8,y,4.9,0.52,r'$\log p(x_%d\mid x_{<%d})$'%(i+1,i+1),
         PALETTE['green'],fs=7.5)
a.text(5.0,0.52,'all D conditionals evaluated AT ONCE —\n'
       'the true prefix is already in hand',
       ha='center',va='top',fontsize=7.5,color=PALETTE['muted'],linespacing=1.6)
b=ax[1]; b.axis('off'); b.set_xlim(0,10); b.set_ylim(0,6)
b.set_title('SAMPLING: strictly sequential',fontsize=9,color=PALETTE['red'])
for i in range(4):
    y=4.5-i*1.05
    rbox(b,0.5,y,2.7,0.52,'pass %d'%(i+1),PALETTE['amber'],fs=7.5)
    arrow(b,(3.4,y+0.26),(4.3,y+0.26),PALETTE['muted'],1.1,'-|>')
    rbox(b,4.5,y,3.4,0.52,r'draw $x_%d$'%(i+1),PALETTE['red'],fs=7.5)
    if i<3:
        b.annotate('',xy=(1.85,y-1.05+0.56),xytext=(6.2,y-0.02),
                   arrowprops=dict(arrowstyle='-|>',color=PALETTE['red'],lw=1.2,
                                   connectionstyle='arc3,rad=0.30'))
b.text(5.0,0.52,r'D passes, one after another —'+'\n'
       r'$x_j$ is an INPUT to pass $j{+}1$',
       ha='center',va='top',fontsize=7.5,color=PALETTE['muted'],linespacing=1.6)
fig.suptitle('11 minutes for 16 images of $32\\times32\\times3$ — '
             '49,152 sequential passes at 13 ms each',
             fontsize=8.5,color=PALETTE['ink'],y=1.00)
fig.subplots_adjust(top=0.72,wspace=0.12)
save(fig,'f06_sampling_cost')
