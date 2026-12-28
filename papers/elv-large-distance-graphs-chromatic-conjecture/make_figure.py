"""Reproduce the two chord-comparison schematics in the paper."""
import os
os.environ.setdefault('SOURCE_DATE_EPOCH','1798416000')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from pathlib import Path
out=Path(__file__).resolve().parent
dark='#2c323b'; blue='#286487'; orange='#c46a31'; green='#367d5e'; grey='#949aa3'
fig,(ax,bx)=plt.subplots(1,2,figsize=(8,3.55),gridspec_kw={'width_ratios':[1.45,1]})
A=np.array([0.,-1.8]); p=np.array([.6,0.]); q=np.array([1.2,.85]); r=np.array([2.1,1.1]); s=np.array([3.1,0.]); B=np.array([3.8,-1.4])
Q=A+(r-A)*(-A[1])/(r[1]-A[1])
R=B+(r-B)*(-B[1])/(r[1]-B[1])
P=A+(r-A)*(B[1]-A[1])/(r[1]-A[1])
chain=np.array([A,p,q,r,s,B])
ax.plot(*chain.T,color=blue,lw=2.1,zorder=2)
for u,v,cl,ls in [(A,B,grey,'--'),(A,r,grey,'--'),(B,r,grey,'--'),(p,s,dark,'-'),(P,B,green,'-'),(p,r,orange,'-')]:
 ax.plot(*np.array([u,v]).T,color=cl,ls=ls,lw=1.6,zorder=1)
for u,label,delta,color in [
 (A,'A',(-.12,-.17),blue),(B,'B',(.12,-.13),blue),(p,'p',(-.17,.08),blue),(q,'q',(-.09,.18),blue),(r,'r',(.04,.18),blue),(s,'s',(.13,.11),blue),
 (P,'P',(-.16,.11),green),(Q,'Q',(-.06,-.18),dark),(R,'R',(-.09,-.18),dark)]:
 ax.scatter(*u,s=21,color=color,zorder=3);ax.text(*(u+delta),'$'+label+'$',ha='center',va='center',fontsize=12,color=dark)
ax.set(xlim=(-.28,4.07),ylim=(-2.07,1.42),aspect='equal');ax.axis('off')
ax.set_title('(a) Parallel sections',fontsize=12,color=dark,pad=1)
A=np.array([0.,0.]); B=np.array([2.,0.]); C=np.array([1.,np.sqrt(3)])
p=C+.55*(A-C);s=C+.55*(B-C)
bx.plot(*np.array([A,C,B,A]).T,color=blue,lw=2.0)
bx.plot(*np.array([p,s]).T,color=green,lw=1.7)
for u,label,delta in [(A,'A',(-.09,-.13)),(B,'B',(.09,-.13)),(C,'C=q=r',(0,.15)),(p,'p',(-.12,.06)),(s,'s',(.12,.06))]:
 bx.scatter(*u,s=24,color=blue,zorder=3);bx.text(*(u+delta),'$'+label+'$',ha='center',va='center',fontsize=12,color=dark)
bx.text(1,-.28,'$ps\\parallel AB$',color=green,fontsize=12,ha='center')
bx.set(xlim=(-.28,2.28),ylim=(-.38,2.05),aspect='equal');bx.axis('off')
bx.set_title('(b) Exceptional equality',fontsize=12,color=dark,pad=4)
fig.subplots_adjust(left=.01,right=.99,top=.92,bottom=.02,wspace=.10)
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','Title':'Chord comparison and exceptional equality'})
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
