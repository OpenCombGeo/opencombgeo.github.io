from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','pdf.fonttype':42,'font.size':10})
e=np.array([[1.,0.],[-.5,np.sqrt(3)/2],[-.5,-np.sqrt(3)/2]])
proj=np.outer(e[1],e[1])
L=proj/1.5+1.5*(np.eye(2)-proj)
u,v=(L@e[1]/np.linalg.norm(L@e[1]),L@e[2]/np.linalg.norm(L@e[2]))
center=(u+v)/(1+u@v)
r=np.sqrt(center@center-1.)
circle=np.column_stack([np.cos(np.linspace(0,2*np.pi,481)),np.sin(np.linspace(0,2*np.pi,481))])
a,b=.94,1.27
contours=[2*a*(e[2]+e[0])+np.sqrt(3)*a*circle,2*b*(e[0]+e[1])+np.sqrt(3)*b*circle,(center+r*circle)@np.linalg.inv(L).T]
colors=['#2a665d','#a05e31','#4c6288']
f=plt.figure(figsize=(7.1,2.95),layout='constrained');gr=f.add_gridspec(1,2,width_ratios=[1.33,1])
ax=f.add_subplot(gr[0,0]); ax.set_aspect('equal')
for pts,col in zip(contours,colors):
 ax.add_patch(Polygon(pts,facecolor=col+'1d',edgecolor=col,lw=1.3,joinstyle='round',zorder=1))
for i,w in enumerate(e):
 ax.plot([-4.4*w[0],4.4*w[0]],[-4.4*w[1],4.4*w[1]],linestyle=(0,(3,3)),color='#9a9c96',lw=.72,zorder=0)
 end=[3.6,4.1,3.8][i]*w
 ax.annotate('',xy=end,xytext=end-.36*w,arrowprops=dict(arrowstyle='->',color='#585e59',lw=.9))
 dx,dy=[(.05,.13),(.03,.05),(-.38,.05)][i]
 ax.text(end[0]+dx,end[1]+dy,'$e_'+str(i+1)+'$',color='#343b36',fontsize=10)
ss=[(0,a),(0,b),(1,b),(1,1/np.linalg.norm(L@e[1])),(2,1/np.linalg.norm(L@e[2])),(2,a)]
for i,t in ss: ax.plot(*list(t*e[i]),'.',ms=2.7,color='#303434',zorder=5)
for lbl,xy,col in zip('ABC',[(1.36,-1.62),(1.60,2.13),(-1.85,.88)],colors):
 ax.text(*xy,'$'+lbl+'$',fontsize=14,color=col,ha='center',va='center')
ax.plot(0,0,'o',ms=2.8,color='#272b2a');ax.text(.10,-.40,'$O$',fontsize=9)
ax.set_xlim(-3.8,4.23);ax.set_ylim(-3.83,4.57);ax.set_axis_off()
tx=f.add_subplot(gr[0,1]);tx.set_axis_off();tx.set_xlim(0,1);tx.set_ylim(0,1)
tx.text(.04,.77,'Direction',size=10,color='#4c4d48');tx.text(.59,.77,'Order',size=10,color='#4c4d48')
for j,(word,y) in enumerate(zip(['CAB','ABC','BCA'],[.60,.43,.26])):
 tx.text(.14,y,'$e_'+str(j+1)+'$',fontsize=13,ha='center',va='center')
 for x,ch in zip([.53,.67,.81],word):
  tx.text(x,y,'$'+ch+'$',color=colors['ABC'.index(ch)],fontsize=13,ha='center',va='center',bbox=dict(boxstyle='round,pad=.15',edgecolor='#89948c',facecolor='#f5f6f1',linewidth=.65) if x==.67 else None)
tx.plot([.04,.89],[.72,.72],color='#c6c9c4',lw=.8)
for ext in ['pdf','png']:
 f.savefig(p/('figure-1.'+ext),dpi=185,bbox_inches='tight',pad_inches=.05,metadata={'Title':'A three-object core','CreationDate':None,'ModDate':None} if ext=='pdf' else {'Title':'A three-object core'})
