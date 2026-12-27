"""Reproduce the geometry illustration, independently of the exact verifier."""
from pathlib import Path
from zipfile import ZipFile
from math import sqrt,pi,cos,sin
import itertools
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
p=Path(__file__).resolve().parent
dark='#243a3a';accent='#166963';fills=['#bfd7c7','#efdfba','#bfd4e4'];H=549/500
fig,axes=plt.subplots(1,3,figsize=(8.2,2.56),gridspec_kw={'width_ratios':[1,1.08,1.05]})
def rot(q,a):
 return q@np.array([[cos(a),sin(a)],[-sin(a),cos(a)]])
S=H*np.array([[0,0],[sqrt(3)/4,.25],[1/(2*sqrt(3)),.5],[-1/(2*sqrt(3)),.5],[-sqrt(3)/4,.25]])
ax=axes[0]
for j in range(3): ax.add_patch(Polygon(rot(S,2*pi*j/3),facecolor=fills[j],edgecolor=dark,lw=1))
ax.plot(0,0,'.',color=dark,ms=3);ax.set(xlim=(-.70,.70),ylim=(-.68,.68))
with ZipFile(p/'verification.zip') as z:
 lines=z.read('strips.txt').decode().splitlines();r=float(lines[0].split()[1]);a,b,c,e,_=map(float,lines[9].split())
ax=axes[1];m=sqrt(1-r*r/4);w=lambda y:np.sqrt(1-y*y)-r/2
yy=np.linspace(-m,m,400);ax.fill_betweenx(yy,-w(yy),w(yy),color='#f4f4f1')
for col,(o,v) in zip(fills,[(a,b),(b,c),(c,e)]):
 u=np.linspace(o,v,90);ax.fill_betweenx(u,-w(u),w(u),color=col)
for v in [a,b,c,e]: ax.plot([-w(v),w(v)],[v,v],color=dark,linewidth=.7)
ax.plot(w(yy),yy,color=dark,lw=1);ax.plot(-w(yy),yy,color=dark,lw=1)
ax.plot([-r/2,r/2],[0,0],ls=':',lw=.65,color='#7b8383')
ax.plot([-r/2,r/2],[0,0],ls='',marker='o',ms=3.4,mec=dark,mfc='white')
ax.set(xlim=(-.73,.73),ylim=(-.91,.91))
# Translate the genuine sector into a specific rotated Reuleaux triangle.
# Find an actual containing circle for the 15 point differences.
theta=.36;T=np.array([[cos(theta+j*2*pi/3),sin(theta+j*2*pi/3)] for j in range(3)])/sqrt(3)
D=np.array([v-w for v in S for w in T]); cand=[(v+w)/2 for v,w in itertools.combinations(D,2)]
for v,w,z in itertools.combinations(D,3):
 A=2*np.array([w-v,z-v]);b2=np.array([w@w-v@v,z@z-v@v])
 if abs(np.linalg.det(A))>1.e-10: cand.append(np.linalg.solve(A,b2))
ctr=min(cand,key=lambda q:np.max(np.sum((D-q)**2,axis=1)))
assert np.max(np.sum((D-ctr)**2,axis=1))<1
boundary=[]
for v in T:
 for j in range(1800):
  a0=2*pi*j/1800;z=v+[cos(a0),sin(a0)]
  if np.max(np.sum((T-z)**2,axis=1))<1+1e-10:boundary.append(z)
boundary.extend(T);boundary.sort(key=lambda z:np.arctan2(z[1],z[0]));boundary=np.array(boundary)
ax=axes[2];ax.add_patch(Polygon(boundary,facecolor='#f1f3eb',edgecolor=dark,lw=1))
ax.add_patch(Polygon(S-ctr,facecolor=fills[0],edgecolor=accent,lw=1));ax.plot(T[:,0],T[:,1],'o',ms=2.6,color=dark)
ax.set(xlim=(-.70,.70),ylim=(-.68,.68))
for ax,title in zip(axes,['(a)  Small diameter','(b)  A residual lens','(c)  A universal piece']):
 ax.set_aspect('equal');ax.axis('off');ax.set_title(title,fontsize=10,color=dark,pad=3,fontfamily='serif')
fig.subplots_adjust(left=.025,right=.975,bottom=.02,top=.88,wspace=.07)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Three parts of the constant-width piercing proof'})
fig.savefig(p/'figure-1.png',dpi=190,facecolor='white')
