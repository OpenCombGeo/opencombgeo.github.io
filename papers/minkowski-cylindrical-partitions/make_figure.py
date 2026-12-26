"""Generate the original diagrams (Matplotlib, NumPy)."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.lines import Line2D
from pathlib import Path
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans'})
ink='#23373e'; teal='#12695f'; blue='#407ca8'; orange='#d98d51'
def clip(poly,val,side):
    # side*(y-x-val)>=0
    out=[]
    for a,b in zip(poly,np.roll(poly,-1,axis=0)):
        fa=side*(a[1]-a[0]-val); fb=side*(b[1]-b[0]-val)
        if fa>=-1e-10: out.append(a)
        if fa*fb < -1e-12: out.append(a+(b-a)*fa/(fa-fb))
    return np.array(out)
eps=.4; sq=np.array([[0,0],[1,0],[1,1-eps],[1-eps,1],[0,1]])
fig,axs=plt.subplots(1,2,figsize=(8.5,3.8),gridspec_kw={'width_ratios':[1.05,1]})
ax=axs[0]
regions=[clip(sq,-eps/2,-1),clip(clip(sq,-eps/2,1),eps/2,-1),clip(sq,eps/2,1)]
for poly,col in zip(regions,['#dbeaf3','#dbeee6','#f5e5d6']):
    ax.add_patch(Polygon(poly,closed=True,facecolor=col,edgecolor='none'))
ax.add_patch(Polygon(sq,closed=True,facecolor='none',edgecolor=ink,lw=1.6,joinstyle='miter'))
ax.plot([0,1,1,0,0],[0,0,1,1,0],color=ink,lw=.8,ls='--',alpha=.5)
for t in [-eps/2,eps/2]:
    xx=np.linspace(0,1,200);yy=xx+t
    m=(yy>=0)&(yy<=1)&(xx+yy<=2-eps)
    ax.plot(xx[m],yy[m],color=teal,lw=1.55)
ax.plot([0,1],[0,1],ls=':',color=teal,lw=1.6)
ax.scatter([0,1,0],[0,0,1],s=45,color=ink,zorder=4)
ax.scatter([1],[1],s=52,facecolor='white',edgecolor=orange,lw=1.6,zorder=5)
ax.annotate('removed corner',xy=(1,1),xytext=(.54,1.12),fontsize=8.5,
            arrowprops=dict(arrowstyle='-',lw=.8,color=orange),color=ink)
ax.text(.71,.61,'axis',color=teal,rotation=45,fontsize=9)
ax.text(.61,.14,'1',ha='center',color=ink,weight='bold')
ax.text(.37,.37,'2',ha='center',va='center',color=ink,weight='bold')
ax.text(.13,.62,'3',ha='center',color=ink,weight='bold')
ax.set(xlim=(-.13,1.19),ylim=(-.12,1.2),aspect='equal');ax.axis('off');ax.set_title('(a) Three cylindrical pieces',loc='left',color=ink,pad=8,fontsize=11)
ax=axs[1]
# Separation of projected exposed faces in a generic quotient.
ax.axvline(0,color=teal,lw=1.6);ax.axhline(0,color=blue,lw=1.6)
polys=[(np.array([[-1.3,-.25],[-1.55,.3],[-.7,.58],[-.62,-.08]]),'#dbeee6',teal,r'$P_H(F_1^-)$',(-1.07,.16)),
       (np.array([[.66,-.54],[1.37,-.21],[1.48,.21],[.75,.34]]),'#dbeee6',teal,r'$P_H(F_1^+)$',(1.06,-.07)),
       (np.array([[-.59,.78],[-.19,1.33],[.45,1.27],[.39,.82]]),'#dbeaf3',blue,r'$P_H(F_2^+)$',(0,1.04)),
       (np.array([[-.45,-1.19],[-.51,-.75],[.37,-.66],[.57,-1.2]]),'#dbeaf3',blue,r'$P_H(F_2^-)$',(0,-.96))]
for poly,fc,ec,label,xy in polys:
    ax.add_patch(Polygon(poly,facecolor=fc,edgecolor=ec,lw=1.3,closed=True));ax.text(*xy,label,ha='center',va='center',color=ink,fontsize=10)
ax.set(xlim=(-1.8,1.8),ylim=(-1.52,1.56),aspect='equal');ax.axis('off')
ax.set_title('(b) Separators in the quotient',loc='left',color=ink,pad=8,fontsize=11)
fig.tight_layout(pad=1.1,w_pad=1.1)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
plt.close(fig)

# Euclidean schematic of the graph over the complementary space.
fig,ax=plt.subplots(figsize=(6.3,3.5))
y=np.linspace(-1,1,800);h=np.sqrt(np.maximum(0,1-y*y))
ax.plot(h,y,color=ink,lw=1.4);ax.plot(-h,y,color=ink,lw=1.0,alpha=.58)
ax.plot(1-h,y,color=ink,lw=1.4);ax.plot(1+h,y,color=ink,lw=1.0,alpha=.58)
m=abs(y)<=np.sqrt(3)/2
ax.fill_betweenx(y[m],(1-h)[m],h[m],color='#c7e5df',alpha=.9)
ax.axvline(0,lw=1.3,color=teal,ls=':')
p0=.55;hh=np.sqrt(1-p0**2)
ax.plot([1-hh,hh],[p0,p0],color=teal,lw=2.2);ax.scatter([1-hh,hh],[p0,p0],s=24,color=teal)
ax.plot([-hh,hh],[p0,p0],color=teal,lw=.7,ls='--')
ax.plot([0,1],[0,0],color=ink,lw=1.1);ax.scatter([0,1],[0,0],color=ink,s=24,zorder=5)
ax.text(.5,-.10,'$u$',ha='center',color=ink);ax.text(.055,-.13,'$0$',ha='center',color=ink)
ax.text(hh+.06,p0+.02,r'$h_u(p)$',fontsize=11,color=ink)
ax.annotate(r'$1-h_u(-p)$',xy=(1-hh,p0),xytext=(-.51,.39),fontsize=10,color=ink,ha='center',arrowprops=dict(arrowstyle='-',color=teal,lw=.8),bbox=dict(facecolor='white',edgecolor='none',pad=.3))
ax.plot([-.05,-.05],[-np.sqrt(3)/2,np.sqrt(3)/2],color=teal,lw=3)
ax.text(-.16,.19,r'$L_u$',ha='right',color=teal,fontsize=11)
ax.text(-.14,p0+.045,'$p$',ha='right',color=ink,fontsize=11)
ax.text(-.71,-.58,'$B$',color=ink,fontsize=12);ax.text(1.40,-.58,'$u+B$',color=ink,fontsize=12)
ax.set(xlim=(-1.08,2.1),ylim=(-1.13,1.13),aspect='equal');ax.axis('off')
fig.tight_layout(pad=.4)
fig.savefig(p/'figure-2.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-2.png',dpi=180,bbox_inches='tight',pad_inches=.05)
plt.close(fig)
