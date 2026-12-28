"""Reproduce the two Klein disks in Figure 1 (no numerical proof dependency)."""
import math
from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Polygon
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
colors=['#268d86','#b8c5cb','#b8c5cb','#b8c5cb']
axes2=np.array([[1.,0.],[-1.,0.],[0.,1.],[0.,-1.]])
normals=np.column_stack([np.ones(4)/2,axes2])/math.sqrt(.75)
# Lorentz boost taking the observer to the Klein coordinate (1/2,0).
gamma=1/math.sqrt(.75)
new=normals.copy()
new[:,0]=gamma*(normals[:,0]-.5*normals[:,1])
new[:,1]=gamma*(normals[:,1]-.5*normals[:,0])
fig,axs=plt.subplots(1,2,figsize=(7.1,3.55))
def draw(ax,N,point,label):
    ax.set_aspect('equal'); ax.set_xlim(-1.11,1.11); ax.set_ylim(-1.10,1.10); ax.axis('off')
    for i,(s,*v) in enumerate(N):
        a=np.array(v)/np.linalg.norm(v); h=s/np.linalg.norm(v)
        ang=math.atan2(a[1],a[0]); width=math.acos(max(-1,min(1,h)))
        angles=np.linspace(ang-width,ang+width,250)
        pts=np.column_stack([np.cos(angles),np.sin(angles)])
        ax.add_patch(Polygon(pts,closed=True,facecolor=colors[i],alpha=.29 if i else .24,edgecolor='none'))
        ax.plot(pts[:,0],pts[:,1],color=colors[i],lw=2.1 if i==0 else 1.4)
        ax.plot(pts[[0,-1],0],pts[[0,-1],1],color='#52696f' if i else '#167d76',lw=1.35)
    ax.add_patch(Circle((0,0),1,fill=False,color='#65737b',lw=1.1))
    ax.scatter(*point,s=25,color='#172b38',zorder=8)
    ax.text(point[0]-.08,point[1]+.09,label,ha='right',va='bottom',fontsize=11,color='#172b38')
    ax.text(-.22,-.1,'$P$',color='#172b38',ha='center',va='center',fontsize=13)
draw(axs[0],normals,(.5,0),'$x$')
axs[0].scatter(0,0,s=16,color='#132533',zorder=8);axs[0].text(-.07,.08,'$o$',ha='right',va='bottom')
axs[0].annotate('',xy=(.485,0),xytext=(.02,0),arrowprops={'arrowstyle':'->','color':'#172b38','lw':1.3})
draw(axs[1],new,(0,0),'$x$')
axs[1].text(.52,.01,'active\nhemisphere',ha='center',va='center',color='#176b65',fontsize=10)
axs[0].set_title('Original observer',fontsize=11,pad=3)
axs[1].set_title('Observer on an active face',fontsize=11,pad=3)
fig.subplots_adjust(left=.025,right=.975,bottom=.02,top=.88,wspace=.10)
stamp=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':stamp,'ModDate':stamp})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
