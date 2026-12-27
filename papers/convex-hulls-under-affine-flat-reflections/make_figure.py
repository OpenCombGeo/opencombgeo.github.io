from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'serif','font.size':10,'mathtext.fontset':'stix','axes.unicode_minus':False,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.4),gridspec_kw={'width_ratios':[1.15,1]})
ink='#213846';teal='#176c6d';violet='#925d3d'
a=axs[0]
poly=[(0,-.79),(.85,-.39),(1.04,.04),(.56,.55),(0,.79),(-.78,.44),(-1.04,-.23)]
a.add_patch(Polygon(poly,closed=True,facecolor='#e4efee',edgecolor=teal,linewidth=1.6))
for z,la in [(-.79,r'$a+E$'),(0,r'$m+E$'),(.79,r'$b+E$')]:
 a.plot([-1.30,1.19],[z,z],color='#a4adb1',lw=0.9,ls='--' if z else ':')
 a.text(1.24,z,la,ha='left',va='center',color=ink)
a.plot([0,0],[-.79,.79],color=ink,lw=1.3,zorder=3)
for z,name in [(-.79,'a'),(0,'m'),(.79,'b')]:
 a.plot(0,z,'o',ms=3.8,color=ink)
 if name=='a': xy=(-.12,z-.13)
 elif name=='b': xy=(-.12,z+.14)
 else: xy=(.16,z+.13)
 a.text(*xy,'$'+name+'$',ha='center',va='center',color=ink)
a.annotate('',xy=(-1.27,.55),xytext=(-1.27,.14),arrowprops={'arrowstyle':'->','color':ink,'lw':1.2})
a.text(-1.42,.34,'$u$',color=ink);a.text(-.58,.04,'$K$',fontsize=13,color=teal)
a.set(xlim=(-1.56,1.75),ylim=(-1.04,1.07)); a.set_title('Endpoint reflections',fontsize=11,pad=3)
b=axs[1];t=np.linspace(0,2*np.pi,601);l=1.37;h=.66;b.fill(l*np.cos(t),h*np.sin(t),color='#d9edec',alpha=.77)
b.plot(l*np.cos(t),h*np.sin(t),color=teal,lw=1.6);b.plot(h*np.cos(t),l*np.sin(t),color=violet,ls=(0,(4,2)),lw=1.6)
b.plot([-1.12,1.12],[-1.12,1.12],color='#8c969c',lw=.8,ls=':')
b.plot(0,0,'.',color=ink,ms=3);b.text(1.33,-.43,'$C$',color=teal,fontsize=12);b.text(.39,1.13,'$R_E C$',color=violet,fontsize=12);b.text(.99,.78,'$E$',color=ink,fontsize=10)
b.set(xlim=(-1.52,1.59),ylim=(-1.48,1.48)); b.set_title('Transverse projections',fontsize=11,pad=3)
for ax in axs: ax.set_aspect('equal',adjustable='box');ax.axis('off')
fig.subplots_adjust(left=.018,right=.99,bottom=.035,top=.88,wspace=.10)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05);fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
