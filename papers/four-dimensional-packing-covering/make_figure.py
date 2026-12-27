from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'serif','font.size':11,'mathtext.fontset':'cm'})
fig,ax=plt.subplots(figsize=(4.8,2.4))
O=np.array([0.,0.]); A=1.2; c=np.array([.50,0.]); a=np.array([1.62,1.02]); b=np.array([1.37,-.91]); col='#004646'; grey='#8d9c9b'
ax.axvspan(A,2.13,color='#e7f0ef',zorder=0)
ax.axvline(A,color=grey,ls='--',lw=1)
ax.annotate('',xy=(2.12,0),xytext=(-.10,0),arrowprops=dict(arrowstyle='->',color='#777777',lw=1))
ax.plot([0,a[0]],[0,a[1]],color=col,lw=1.6)
ax.plot([0,b[0]],[0,b[1]],color=col,lw=1.6)
ax.plot([a[0],b[0]],[a[1],b[1]],color='#555555',lw=1.4)
ax.scatter([0,c[0],a[0],b[0]],[0,0,a[1],b[1]],s=15,color='#222222',zorder=4)
angle1=np.degrees(np.arctan2(b[1],b[0])); angle2=np.degrees(np.arctan2(a[1],a[0]))
ax.add_patch(Arc(O,.85,.85,theta1=angle1,theta2=angle2,color=col,lw=1.1))
ax.text(.48,.16,r'$\theta$',color=col,ha='center',va='center')
ax.annotate(r'$O$',O,xytext=(-11,-13),textcoords='offset points')
ax.annotate(r'$c$',c,xytext=(-2,-14),textcoords='offset points')
ax.annotate(r'$a$',a,xytext=(4,4),textcoords='offset points')
ax.annotate(r'$b$',b,xytext=(7,-4),textcoords='offset points')
ax.annotate(r'$A$',(A,0),xytext=(-2,-15),textcoords='offset points',ha='center')
ax.text(2.14,.08,r'$c/t$',ha='right',va='bottom')
ax.annotate(r'$[a,b]$',(1.50,.27),xytext=(14,4),textcoords='offset points',color='#333333')
ax.set_aspect('equal'); ax.set_xlim(-.18,2.24); ax.set_ylim(-1.17,1.23); ax.axis('off')
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
plt.close(fig)
