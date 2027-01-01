"""Orthogonal center and radius steps, in oblique projection."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
plt.rcParams.update({'mathtext.fontset':'stix','font.family':'DejaVu Sans','pdf.fonttype':42})
fig=plt.figure(figsize=(7.1,2.1))
ax=fig.add_axes([0,0,1,1]);ax.set(xlim=(0,7.1),ylim=(0,2.1));ax.axis('off')
navy='#163556';teal='#017970';rust='#b34b21';grey='#8d9cb0'
def edge(p,q,color,lw=1.6,ls='-'):
    ax.plot(*zip(p,q),c=color,lw=lw,ls=ls,solid_capstyle='round')
def label(x,y,t,col=navy):
    ax.text(x,y,'$'+t+'$',ha='center',va='center',color=col,fontsize=15,bbox={'facecolor':'white','edgecolor':'none','pad':.25})
x=(.8,1.64);a=(.8,.4);b=(5.18,.4);y=(6.42,1.04)
edge(x,a,teal,2.7);edge(b,y,rust,2.7);edge(a,b,grey,1.9,'--');edge(x,y,navy,2.1)
for p,col in ((x,teal),(a,grey),(b,grey),(y,rust)):
    ax.scatter(*p,s=50,c=col,ec='white',lw=.8,zorder=4)
label(.79,1.885,r'x\in X_i',teal);label(6.39,1.385,r'y\in X_j',rust)
label(.78,.16,'z_i');label(5.18,.16,'z_j')
label(.39,1,'RS_i',teal);label(6.22,.47,'RS_j',rust)
label(3,.4,r'\sqrt{\Delta_{ij}}');label(3.57,1.35,'L+D_{ij}')
for ext in ('pdf','png'):
    fig.savefig(Path(__file__).with_name('figure-1.'+ext),dpi=300,metadata={'CreationDate':None,'ModDate':None} if ext=='pdf' else {})
