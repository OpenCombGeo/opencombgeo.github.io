from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from matplotlib import rcParams

root = Path(__file__).resolve().parent
rcParams.update({'font.family':'DejaVu Sans','font.size':10.2,
                 'mathtext.fontset':'stix','pdf.fonttype':42})
ink='#263d41'
teal='#367469'
light='#d8e9e3'
fig,(ax,ay)=plt.subplots(1,2,figsize=(7.1,3.05),
                         gridspec_kw={'width_ratios':[1.1,1]})
ax.set_title('Recovering the threshold',loc='left',fontweight='semibold',
             color=ink,fontsize=11)
ax.set_aspect('equal')
ax.set_xlim(-1.72,1.72);ax.set_ylim(-1.32,1.27);ax.axis('off')
x=np.array([-.62,0.]);y=np.array([.62,0.])
for c in (x,y):
    ax.add_patch(Circle(c,1,facecolor=light,edgecolor=teal,lw=1.15,
                        alpha=.65))
# A schematic finite sample of the infinitely many possible witnesses.
zs=np.array([[-.16,.22],[.11,.05],[-.06,-.31],[.20,-.26],
             [-.22,-.06],[.01,.50],[.12,.34]])
assert np.all(np.linalg.norm(zs-x,axis=1)<1)
assert np.all(np.linalg.norm(zs-y,axis=1)<1)
for z in zs:
    for c in (x,y):
        ax.plot([c[0],z[0]],[c[1],z[1]],color=teal,lw=.70,alpha=.72,zorder=2)
ax.scatter(zs[:,0],zs[:,1],s=15,color=teal,zorder=3)
ax.scatter([x[0],y[0]],[0,0],s=43,color=ink,zorder=4)
ax.text(-.70,-.09,'$x$',ha='right',va='top',color=ink,fontsize=12)
ax.text(.70,-.09,'$y$',ha='left',va='top',color=ink,fontsize=12)
ax.text(0,-1.16,'Common neighbors persist after local edits',
        ha='center',color=ink,fontsize=9.4)

ay.set_title('Resolving a bounded ball',loc='left',fontweight='semibold',
             color=ink,fontsize=11)
ay.set_aspect('equal');ay.set_xlim(-2.2,2.4);ay.set_ylim(-2.2,2.2);ay.axis('off')
ay.add_patch(Circle((0,0),2,facecolor='none',edgecolor=teal,
                    linestyle='--',linewidth=1))
ay.add_patch(Circle((0,0),1,facecolor=light,edgecolor=teal,lw=1))
a=np.array([-.63,-.52]);b=np.array([.57,.32]);u=(b-a)/np.linalg.norm(b-a)
# Intersection of the line beyond b with the radius-two sphere.
q=b+(-np.dot(b,u)+np.sqrt(np.dot(b,u)**2+4-np.dot(b,b)))*u
p=q+np.array([-.15,.17])
assert np.linalg.norm(q-p)<.25
ay.plot([a[0],q[0]],[a[1],q[1]],color=ink,lw=1.1,zorder=2)
for z in (a,b):
    ay.plot([z[0],p[0]],[z[1],p[1]],color=teal,lw=.9,
            linestyle=':',zorder=2)
ay.scatter([a[0],b[0],0,q[0]],[a[1],b[1],0,q[1]],
           s=[27,27,15,24],color=ink,zorder=3)
ay.scatter([p[0]],[p[1]],s=37,color=teal,zorder=4)
for z,label,off in [(a,'$x$',(-.19,-.12)),(b,'$y$',(.02,-.25)),
                    (q,'$q$',(.16,-.16)),(p,'$p_i$',(-.07,.20)),
                    (np.zeros(2),'$o$',(-.15,.10))]:
    ay.text(z[0]+off[0],z[1]+off[1],label,color=ink,fontsize=11)
ay.text(-1.1,-.77,'$R$',color=teal)
ay.text(-1.75,1.22,'$2R$',color=teal)
fig.subplots_adjust(left=.025,right=.975,bottom=.04,top=.88,wspace=.16)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
