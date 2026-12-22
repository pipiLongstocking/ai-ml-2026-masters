from _hdr import *
use_house_style()
import numpy as np
fig,ax=plt.subplots(1,2,figsize=(6.9,2.7))
a=ax[0]
v=np.arange(256)
rs=np.random.default_rng(2)
sm=np.exp(-0.5*((v-110)/9.0)**2)+0.55*np.exp(-0.5*((v-150)/14.0)**2)
sm=sm/sm.sum()+rs.random(256)*0.00035
sm/=sm.sum()
a.bar(v,sm,width=1.0,color=PALETTE['muted'],alpha=0.75)
# a logistic's SD is s*pi/sqrt(3), so match s to the Gaussian sigma
mu=[110,150]; s=[9.0*np.sqrt(3)/np.pi, 14.0*np.sqrt(3)/np.pi]
w=[9.0/(9.0+0.55*14.0), 0.55*14.0/(9.0+0.55*14.0)]
mix=np.zeros(256)
for m_,s_,w_ in zip(mu,s,w):
    cdf=lambda x: 1/(1+np.exp(-(x-m_)/s_))
    mix += w_*(cdf(v+0.5)-cdf(v-0.5))
a.plot(v,mix,color=PALETTE['red'],lw=2)
a.set_xlim(60,210); a.set_xlabel('pixel value (0-255)',fontsize=8)
a.set_ylabel('probability',fontsize=8); a.tick_params(labelsize=7)
a.set_title('256 free numbers vs 6',fontsize=8.5,color=PALETTE['ink'])
a.annotate('256-way softmax\n(256 unrelated labels)',xy=(127,0.0272),
           fontsize=7,color=PALETTE['muted'],va='top')
a.annotate('mixture of 2 logistics\n(6 numbers)',xy=(127,0.0222),
           fontsize=7,color=PALETTE['red'],va='top')
b=ax[1]; b.axis('off'); b.set_xlim(0,10); b.set_ylim(0,10)
b.text(0,9.6,'Parameters per channel',fontsize=8.5,color=PALETTE['ink'],
       weight='bold')
rows=[('256-way softmax','256',PALETTE['muted']),
      ('mixture of 5 logistics','15',PALETTE['green']),
      ('mixture of 10 logistics','30',PALETTE['green'])]
for i,(n,p,col) in enumerate(rows):
    y=8.2-i*1.0
    b.text(0.1,y,n,fontsize=8,color=PALETTE['muted'])
    b.text(6.4,y,p,fontsize=10,color=col,weight='bold')
b.text(0,4.9,'A softmax must LEARN that 127 and 128\n'
       'are similar — it sees 256 unrelated labels.\n\n'
       'A logistic knows it by construction: the\n'
       'likelihood of a value is a difference of\n'
       'two sigmoids,\n'
       r'  $\sigma\!\left(\frac{v^{+}-\mu}{s}\right)-\sigma\!\left(\frac{v^{-}-\mu}{s}\right)$',
       fontsize=7.5,color=PALETTE['ink'],va='top',linespacing=1.65)
save(fig,'f06_logistics')
