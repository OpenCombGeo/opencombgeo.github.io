"""Reproduce the two panels of Figure 1 (illustration only)."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
P=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':10,'pdf.fonttype':42})
fig,(a,b)=plt.subplots(1,2,figsize=(7.1,2.4),gridspec_kw={'width_ratios':[1,1.35]})
c='#174f53';g='#3e4543'; amber='#ac6938'
a.add_patch(Circle((0,0),1,facecolor='#f6f7f3',edgecolor=g,lw=1.5))
for x,y,r,stroke,fill in [(-.5,0,.5,c,'#d7e8e4'),(.5,0,.5,c,'#d7e8e4'),(0,.72,.1,amber,'#f8e6d5')]:
    a.add_patch(Circle((x,y),r,facecolor=fill,edgecolor=stroke,lw=1.3))
a.text(-.5,0,r'$1/2$',ha='center',va='center',color=c)
a.text(.5,0,r'$1/2$',ha='center',va='center',color=c)
a.annotate(r'$1/10$',xy=(.085,.76),xytext=(.49,.94),fontsize=9,color=amber,ha='center',arrowprops=dict(arrowstyle='-',color=amber,lw=.8))
a.set_xlim(-1.1,1.1);a.set_ylim(-1.06,1.08);a.set_aspect('equal');a.axis('off')
z=np.linspace(0,1,700)
f=z*z+2*np.maximum(0,1-z/np.sqrt(2))**2+np.maximum(0,1-9*z/np.sqrt(2))**2
b.plot(z,f,color=c,lw=1.8,zorder=3)
b.axhline(1,color=g,lw=.9,ls='--');b.axvline(np.sqrt(2)/9,color=amber,lw=1.1,ls=':')
b.plot(1/np.sqrt(2),1,'o',color=c,ms=4.5)
b.set(xlim=(0,1),ylim=(.79,3.15),ylabel=r'$\Phi(z)$',xlabel=r'$z$',xticks=[0,1/np.sqrt(2),1],yticks=[1,2,3])
b.set_xticklabels(['0',r'$1/\sqrt{2}$','1'])
b.spines[['top','right']].set_visible(False);b.tick_params(length=3,color=g)
fig.subplots_adjust(left=.025,right=.98,bottom=.22,top=.96,wspace=.31)
fig.savefig(P/'figure-1.pdf',metadata={'Title':'An inactive ball in the limiting profile','CreationDate':None,'ModDate':None})
fig.savefig(P/'figure-1.png',dpi=190)
