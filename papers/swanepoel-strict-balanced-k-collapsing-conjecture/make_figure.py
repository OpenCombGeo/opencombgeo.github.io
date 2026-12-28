"""Reproduce the schematic coefficient perturbation figure."""
from pathlib import Path
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Ellipse, FancyArrowPatch
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(10.2,2.95),gridspec_kw={'width_ratios':[1.15,1]})
ax=axs[0];ax.set_title('Coefficient exchange',weight='bold',pad=6)
ax.set_xlim(0,6);ax.set_ylim(-.35,3.8);ax.axis('off')
ax.add_patch(FancyBboxPatch((.6,.65),3.65,2.65,boxstyle='round,pad=.09,rounding_size=.13',facecolor='#e8f0f7',edgecolor='#4b6986',lw=1.4))
ax.text(2.42,3.0,r'face of $\Delta(m,k)$ with $a_i=1$',ha='center',color='#385974')
a=(2.42,1.8);b=(1.03,1.8);c=(3.81,1.8)
ax.plot([b[0],c[0]],[1.8,1.8],color='#42628a',lw=2)
for u in [a,b,c]:ax.plot(*u,'o',color='#42628a',ms=6)
ax.text(a[0],2.08,r'$a$',ha='center')
ax.text(b[0],1.45,r'$a-\varepsilon(e_j-e_l)$',ha='center',fontsize=9)
ax.text(c[0],1.02,r'$a+\varepsilon(e_j-e_l)$',ha='center',fontsize=9)
ax.text(2.42,.22,'both perturbed coefficients feasible',ha='center',color='#385974')
ax.annotate(r'$T$',xy=(5.94,1.8),xytext=(4.48,1.8),arrowprops={'arrowstyle':'->','lw':1.5,'color':'#53636a'},ha='left',va='bottom',fontsize=13)
ax=axs[1];ax.set_title('Image at an extreme point',weight='bold',pad=6);ax.set_xlim(-2.8,2.8);ax.set_ylim(-1.65,1.9);ax.axis('off')
ax.add_patch(Ellipse((0,-.08),4.4,2.7,facecolor='#e8f2e8',edgecolor='#4d7b57',lw=1.5))
ax.text(0,-.75,r'$B$',ha='center',color='#456a4d',fontsize=14)
ax.plot(0,1.27,'o',color='#42628a',ms=7);ax.text(0,1.54,r'$x_i=T(a)$',ha='center')
ax.text(0,.66,r'$T(a-\varepsilon(e_j-e_l))$',ha='center',fontsize=9)
ax.text(0,.28,r'$=T(a+\varepsilon(e_j-e_l))$',ha='center',fontsize=9)
ax.text(0,-1.62,'extremality forces the two images to coincide',ha='center',fontsize=9,color='#456a4d')
fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.08,wspace=.02)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc),'Creator':'OpenCombGeo','Producer':'Matplotlib'})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
