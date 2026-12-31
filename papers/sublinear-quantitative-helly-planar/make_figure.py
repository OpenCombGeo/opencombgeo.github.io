"""Schematic of the greedy extension, with exact rational illustration coordinates."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from pathlib import Path
import numpy as np
root=Path(__file__).parent
fig, ax=plt.subplots(figsize=(7,3.0))
p=np.array([0.,0.]); r=np.array([3.,1.]); z=np.array([6.,4.]); u=np.array([1.5,0.85]); w=np.array([4.5,2.85])
ax.plot([p[0],r[0]],[p[1],r[1]],color='#116a82',lw=2.2)
ax.plot([r[0],z[0]],[r[1],z[1]],color='#213c52',lw=1.6)
ax.plot([0,3],[-2,1],color='#213c52',lw=1.4,ls='--')
ax.plot([3,5.75],[1,1+2.75/3],color='#116a82',lw=1.1,ls=':')
for pt,label,offset,col in [(p,'$p$',(-10,-13),'#116a82'),(r,'$r$',(4,-13),'#116a82'),(z,'$z$',(2,7),'#213c52'),(u,'$u$',(-2,8),'#b54828'),(w,'$w$',(2,8),'#b54828')]:
    ax.scatter(*pt,s=32,color=col,zorder=3)
    ax.annotate(label,pt,xytext=offset,textcoords='offset points',fontsize=12,color=col)
ax.annotate('backward extension of $rz$', (1.45,-.55),xytext=(0.25,-1.34),fontsize=9,color='#213c52',arrowprops=dict(arrowstyle='-',color='#213c52',lw=.8))
ax.set(xlim=(-.35,6.35),ylim=(-1.5,4.35));ax.set_aspect('equal');ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(root/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
