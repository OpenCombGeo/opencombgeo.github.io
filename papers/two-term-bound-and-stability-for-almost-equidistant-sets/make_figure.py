from pathlib import Path
from datetime import datetime, timezone
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(6.3,2.1));fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
ink='#263b3b'; tea='#1f6664'; gri='#65746e'
centers=[.7,2.42,4.14,5.86];top=(3.28,1.9);left=(1.42,.15);right=(3.85,.15)
for x in centers: ax.plot([top[0],x],[top[1],1.22],color=gri,lw=.95,zorder=1)
for j in [0,1]: ax.plot([left[0],centers[j]],[left[1],.76],color=tea,lw=1.55)
for j in [1,2]: ax.plot([right[0],centers[j]],[right[1],.76],color=tea,lw=1.55)
for x,txt,n in zip(centers,['$B$ only','Both','$C$ only','Neither'],[4,2,4,12]):
 a=FancyBboxPatch((x-.59,.79),1.18,.40,boxstyle='round,pad=.035,rounding_size=.055',lw=.8,edgecolor=gri,facecolor='#f4f7f5',zorder=3);ax.add_patch(a)
 ax.text(x,1.07,txt,ha='center',va='center',color=ink,fontsize=9,zorder=4)
 ax.text(x,.90,f'{n} vertices',ha='center',va='center',color=ink,fontsize=8,zorder=4)
for xy,lab in [(top,'$v$'),(left,'$B$'),(right,'$C$')]:
 ax.scatter([xy[0]],[xy[1]],s=33,color=ink,zorder=4);ax.text(xy[0]+.14,xy[1]+.01,lab,ha='left',va='center',fontsize=12,color=ink)
ax.set_xlim(0,6.53);ax.set_ylim(-.03,2.09);ax.axis('off')
meta={'Title':'A marked Higman–Sims neighborhood and two intersecting blocks','Author':'Alexander Tolmachev'}
fig.savefig(p/'figure-1.pdf',metadata=dict(meta,CreationDate=datetime(2026,12,27,tzinfo=timezone.utc)))
fig.savefig(p/'figure-1.png',dpi=180,metadata=meta)
