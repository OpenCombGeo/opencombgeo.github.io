"""Reproduce the two-panel geometric and fractional-value illustration."""
from pathlib import Path
from math import comb
from fractions import Fraction
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
p=Path(__file__).parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42,'axes.spines.top':False,'axes.spines.right':False})
fig, (ax,bx)=plt.subplots(1,2,figsize=(8.0,2.9),gridspec_kw={'width_ratios':[1,1.45]},layout='constrained')
t=1.5
axes=np.array([(1,0),(0,1),(-1,0),(0,-1)])
corners=np.array([(1,1),(-1,1),(-1,-1),(1,-1)])/t
pts=np.concatenate([axes,corners]);pts=pts[np.argsort(np.arctan2(pts[:,1],pts[:,0]))]
ax.add_patch(Polygon(pts,facecolor='#e5eef5',edgecolor='#2a607f',lw=1.5))
ax.axhline(0,color='#b5bec4',lw=.7,zorder=0);ax.axvline(0,color='#b5bec4',lw=.7,zorder=0)
ax.scatter(*axes.T,c='#173f5a',s=30,label='axes',zorder=3)
ax.scatter(*corners.T,c='#c47723',s=29,marker='D',label='corners',zorder=3)
ax.plot([-1,1],[0,0],color='#173f5a',lw=.9,ls='--',zorder=2)
ax.set_aspect('equal');ax.set_xlim(-1.16,1.16);ax.set_ylim(-1.16,1.16);ax.set_xticks([]);ax.set_yticks([]);ax.set_title(r'$K_{2,3/2}$');ax.legend(loc='lower center',bbox_to_anchor=(.5,-.05),ncol=2,frameon=False,fontsize=8)
for spine in ax.spines.values():spine.set_visible(False)
def M(m,s):
 if s>=m:return 2**m
 r=s//2
 return sum(comb(m,j) for j in range(r+1)) if s%2==0 else 2*sum(comb(m-1,j) for j in range(r+1))
n=8
vals={k:Fraction(2*n)+max(Fraction(0),Fraction(2**n-2*n*M(n-1,k-1),M(n,k-1))) for k in range(2,n+1)}
col='#2a607f';bx.scatter([1],[256],s=27,color=col,zorder=4)
# Join consecutive equal-value intervals; avoid drawing spurious open holes.
segments=[]
for k,yq in vals.items():
 if segments and segments[-1][2]==yq:
  a,b,_=segments[-1];segments[-1]=(a,k,yq)
 else:segments.append((k-1,k,yq))
for a,b,yq in segments:
 y=float(yq);bx.hlines(y,a,b,color=col,lw=2);bx.scatter([a],[y],s=24,facecolors='white',edgecolors=col,lw=1.2,zorder=5);bx.scatter([b],[y],s=23,color=col,zorder=5)
 if a==1:bx.annotate('128',(1.5,y),xytext=(0,5),textcoords='offset points',ha='center',color=col)
 if a==2:bx.annotate(r'$272/9$',(2.5,y),xytext=(0,7),textcoords='offset points',ha='center',color=col)
 if a==3:bx.annotate('18',(3.5,y),xytext=(0,7),textcoords='offset points',ha='center',color=col)
 if a==4:bx.annotate('16',(5.8,y),xytext=(0,-13),textcoords='offset points',ha='center',color=col)
bx.set_xticks(range(1,9));bx.set_xlabel(r'$t$');bx.set_yscale('log',base=2);bx.set_ylim(12,310);bx.set_yticks([16,32,64,128,256],labels=['16','32','64','128','256']);bx.set_xlim(.8,8.2);bx.set_ylabel(r'$I_f(K_{8,t})=b_f(K_{8,t})$');bx.grid(axis='y',color='#d9e2e8',lw=.65);bx.set_title('Exact fractional phase diagram')
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo reproducible matplotlib illustration'})
plt.close(fig)
