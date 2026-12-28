"""Reproducible illustration of the scalar cube-cover iteration (not proof data)."""
import datetime
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

plt.rcParams.update({
 'font.family':'DejaVu Sans','font.size':10,'axes.titlesize':11,
 'axes.labelsize':10,'axes.spines.top':False,'axes.spines.right':False,
 'pdf.fonttype':42,'ps.fonttype':42,'figure.dpi':130,
})
teal='#217d7b';navy='#28465c';gold='#bd7a3d';gray='#777777'
fig,axs=plt.subplots(1,2,figsize=(8.25,3.55),gridspec_kw={'wspace':0.34})
t=np.linspace(0,1,1001);r=np.sqrt(np.maximum(0,1-t*t));a=2**-.5
D=2*a+.065
ax=axs[0]
ax.fill_between(t,0,r,color='#dfeeea',alpha=.95)
ax.plot(t,r,color=teal,lw=2,label='boundary $M=r(P)$')
u=.79;v=D-u
ax.add_patch(Rectangle((0,0),u,v,fc='#d8a76a',alpha=.28,ec=gold,lw=1.5))
ax.plot([0,u,u],[v,v,0],color=gold,lw=1.8)
ax.plot([a],[a],'o',ms=4,color=navy)
ax.annotate('contact $(a,a)$',xy=(a,a),xytext=(.43,.88),fontsize=8,
 arrowprops={'arrowstyle':'-','color':gray,'lw':.7},ha='center')
ax.annotate('one cube',xy=(.34,.40),xytext=(.33,.4),fontsize=10,color='#805424',ha='center')
ax.set(xlim=(0,1.04),ylim=(0,1.04),xlabel='positive maximum $P$',ylabel='negative maximum $M$',title='(a) Boundary and one covering rectangle')
ax.set_aspect('equal')
ax.set_xticks([0,.5,1]);ax.set_yticks([0,.5,1])
ax=axs[1]
F=np.minimum(1,D-r)
base=np.minimum(1,2*a-r)
ax.plot(t,t,'--',lw=1,color=gray,label='diagonal')
ax.plot(t,base,color=navy,lw=1.4,label='critical map')
ax.plot(t,F,color=teal,lw=2,label='map with slack')
seq=[0.0]
while seq[-1]<1-1e-14:
 seq.append(min(1,D-np.sqrt(max(0,1-seq[-1]**2))))
for x,y in zip(seq,seq[1:]):
 ax.plot([x,x,y],[x,y,y],color=gold,lw=.8,alpha=.9)
ax.plot(a,a,'o',color=navy,ms=4)
ax.annotate('slow passage',xy=(a,a),xytext=(.36,.63),fontsize=8,
arrowprops={'arrowstyle':'->','color':gray,'lw':.7},ha='center')
ax.set(xlim=(0,1.04),ylim=(0,1.04),xlabel='$s$',ylabel='next level',title='(b) Greedy iteration around a contact')
ax.set_aspect('equal');ax.set_xticks([0,.5,1]);ax.set_yticks([0,.5,1])
ax.legend(loc='lower right',fontsize=8,frameon=False)
fig.subplots_adjust(left=.075,right=.97,bottom=.15,top=.88)
date=datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc)
fig.savefig('figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':date,'ModDate':date},bbox_inches='tight',pad_inches=.05)
fig.savefig('figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},bbox_inches='tight',pad_inches=.05)
plt.close(fig)
