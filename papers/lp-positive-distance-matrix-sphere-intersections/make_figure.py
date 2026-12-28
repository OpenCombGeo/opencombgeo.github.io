"""Illustrate an exact coordinate-center example; not a numerical proof."""
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
from datetime import datetime, timezone

fig,(ax,bx)=plt.subplots(1,2,figsize=(7.6,3.55),gridspec_kw={'width_ratios':[1,1]},layout='constrained')
# For b1=1 and D=[[0,1,1],[1,0,2],[1,2,0]], Schur algebra yields this exact PD disk.
ax.add_patch(Circle((2,2),2,fc='#cae7d8',ec='#247956',lw=1.5))
ax.scatter(34/27,20/27,color='#174763',s=47,zorder=3)
ax.annotate(r'$b_2=34/27,\ b_3=20/27$',(34/27,20/27),(.67,.16),fontsize=8.5,arrowprops={'arrowstyle':'->','color':'#174763'},ha='left')
ax.text(2.1,2.1,r'$M(b)\succ0$',ha='center',color='#1c6549',fontsize=11)
ax.set(xlim=(0,4.2),ylim=(0,4.2),xlabel=r'$b_2$',ylabel=r'$b_3$',title=r'Definite data, $b_1=1$')
ax.set_aspect('equal')
ax.spines[['top','right']].set_visible(False)
# Exact quotient fiber |x3|^3+|x4|^3=2/3, drawn radially.
t=np.linspace(0,2*np.pi,1000); r=((2/3)/(np.abs(np.cos(t))**3+np.abs(np.sin(t))**3))**(1/3)
bx.plot(r*np.cos(t),r*np.sin(t),color='#247956',lw=2)
for theta in [0.23,1.57,2.62,3.65,5.25]:
 rr=((2/3)/(abs(np.cos(theta))**3+abs(np.sin(theta))**3))**(1/3)
 bx.plot([0,rr*np.cos(theta)],[0,rr*np.sin(theta)],color='#8596a7',ls='--',lw=1)
 bx.scatter([rr*np.cos(theta)],[rr*np.sin(theta)],color='#174763',s=24,zorder=3)
bx.axhline(0,color='#c1c8cc',lw=.8);bx.axvline(0,color='#c1c8cc',lw=.8)
bx.scatter([0],[0],color='#4b5964',s=20,zorder=3)
bx.text(.04,-.11,r'$0$',fontsize=9,color='#4b5964')
bx.set(xlim=(-1.05,1.05),ylim=(-1.05,1.05),xlabel=r'$x_3$',ylabel=r'$x_4$',title='One point per quotient ray')
bx.set_aspect('equal')
bx.spines[['top','right']].set_visible(False)
meta={'Creator':'OpenCombGeo','CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)}
fig.savefig('figure-1.pdf',metadata=meta);fig.savefig('figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
