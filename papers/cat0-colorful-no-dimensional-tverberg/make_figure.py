from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Circle
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'mathtext.fontset':'dejavusans'})
fig,ax=plt.subplots(figsize=(5.4,3.8))
a=0.72
L=1.6
u=np.array([1.,1.])/np.sqrt(2)
c1=L*u;c2=-c1
q1=np.array([[a,0],[0,a]])
q2=-q1
# Euclidean comparison balls through both endpoint points
rad=np.linalg.norm(c1-q1[0])
b1='#3c6973';b2='#9a6b45'
for c,q,col in ((c1,q1,b1),(c2,q2,b2)):
    ax.add_patch(Circle(c,rad,fill=False,edgecolor=col,linewidth=1.15,linestyle=(0,(3,3)),alpha=.74))
    ax.plot([0,c[0]],[0,c[1]],color=col,linewidth=1.1,linestyle=(0,(2,3)),zorder=1)
    ax.plot(q[:,0],q[:,1],color=col,lw=2.2,zorder=3)
    ax.scatter(*c,s=23,facecolor=col,edgecolor='white',linewidth=.5,zorder=4)
# Colors of the original pairs on the orthogonal coordinate axes
ax.axhline(0,color='#c3c4c6',lw=.8,zorder=0)
ax.axvline(0,color='#c3c4c6',lw=.8,zorder=0)
ax.scatter([-a,a],[0,0],s=35,color='#405d8d',edgecolor='white',linewidth=.6,zorder=5)
ax.scatter([0,0],[-a,a],s=35,color='#b96a58',edgecolor='white',linewidth=.6,zorder=5)
ax.scatter([0],[0],s=18,color='#333333',zorder=5)
ax.text(-.1,.09,r'$p$',ha='right',va='bottom')
ax.text(c1[0]+.10,c1[1]+.10,r'$A_1$',color=b1,ha='left',va='bottom')
ax.text(c2[0]-.10,c2[1]-.10,r'$A_2$',color=b2,ha='right',va='top')
ax.text(.83,.35,r'$P_1$',color=b1,ha='left',va='bottom')
ax.text(-.83,-.35,r'$P_2$',color=b2,ha='right',va='top')
ax.text(a+.10,-.06,r'$Q_1$',color='#405d8d',va='top',ha='left')
ax.text(-.09,a+.12,r'$Q_2$',color='#b96a58',va='bottom',ha='right')
ax.set_xlim(-2.51,2.51);ax.set_ylim(-2.51,2.51)
ax.set_aspect('equal')
ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,bottom=.01,top=.99)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'Matplotlib','CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=200,metadata={'Software':'Matplotlib'},bbox_inches='tight',pad_inches=.05)
plt.close(fig)
