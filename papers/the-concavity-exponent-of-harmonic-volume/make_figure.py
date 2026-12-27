"""Reproduce the two geometric illustrations. Distorted drawing scales are stated in the caption."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'axes.spines.top':False,'axes.spines.right':False,'font.family':'serif','mathtext.fontset':'stix','pdf.fonttype':42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.52),gridspec_kw={'width_ratios':[1.06,1]})
# Oblique affine drawing of a projection (one z and one u coordinate). 
def proj(h,z,u):return np.array((z+.43*u,.23*u+1.6*h))
e=.32
l=proj(0,-e,0);r=proj(0,e,0);A=proj(1,-1,-1);B=proj(1,1,-1);C=proj(1,1,1);D=proj(1,-1,1)
def face(pts,c):
 ax.add_patch(Polygon(pts,closed=True,facecolor=c,edgecolor='#2a5453',linewidth=.8))
face([l,r,C,D],'#d2e7e4');face([l,A,D],'#79aaa3');face([r,B,C],'#9fbfb8');face([l,r,B,A],'#add1c7');face([A,B,C,D],'#daece7')
ax.plot([0,0],[0,1.60],ls=(0,(3,3)),color='#455860',lw=1)
ax.plot(*np.array([l,r]).T,color='#805637',lw=3)
ax.text(-1.48,1.91,'large cube',fontsize=9);ax.text(0,-.17,'small cube',ha='center',fontsize=9)
ax.set(xlim=(-1.61,1.61),ylim=(-.31,2.07),aspect='equal');ax.axis('off')
s=np.linspace(0,1,401);cols=['#a8c9c3','#74a497','#3b7169']
for level,col in zip([.7,.3,0],cols):
 w=np.minimum(np.minimum(s,1-s)+level,(1+level)/2);bx.fill_between(s,-w,w,color=col,linewidth=.7,edgecolor='#224d4a')
bx.plot([0,1],[0,0],color='white',linewidth=1.15)
for pos in [.18,.36,.63]:bx.axvline(pos,color='#2b2b2b',linewidth=.75,linestyle=(0,(2,2)),alpha=.8)
bx.set(xlabel=r'support coordinate $s$',ylabel='transverse coordinate',xlim=(-.05,1.05),ylim=(-.98,.98),xticks=[0,.5,1],yticks=[-.8,0,.8])
fig.tight_layout(pad=.45,w_pad=1.5)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
