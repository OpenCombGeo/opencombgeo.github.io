"""Draw an explanatory schematic of variable support and phase fibres."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(7,2.4)); ax.set(xlim=(0,12),ylim=(-0.25,4)); ax.axis('off')
ink='#223642'; teal='#08776b'; gray='#d8e6e5'
for j,k in enumerate([2,4,3]):
    row=[1]*k+[0]*(5-k)
    for i,b in enumerate(row):
        ax.scatter(0.65+0.38*i,2.8-0.64*j,s=90, c=teal if b else gray,edgecolors=ink,linewidths=.5)
    ax.text(2.65,2.8-.64*j,fr'$|S|={k}$',va='center',fontsize=10,color=ink)
ax.text(1.45,3.55,'Labelled supports',ha='center',fontsize=11,weight='bold',color=ink)
ax.add_patch(FancyArrowPatch((3.45,2),(4.5,2),arrowstyle='-|>',mutation_scale=12,color=ink))
for j,(k,r) in enumerate([(2,.40),(4,.55),(3,.47)]):
    cx=5.1+j*.95; cy=2; theta=2*np.pi*np.arange(8+2*j)/(8+2*j)
    ax.plot(cx+r*np.cos(np.linspace(0,2*np.pi,100)),cy+r*np.sin(np.linspace(0,2*np.pi,100)),color=gray,lw=1.5)
    ax.scatter(cx+r*np.cos(theta),cy+r*np.sin(theta),s=12,color=teal)
    ax.text(cx,1.08,fr'$24\cdot {k}^3$',fontsize=9,ha='center',color=ink)
ax.text(6.05,3.55,'Phase labels (schematic)',ha='center',fontsize=11,weight='bold',color=ink)
ax.add_patch(FancyArrowPatch((7.65,2),(8.6,2),arrowstyle='-|>',mutation_scale=12,color=ink))
for j,(c,y,r) in enumerate([(10.15,2.8,.56),(10.15,1.9,.45),(10.15,.85,.66)]):
    theta=np.pi*np.arange(8)/4; ax.plot(c+r*np.cos(np.linspace(0,2*np.pi,100)),y+.26*np.sin(np.linspace(0,2*np.pi,100)),color=gray,lw=1.5)
    ax.scatter(c+r*np.cos(theta),y+.26*np.sin(theta),s=12,color=teal)
ax.text(10.15,3.55,'Distinct circle polygons',ha='center',fontsize=11,weight='bold',color=ink)
ax.text(6,-.05,'Each nonempty support contributes a cubic number of labelled phases; repeated complex lines are regrouped.',ha='center',fontsize=9,color=ink)
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.01)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None}); fig.savefig(p/'figure-1.png',dpi=180)
