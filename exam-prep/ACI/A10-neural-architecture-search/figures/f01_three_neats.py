from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(7.4,3.3)); ax.set_xlim(0,100); ax.set_ylim(0,56); ax.axis('off')
P=PALETTE
ax.text(50,53.4,'each one fixes exactly one thing the previous one got wrong',
        fontsize=8.6,color=P['ink'],ha='center',weight='bold')
rows=[(37,'NEAT',P['muted'],'node = ONE NEURON',
       ['evolves topology AND weights'],'works only on small networks'),
      (20,'DeepNEAT',P['amber'],'node = ONE LAYER',
       ['evolves topology; weights come','from gradient descent'],
       'networks come out random and unstructured'),
      (3,'CoDeepNEAT',P['green'],'TWO populations',
       ['modules (micro-architecture) +','blueprints (macro-architecture)'],
       'reusable, structured blocks')]
for y,name,c,mid,desc,note in rows:
    rbox(ax,2,y,18,11,name,c,9.0,bold=True)
    rbox(ax,22,y,23,11,mid,P['ink'],7.2)
    for k,line in enumerate(desc):
        ax.text(48,y+8.0-k*3.9,line,fontsize=7.4,color=P['ink'],va='center')
    ax.text(48,y+0.9,note,fontsize=7.0,color=c,va='center',style='italic')
    if y>3:
        arrow(ax,(11,y-0.6),(11,y-5.4),P['muted'],1.4)
for y,t in [(34.0,'too shallow for deep networks'),(17.0,'too messy, no reuse')]:
    ax.text(17.0,y,t,fontsize=6.8,color=P['red'],va='center')
save(fig,'f01_three_neats')
