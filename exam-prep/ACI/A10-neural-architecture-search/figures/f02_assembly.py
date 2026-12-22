from _hdr import *
use_house_style()
fig,ax=plt.subplots(figsize=(7.4,3.8)); ax.set_xlim(0,100); ax.set_ylim(0,58); ax.axis('off')
P=PALETTE
ax.text(16,55,'BLUEPRINT (genotype)',fontsize=8.0,color=P['blue'],ha='center',weight='bold')
ax.text(16,51.4,'nodes are module SPECIES IDs',fontsize=6.8,color=P['muted'],ha='center')
bn=[(16,42,'node 1\nspecies A'),(16,29,'node 2\nspecies B'),(16,16,'node 3\nspecies A')]
for x,y,t in bn:
    rbox(ax,x-8,y-4.5,16,9,t,P['blue'],7.0)
arrow(ax,(16,37.3),(16,33.7),P['blue'],1.2); arrow(ax,(16,24.3),(16,20.7),P['blue'],1.2)
ax.text(16,8.2,'node 3 REUSES species A',fontsize=6.8,color=P['green'],ha='center',
        weight='bold')
ax.text(50,55,'MODULE POPULATION',fontsize=8.0,color=P['amber'],ha='center',weight='bold')
ax.text(50,51.4,'each a small sub-network',fontsize=6.8,color=P['muted'],ha='center')
rbox(ax,38,37,24,11,'species A\nConv 3x3 + ReLU + Pool',P['amber'],6.8)
rbox(ax,38,22,24,11,'species B\nConv 5x5 + ReLU',P['amber'],6.8)
arrow(ax,(37.6,44),(24.4,43.4),P['amber'],1.1,style='->')
arrow(ax,(37.6,39.0),(24.4,16.6),P['amber'],1.1,style='->')
arrow(ax,(37.6,27.5),(24.4,29.4),P['amber'],1.1,style='->')
ax.text(85,55,'PHENOTYPE',fontsize=8.0,color=P['green'],ha='center',weight='bold')
ax.text(85,51.4,'the network that is TRAINED',fontsize=6.8,color=P['muted'],ha='center')
ph=[(46.5,'Conv 3x3+ReLU+Pool'),(37.0,'Conv 5x5+ReLU'),(27.5,'Conv 3x3+ReLU+Pool'),
    (18.0,'Dense + Softmax')]
for y,t in ph:
    rbox(ax,70,y-3.6,30,7.2,t,P['green'] if y>20 else P['ink'],6.6)
    if y>20: arrow(ax,(85,y-3.9),(85,y-5.6),P['green'],1.0)
arrow(ax,(62.6,33),(69.4,33),P['ink'],1.6,style='->')
ax.text(66,36.4,'assemble',fontsize=6.6,color=P['ink'],ha='center')
ax.text(85,10.6,'fitness = validation accuracy',fontsize=7.0,color=P['ink'],ha='center')
rbox(ax,66,2.0,38,6.4,'that fitness goes BACK to the blueprint AND to\nEVERY module that took part',
     P['red'],6.6)
save(fig,'f02_assembly')
