"""Vector diagrams for the short-fiber lemma and the prism identity."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
import numpy as np
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':10,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.38),gridspec_kw={'wspace':.27})
gray='#45515e'; face='#e7eaf0'; dark='#253344'; tint='#b07944'
def segment(ax,a,b,**kw):
 ax.plot([a[0],b[0]],[a[1],b[1]],**kw)
def arrow(ax,a,b):
 ax.annotate('',xy=b,xytext=a,arrowprops={'arrowstyle':'-|>','shrinkA':0,'shrinkB':0,'color':dark,'lw':1.3,'mutation_scale':11})
ax=axs[0]
lo,hi=.68,1.56;y0=1.28;end=2.24
cap=lo+(hi-lo)*y0/end
ax.add_patch(Polygon([(0,0),(end,0),(end,hi),(0,lo)],closed=True,facecolor=face,edgecolor=gray,lw=1.25))
segment(ax,(0,0),(0,lo),color=tint,lw=3)
segment(ax,(y0,0),(y0,cap),color='#8693a0',lw=1)
dy=(cap-lo)/2
segment(ax,(y0,dy),(y0,dy+lo),color=tint,lw=2.7,ls='--',dash_capstyle='butt')
arrow(ax,(0,lo/2),(y0,cap/2));ax.text(.63,.58,'$D$',ha='center',color=dark)
for x,z,name in [(0,lo,'$p$'),(y0,cap,'$y_0$')]:
 ax.plot([x,x],[0,z],'o',ms=2.6,color=gray)
 ax.text(x,-.1,name,va='top',ha='center')
ax.set_xlim(-.19,2.42);ax.set_ylim(-.3,1.7)
ax.set_title('A short fiber',size=11,pad=2)
ax=axs[1]
# Oblique parallel projection of the two triangular bases; y is the front-left vertex.
B=np.array([[0,0],[1.81,-.12],[.87,.56]])
shift=np.array([.12,1.0]);T=B+shift
ax.add_patch(Polygon(np.vstack([B[0],B[1],T[1],T[0]]),closed=True,facecolor=face,edgecolor='none'))
ax.add_patch(Polygon(T,closed=True,facecolor='#f4f4f6',edgecolor=gray,lw=1.15))
for i,j in [(0,1),(0,2),(1,2)]:segment(ax,B[i],B[j],lw=1,color=gray,ls='-' if (i,j)==(0,1) else '--')
for i in range(3):segment(ax,B[i],T[i],lw=1.1,color=gray,ls='--' if i==2 else '-')
# The arrow projections arise from the same strictly inward horizontal ray in the triangle
# and opposite vertical components.
h=.25*B[1]+.17*B[2]
arrow(ax,B[0],B[0]+h+.25*shift);arrow(ax,T[0],T[0]+h-.25*shift)
ax.scatter(*B[0],s=15,color=tint,zorder=4);ax.scatter(*T[0],s=15,color=tint,zorder=4)
ax.text(-.05,-.10,'$(y,-1)$',ha='right',va='top',size=9)
ax.text(.07,1.06,'$(y,1)$',ha='right',va='bottom',size=9)
ax.set_xlim(-.62,2.1);ax.set_ylim(-.31,1.7);ax.set_title('The two rims of a prism',size=11,pad=2)
for ax in axs:ax.axis('off');ax.set_aspect('equal')
fig.subplots_adjust(left=.025,right=.99,top=.89,bottom=.07)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'A short fiber and the two rims of a prism','Creator':'OpenCombGeo'})
fig.savefig(p/'figure-1.png',dpi=215,facecolor='white')
