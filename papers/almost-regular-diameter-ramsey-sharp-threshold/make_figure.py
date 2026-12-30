"""Illustrate two nondegenerate members of the fixed-angle triangle family."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Arc
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
g=np.deg2rad(137.)
fig,axs=plt.subplots(1,2,figsize=(6.1,2.4))
for ax,a in zip(axs,[.29,.10]):
    b=a*np.cos(g)+np.sqrt(1-a*a*np.sin(g)**2)
    A=np.array([0.,0.]); B=np.array([a,0.]); C=b*np.array([np.cos(g),np.sin(g)])
    ax.fill([A[0],B[0],C[0]],[A[1],B[1],C[1]],color='#eef7f5')
    for p,q,label,offset in [(A,B,'$a$',(0,-.08)),(A,C,'$b$',(-.09,-.02)),(B,C,'$1$',(.055,.058))]:
        ax.plot([p[0],q[0]],[p[1],q[1]],lw=1.6,color='#286e67')
        mid=(p+q)/2+np.array(offset)
        ax.text(*mid,label,ha='center',va='center',color='#23343b')
    rad=min(.13,a*.62)
    ax.add_patch(Arc(A,2*rad,2*rad,theta1=0,theta2=137,color='#c27145',lw=1.2))
    if a>.2:
        ax.text(.039,.20,r'$\gamma$',ha='center',color='#9a4f2c')
    else:
        ax.annotate(r'$\gamma$',xy=(.025,.052),xytext=(.18,.24),ha='center',color='#9a4f2c',arrowprops=dict(arrowstyle='-',lw=.8,color='#9a4f2c'))
    ax.scatter([A[0],B[0],C[0]],[A[1],B[1],C[1]],s=21,color='#245f58',zorder=4)
    ax.set_xlim(-.87,.42); ax.set_ylim(-.12,.79); ax.set_aspect('equal'); ax.axis('off')
    ax.set_title(f'Short side $a={a:.2f}$',fontsize=11,color='#324644',pad=2)
fig.subplots_adjust(left=.01,right=.99,top=.88,bottom=.01,wspace=.04)
fig.savefig('figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=220,metadata={'Software':'OpenCombGeo'})
