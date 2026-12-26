from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Polygon

p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10, 'font.family':'DejaVu Sans',
                     'pdf.fonttype':42, 'axes.unicode_minus':False})
fig, axes=plt.subplots(1,2,figsize=(8.5,3.05),
                      gridspec_kw={'wspace':.16})
blue='#225f8d'; light='#9bc7df'; dark='#34434e'; orange='#d88b38'
for ax in axes:
    ax.set_aspect('equal')
    ax.axis('off')
a=axes[0]
s=.55; c=(2.65,.85); r=.45
a.add_patch(Circle((0,0),s,fc='#e8edf0',ec=dark,lw=1.2))
a.add_patch(Circle(c,r+s,fc=light,ec=blue,alpha=.27,lw=1.5))
a.add_patch(Circle(c,r,fc='#e4f0f7',ec=blue,lw=1.7))
a.plot([-.85,3.82],[s,s],color=orange,lw=1.7)
a.plot([-.85,3.82],[0,0],color=dark,lw=1.5,ls='--')
a.scatter([0],[0],s=12,color=dark,zorder=3)
a.annotate('',xy=(-.68,s),xytext=(-.68,0),arrowprops={'arrowstyle':'<->','lw':1.1,'color':dark})
a.text(-.80,s/2,'$a$',ha='right',va='center')
a.text(-.04,-.73,'$K_0$',ha='center',color=dark)
a.text(2.65,.93,'$K$',ha='center',color=blue)
a.text(2.65,1.98,'$D_K=K+B(0,s)$',ha='center',color=blue)
a.text(3.83,s+.03,'$L$',ha='left',va='bottom',color=orange)
a.text(3.83,-.03,'$V$',ha='left',va='top',color=dark)
a.set_xlim(-1.06,4.14); a.set_ylim(-.86,2.25)
a.set_title('(a) Translation and enlargement',fontsize=10,pad=2)

b=axes[1]
c=(3.55,1.16); R=.82; phi=math.atan2(c[1],c[0]); theta=math.asin(R/math.hypot(*c))
lo=math.tan(phi-theta); hi=math.tan(phi+theta); mid=math.tan(phi)
xmax=4.48
b.add_patch(Polygon([(0,0),(xmax,xmax*lo),(xmax,xmax*hi)],closed=True,
                    fc=light,ec='none',alpha=.18))
b.plot([0,xmax],[0,xmax*lo],color=blue,lw=1.05)
b.plot([0,xmax],[0,xmax*hi],color=blue,lw=1.05)
b.add_patch(Circle(c,R,fc='#e4f0f7',ec=blue,lw=1.7))
b.plot([0,xmax],[0,xmax*mid],ls='--',color=dark,lw=1.5)
b.scatter([0],[0],s=13,color=dark,zorder=3)
b.plot([1,1],[-.40,2.45],color=dark,lw=1.1)
b.plot([1,1],[lo,hi],color=orange,lw=4.2,solid_capstyle='butt',zorder=4)
b.scatter([1],[mid],s=24,c=dark,zorder=5)
b.text(-.08,-.18,'$0$',ha='right',color=dark)
b.text(1,2.53,'$H_u$',ha='center',color=dark)
b.annotate('$A_K$',xy=(1,hi),xytext=(.48,1.18),ha='center',color=orange,
           arrowprops={'arrowstyle':'-','color':orange,'lw':1.1})
b.text(c[0],c[1]+.20,'$D_K$',ha='center',color=blue)
b.text(4.54,xmax*mid,'$V$',ha='left',va='center',color=dark)
b.set_xlim(-.30,4.9);b.set_ylim(-.53,2.81)
b.set_title('(b) Central projection',fontsize=10,pad=2)
fig.subplots_adjust(left=.025,right=.98,bottom=.03,top=.88)
for name in ['figure-1.pdf','figure-1.png']:
    meta={'CreationDate':None,'ModDate':None} if name.endswith('.pdf') else {'Software':'Matplotlib'}
    fig.savefig(p/name,dpi=180,metadata=meta,facecolor='white')
plt.close(fig)
