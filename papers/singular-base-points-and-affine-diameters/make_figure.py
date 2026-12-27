"""Generate the facet pyramid and a meridional section of a capsule."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':9,'mathtext.fontset':'dejavuserif','pdf.fonttype':42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(6.1,2.52),layout='constrained')
edge='#435761'; teal='#12635e'; light='#dbeee7'; orange='#a25837'
P=np.array([[0,0],[1.30,0],[1.76,.55],[1.19,1.22],[.18,.92]])
A,B=P[0],P[1]; V=P[3]; C=.55*A+.45*B; Z=.55*V+.45*C
ax.add_patch(Polygon(P,closed=True,facecolor='#f4f4f1',edgecolor=edge,linewidth=1.2))
ax.add_patch(Polygon([A,B,V],closed=True,facecolor=light,edgecolor=teal,linewidth=.8))
for Y in (0,V[1]):ax.plot([-.14,1.74],[Y,Y],ls=(0,(3,3)),color='#71888d',lw=.8,zorder=0)
ax.plot(*np.array([A,B]).T,color=teal,lw=2.3)
ax.plot(*np.array([C,V]).T,color=orange,lw=1.25)
ax.scatter(*V,s=17,color=teal,zorder=4);ax.scatter(*Z,s=14,color=orange,zorder=5)
ax.text(V[0]+.06,V[1]+.025,'$v_F$',ha='left',va='bottom',color=teal)
ax.text(.71,-.09,'$F$',ha='center',va='top',color=teal)
ax.text(Z[0]+.08,Z[1]-.02,'$z$',color=orange)
ax.set(xlim=(-.2,1.90),ylim=(-.24,1.43),aspect='equal');ax.axis('off')
ax.set_title('Facet and opposite vertex',fontsize=10,pad=2)
a=.57
t=np.linspace(0,np.pi,101)
cap=np.vstack((np.c_[np.cos(t),a+np.sin(t)],np.c_[np.cos(t+np.pi),-a+np.sin(t+np.pi)]))
bx.add_patch(Polygon(cap,closed=True,facecolor='#f4f4f1',edgecolor=edge,linewidth=1.2))
bx.add_patch(Rectangle((-1,-a),2,2*a,facecolor=light,edgecolor='none'))
for y in [-a,a]:bx.plot([-1,1],[y,y],color='#97b2a7',ls=(0,(3,3)),lw=.7)
for x in [-1,1]:bx.plot([x,x],[-a,a],color=teal,lw=2.0)
z=np.array([.24,.06]);t=(1-z[0])/2
for s in [-.63,0,.63]:
    q=np.array([1.,z[1]+t*s]);r=np.array([-1.,z[1]-(1-t)*s])
    assert abs(q[1])<a and abs(r[1])<a
    bx.plot(*np.array([q,r]).T,color=orange,lw=1.0);bx.scatter([q[0],r[0]],[q[1],r[1]],s=4,color=orange)
bx.scatter(*z,s=14,color=orange,zorder=5);bx.text(z[0]+.07,z[1]+.09,'$z$',color=orange)
bx.set(xlim=(-1.12,1.12),ylim=(-1.68,1.68),aspect='equal');bx.axis('off');bx.set_title('A section through the capsule axis',fontsize=10,pad=2)
for ext in ('png','pdf'):fig.savefig(p/('figure-1.'+ext),dpi=220,facecolor='white')
