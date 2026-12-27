import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon

def clip_above(poly,y):
    out=[]
    for a,b in zip(poly,np.roll(poly,-1,axis=0)):
        if a[1]>=y:
            out.append(a)
        if (a[1]>=y)!=(b[1]>=y):
            t=(y-a[1])/(b[1]-a[1])
            out.append(a+t*(b-a))
    return np.array(out)
K=np.array([[-2,-.4],[-1.45,-1.35],[1.2,-1.28],[2,-.15],[1.3,1.7],[-1.1,1.7],[-2,.4]])
x=np.array([0.,1.7]); xp=np.array([0.,.20])
C=clip_above(K,.2); C0=clip_above(K,1.325); Cp=.5*C+.5*xp
Y=np.array([[-.55,.47],[.46,.60]])
S=np.vstack((x,Y)); small=x+(S-x)/4
fig,ax=plt.subplots(figsize=(6.3,3.8))
def patch(poly,fc,ec,**kw):
    ax.add_patch(Polygon(poly,closed=True,facecolor=fc,edgecolor=ec,**kw))
patch(K,'#f3f5f4','#304442',lw=1.5)
patch(C,'#e1e9e7','none')
patch(C0,'#f8e6c6','#b68a40',lw=.8)
patch(Cp,'#c2dde8','#4b8396',lw=1.2)
patch(S,'none','#a14848',ls='--',lw=1.2)
patch(small,'#ecb7ac','#a14848',lw=1.25)
ax.plot(*x,'o',c='#7c2929',ms=4); ax.plot(*xp,'o',c='#304442',ms=3.5)
for y in Y: ax.plot(*y,'o',c='#255c78',ms=4)
ax.text(-.18,1.83,r'$x$',fontsize=12,color='#7c2929')
ax.text(.07,.10,r"$x'$",fontsize=10,color='#304442')
ax.text(-1.0,1.43,r'$C_0$',fontsize=11,color='#805c22')
ax.text(.58,.73,r"$C'$",fontsize=11,color='#255c78')
ax.text(-1.62,.65,r'$C$',fontsize=11,color='#536662')
ax.text(-1.65,-.82,r'$K$',fontsize=12,color='#304442')
ax.text(-.2,.95,r'$S$',fontsize=11,color='#a14848')
ax.annotate(r'$t=h/(2d)$',xy=(1.03,1.325),xytext=(2.12,1.32),fontsize=10,va='center',arrowprops=dict(arrowstyle='-',lw=.8,color='#8f793b'))
ax.annotate(r'$t=h$',xy=(1.84,.2),xytext=(2.12,.2),fontsize=10,va='center',arrowprops=dict(arrowstyle='-',lw=.8,color='#536662'))
ax.annotate('newly gained copy',xy=(.06,1.49),xytext=(.88,2.0),fontsize=9,color='#a14848',ha='left',arrowprops=dict(arrowstyle='->',lw=.8,color='#a14848'))
ax.set_xlim(-2.2,3.1);ax.set_ylim(-1.6,2.24);ax.set_aspect('equal');ax.axis('off')
fig.tight_layout(pad=.18);fig.savefig('figure-1.pdf',bbox_inches='tight');fig.savefig('figure-1.png',dpi=180,bbox_inches='tight')
