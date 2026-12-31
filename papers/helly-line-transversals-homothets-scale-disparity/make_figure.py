"""Draw an illustrative exact-parameter disk lower-bound construction."""
from pathlib import Path
from datetime import datetime, timezone
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Arc
import numpy as np
R=12.0
rho=(R+1+math.sqrt((R+1)**2+8))/2
delta=2*math.asin(1/rho)
a=math.asin(math.sqrt(1/rho+1/rho**2))
m=math.ceil(2*a/delta)
angles=np.linspace(-a,a,m)
fig,(ax,aw)=plt.subplots(1,2,figsize=(8,3.8),layout='constrained',gridspec_kw={'width_ratios':[1.1,1]})
ax.add_patch(Circle((0,0),R,facecolor='#e4f0ed',edgecolor='#347c72',linewidth=1.5))
for j,t in enumerate(angles):
 c=(rho*math.cos(t),rho*math.sin(t));ax.add_patch(Circle(c,1,facecolor='#f8e6c6',edgecolor='#a47934',linewidth=1.3));ax.text(*c,str(j+1),ha='center',va='center',fontsize=8,color='#755522')
ax.plot([0,R],[0,0],ls='--',color='#567a78',lw=.8);ax.annotate('$R$',xy=(5,0),xytext=(4,1),fontsize=10,color='#285b55');ax.scatter([0],[0],s=7,c='#285b55');ax.set(xlim=(-R-1,rho+2),ylim=(-R-1,R+1),aspect='equal');ax.axis('off');ax.set_title('Disk configuration',fontsize=11)
for j,t in enumerate(angles):
 y=j+1;aw.plot([t-delta,t+delta],[y,y],color='#a47934',lw=3,solid_capstyle='butt');aw.scatter([t],[y],c='#285b55',s=15,zorder=3)
aw.axvline(-a,ls='--',color='#347c72',lw=.8);aw.axvline(a,ls='--',color='#347c72',lw=.8);aw.set_xticks([-a,0,a],['$-a$','$0$','$a$']);aw.set_yticks(range(1,m+1));aw.set_ylim(.4,m+.6);aw.set_xlim(-a-delta-.03,a+delta+.03);aw.set_xlabel('Projective normal angle',fontsize=10);aw.set_title('Forbidden normal intervals',fontsize=11);aw.spines[['left','right','top']].set_visible(False);aw.tick_params(axis='y',length=0);fig.savefig(Path(__file__).with_name('figure-1.pdf'),metadata={'CreationDate':datetime(2026,12,31,tzinfo=timezone.utc),'ModDate':datetime(2026,12,31,tzinfo=timezone.utc)});fig.savefig(Path(__file__).with_name('figure-1.png'),dpi=180)
