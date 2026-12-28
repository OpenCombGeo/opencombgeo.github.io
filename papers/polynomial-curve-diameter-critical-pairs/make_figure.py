from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib import rcParams
rcParams.update({'font.family':'DejaVu Serif','font.size':11,'mathtext.fontset':'dejavuserif','pdf.fonttype':42})
p=Path(__file__).parent
v=np.array([[0,0],[.5,np.sqrt(3)/2],[1,0]])
t=np.linspace(-1,1,1001)
# n=1 quasi-Hermite–Fejer basis; this is the exact cubic arc.
h0=(1-t)*t*t/2
h1=1-t*t
h2=(1+t)*t*t/2
curve=np.stack([h0,h1,h2],axis=1)@v
fig,ax=plt.subplots(figsize=(6,3.8))
ax.add_patch(Polygon(v,closed=True,facecolor='#e8f4f0',edgecolor='none'))
for i,j in [(0,1),(1,2),(2,0)]:
 ax.plot(v[[i,j],0],v[[i,j],1],ls=(0,(4,4)),lw=1.6,color='#ad643d',zorder=2)
ax.plot(curve[:,0],curve[:,1],lw=3.0,color='#206b62',zorder=3)
ax.scatter(v[:,0],v[:,1],s=44,color='#173e39',edgecolor='white',linewidth=.6,zorder=4)
ax.text(-.015,-.085,r'$t=-1$',ha='center',va='center')
ax.text(.5,.947,r'$t=0$',ha='center',va='center')
ax.text(1.015,-.085,r'$t=1$',ha='center',va='center')
ax.text(.5,.28,r'$\gamma([-1,1])$',ha='center',va='center',color='#206b62')
ax.text(.5,-.025,'diameter edge',ha='center',va='top',color='#ad643d',fontsize=10)
ax.set_aspect('equal')
ax.set_xlim(-.15,1.15);ax.set_ylim(-.13,1.02)
ax.axis('off')
fig.subplots_adjust(left=.05,right=.95,top=.95,bottom=.05)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None,'Title':'A cubic polynomial arc with a diameter clique of three vertices'})
fig.savefig(p/'figure-1.png',dpi=180)
plt.close(fig)

