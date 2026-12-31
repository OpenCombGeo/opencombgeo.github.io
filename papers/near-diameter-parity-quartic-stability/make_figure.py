from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
root=Path(__file__).resolve().parent
h=.19;t=math.sqrt(2*h*(1-h))
fig=plt.figure(figsize=(7.1,3.0),facecolor='white')
ax=fig.add_subplot(121,projection='3d')
P={'a':(0,0,0),'b':(t,0,1-h),'c':(0,0,1),'d':(0,t,h)}
for u,v in [('a','b'),('c','d')]:
 a,b=P[u],P[v];ax.plot(*zip(a,b),color='#235e58',lw=2.7)
for u,v in [('a','c'),('b','d')]:
 a,b=P[u],P[v];ax.plot(*zip(a,b),color='#88989e',lw=1,ls='--')
for q,p in P.items():
 ax.scatter(*p,color='#163b3a',s=24,depthshade=False);ax.text(p[0]+.025,p[1]+.025,p[2]+.025,q,fontsize=11)
ax.set(xlim=(-.05,t+.12),ylim=(-.05,t+.12),zlim=(-.07,1.08));ax.set_box_aspect((.75,.75,1));ax.view_init(elev=17,azim=45);ax.set_axis_off();ax.set_title('Four points',fontsize=11,color='#23343b')
ax=fig.add_subplot(122);ax.plot([0,t],[0,0],color='#235e58',lw=2.7);ax.plot([0,0],[0,t],color='#235e58',lw=2.7)
ax.scatter([0,t,0],[0,0,t],color='#163b3a',s=24,zorder=3)
ax.annotate('$a,c$',(0,0),xytext=(8,-17),textcoords='offset points',fontsize=11);ax.annotate('$b$',(t,0),xytext=(6,1),textcoords='offset points',fontsize=11);ax.annotate('$d$',(0,t),xytext=(7,-2),textcoords='offset points',fontsize=11)
ax.plot([t*.11,t*.11,0],[0,t*.11,t*.11],color='#88989e',lw=1)
ax.set_aspect('equal');ax.set(xlim=(-.12,t+.15),ylim=(-.13,t+.12));ax.set_axis_off();ax.set_title('Orthogonal projection',fontsize=11,color='#23343b')
fig.subplots_adjust(left=.01,right=.96,bottom=.03,top=.87,wspace=.10)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None,'Creator':'OpenCombGeo'})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
