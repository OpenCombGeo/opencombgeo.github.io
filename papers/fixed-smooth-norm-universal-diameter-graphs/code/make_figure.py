"""Reproduce the schematic of the analytic lift of an acute triangle."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
from datetime import datetime, timezone

out = Path(__file__).resolve().parents[1]
P=np.column_stack((np.cos([np.pi/2,7*np.pi/6,11*np.pi/6]),np.sin([np.pi/2,7*np.pi/6,11*np.pi/6])))
S=np.array([[0.,-1.],[1.,0.]])
colors=['#197f85','#c77729','#684998']
def curve(i,t):
    t=np.asarray(t)
    return np.column_stack(((1-t[:,None]**2)*P[i]+t[:,None]*(S@P[i]),t))
plt.rcParams.update({'font.size':10,'mathtext.fontset':'stix','axes.titlesize':11,'font.family':'DejaVu Sans'})
fig=plt.figure(figsize=(7.1,3.0),facecolor='white')
ax=fig.add_subplot(1,2,1)
ax.plot(*np.vstack((P,P[0])).T,color='#9da6ac',lw=1.2,ls='--')
for i,p in enumerate(P):
    ax.scatter(*p,s=50,color=colors[i],zorder=3)
    v=p/np.linalg.norm(p)
    ax.text(*(p+0.15*v),rf'$p_{{{i+1}}}$',ha='center',va='center',color=colors[i],fontsize=13)
ax.scatter(0,0,s=15,color='#888888')
ax.text(.07,-.04,'$0$',fontsize=10,color='#888888')
ax.set(xlim=(-1.28,1.28),ylim=(-.87,1.31),aspect='equal',title='Acute set in the plane')
ax.axis('off')
ax=fig.add_subplot(1,2,2,projection='3d',computed_zorder=False)
t=np.linspace(-.24,.24,121)
P0=np.vstack((P,P[0]))
ax.plot(P0[:,0],P0[:,1],np.zeros(4),color='#a5adb3',lw=1.0,ls='--',zorder=1)
for i in range(3):
    C=curve(i,t)
    ax.plot(*C.T,color=colors[i],lw=3,zorder=3)
    ax.scatter(*curve(i,[0]).T,s=27,depthshade=False,color=colors[i],zorder=4)
    q=curve(i,[.24])[0]
    ax.text(q[0]*1.08,q[1]*1.08,q[2]+.025,rf'$\gamma_{{{i+1}}}$',color=colors[i],fontsize=12,zorder=5)
# One illustrative cross-arc pair, not intended as a Euclidean diameter.
x=curve(0,[.11])[0]; y=curve(2,[-.14])[0]
ax.plot(*np.vstack((x,y)).T,color='#333333',lw=1.4,ls=':',zorder=2)
ax.scatter(*np.vstack((x,y)).T,color='#333333',s=17,depthshade=False,zorder=4)
ax.set(xlim=(-1.05,1.05),ylim=(-1.05,1.05),zlim=(-.34,.34),title='Analytic arcs in one extra dimension')
ax.set_box_aspect((1,1,.6))
ax.view_init(elev=34,azim=-91)
ax.set_axis_off()
fig.subplots_adjust(left=.025,right=.97,bottom=.01,top=.88,wspace=.07)
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':datetime(2026,12,27,tzinfo=timezone.utc),'ModDate':datetime(2026,12,27,tzinfo=timezone.utc)})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
