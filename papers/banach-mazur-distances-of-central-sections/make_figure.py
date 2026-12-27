from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from matplotlib.lines import Line2D
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':9,'mathtext.fontset':'dejavuserif','axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.38),gridspec_kw={'width_ratios':[.94,1.30]},layout='constrained')
# Affine oblique projection of the three parallel generating layers, not a purported cross-section.
def oblique(w,t):return np.c_[w[:,0]+.12*w[:,1]+.17*t,.28*w[:,1]+.93*t]
angles=2*np.pi*np.arange(3)/3+np.pi/2
A=np.sqrt(4/3)*np.c_[np.cos(angles),np.sin(angles)]
theta=np.linspace(0,2*np.pi,320);equator=np.c_[np.cos(theta),np.sin(theta)]
for w,t,fc,ec,lab,at in [(-A,-1,'#e1e6eb','#4a6074',r'$-A$',(1.12,-.91)),(equator,0,'#e7f2ef','#1e645d',r'$B_2^2$',(1.15,.02)),(A,1,'#c7ddd9','#1e645d',r'$A$',(1.17,.92))]:
    poly=oblique(w,t)
    ax.add_patch(Polygon(poly,closed=True,facecolor=fc,edgecolor=ec,lw=1.30))
    if t!=0: ax.scatter(poly[:,0],poly[:,1],s=7,color=ec,zorder=3)
    ax.text(*at,lab,ha='left',va='center',color=ec,fontsize=10)
ax.set(xlim=(-1.42,1.59),ylim=(-1.34,1.44),aspect='equal');ax.axis('off')
ax.set_title('Generating layers',fontsize=10,pad=1)
d=np.arange(3,62);val=1+(d-1)*np.sqrt(2/(d*(d+1)))
bx.plot(d,val,color='#185c58',lw=1.6);bx.scatter(d[:8],val[:8],s=9,color='#185c58')
bx.axhline(1+np.sqrt(2),ls=(0,(4,2)),lw=1.1,color='#4a6074');bx.axhline(2,color='0.66',lw=.8)
bx.scatter([5],[val[2]],s=23,color='#a34d30',zorder=4)
bx.annotate('first value above 2',xy=(5,val[2]),xytext=(14,1.91),arrowprops={'arrowstyle':'-','color':'#6d5853','lw':.7},fontsize=8,color='#6d493e')
bx.set(xlim=(2,61),ylim=(1.74,2.49),xticks=[5,20,40,60],yticks=[1.8,2,2.2,1+np.sqrt(2)],yticklabels=['1.8','2','2.2',r'$1+\sqrt{2}$'],xlabel=r'Equator dimension $d$')
bx.set_title('Distance to the Euclidean ball',fontsize=10,pad=3);bx.tick_params(labelsize=8);bx.grid(axis='y',color='.90',lw=.5)
for suffix in ['png','pdf']: fig.savefig(p/('figure-1.'+suffix),dpi=210,facecolor='white')
