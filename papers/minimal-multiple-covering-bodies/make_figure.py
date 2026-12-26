from pathlib import Path
import numpy as np
import matplotlib.pyplot as plt

out=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(4.8,4.35))
th=np.linspace(0,2*np.pi,721)
def circle(x,y,r,**kw):
    ax.plot(x+r*np.cos(th),y+r*np.sin(th),**kw)
ax.fill(1.25*np.cos(th),1.25*np.sin(th),color='#eaf2ef',alpha=.8)
circle(0,0,1.25,color='#3b7c72',linewidth=1.5,linestyle='--')
circle(0,0,1,color='0.45',linewidth=1.3,linestyle='--')
# One distinguished disk and one auxiliary disk centered at the witness.
cx=-.85
circle(cx,0,1,color='#245380',linewidth=1.7)
# Dynamic spherical net, with first direction (-1,0) in the designated copy.
angles=np.pi+2*np.pi*np.arange(1,12)/12
ax.scatter(1.075*np.cos(angles),1.075*np.sin(angles),
           s=29,facecolors='white',edgecolors='#245380',linewidth=1.2,zorder=4)
# Exterior fixed centers: at least two cover every point of the protected annulus.
angles2=2*np.pi*(np.arange(16)+.37)/16
ax.scatter(1.12*np.cos(angles2),1.12*np.sin(angles2),s=18,
           color='#7c827f',marker='x',linewidth=1.1,zorder=4)
ax.scatter([cx,0],[0,0],s=[58,52],color=['#245380','#17242b'],zorder=6)
ax.annotate('designated',xy=(cx,0),xytext=(-2.0,-.55),fontsize=11,
            ha='left',va='center',color='#245380',
            arrowprops={'arrowstyle':'->','color':'#245380','linewidth':1})
ax.annotate('witness',xy=(0,0),xytext=(-.15,-1.61),fontsize=11,
            ha='center',va='center',color='#17242b',
            arrowprops={'arrowstyle':'->','color':'#17242b','linewidth':1})
ax.text(.63,.66,r'$-K$',color='0.35',fontsize=12,ha='center')
ax.annotate(r'$W$',xy=(1.25,0),xytext=(1.55,.40),fontsize=12,color='#3b7c72',
            arrowprops={'arrowstyle':'->','color':'#3b7c72','linewidth':1})
ax.set(xlim=(-2.04,1.8),ylim=(-1.8,1.35),aspect='equal')
ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.99,bottom=.01)
fig.savefig(out/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(out/'figure-1.png',dpi=200)
plt.close(fig)
