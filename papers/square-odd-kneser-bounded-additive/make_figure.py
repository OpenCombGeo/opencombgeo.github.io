"""Illustrate the two translation-cycle obstructions. No computed proof input."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch,Circle
import numpy as np
import os
from pathlib import Path
os.chdir(Path(__file__).resolve().parent)
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'mathtext.fontset':'dejavusans','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(10,3.35),gridspec_kw={'width_ratios':[1,1.4]})
ink='#344054'; blue='#346a96'; amber='#b77b28'; gray='#a5a9ae'
ax=axs[0]; ax.set_aspect('equal'); ax.axis('off');
coords=np.array([(np.cos(np.pi/2-j*np.pi/3),np.sin(np.pi/2-j*np.pi/3)) for j in range(6)])
for j,p in enumerate(coords):
 q=coords[(j+1)%6]
 # Arc labels are alternating parities; choose outward normal toward midpoint.
 v=q-p; u=v/np.linalg.norm(v); normal=np.array([-u[1],u[0]])
 ax.add_patch(FancyArrowPatch(p+0.12*u,q-0.12*u,arrowstyle='-|>',mutation_scale=12,linewidth=1.5,color=blue if j%2==0 else amber))
 pos=(p+q)/2+0.20*normal
 ax.text(*pos, 'even' if j%2==0 else 'odd', color=blue if j%2==0 else amber, fontsize=9,ha='center',va='center')
 ax.add_patch(Circle(p,.085,facecolor='white',edgecolor=ink,lw=1.5,zorder=3))
ax.text(0,0.10,r'$x\mapsto x+\delta$',ha='center',fontsize=12,color=ink)
ax.text(0,-.17,r'$f_x-f_{x-\delta}$ odd',ha='center',fontsize=10,color=ink)
ax.set_xlim(-1.5,1.5);ax.set_ylim(-1.35,1.4);ax.set_title('(a) Alternating flow parity',fontweight='medium',pad=6)
ax=axs[1];ax.set_aspect('equal');ax.axis('off')
# Four full cosets, one of them with two omitted labels. Each triangle is a translation cycle of order 3.
positions=[(0,1.82),(2.05,1.82),(0,-.07),(2.05,-.07)]
for idx,(cx,cy) in enumerate(positions):
 p=[np.array((cx,cy+.48)),np.array((cx+.48,cy-.34)),np.array((cx-.48,cy-.34))]
 for j in range(3):
  q=p[(j+1)%3];v=(q-p[j])/np.linalg.norm(q-p[j]);
  ax.add_patch(FancyArrowPatch(p[j]+.105*v,q-.105*v,arrowstyle='-|>',mutation_scale=10,color=gray if idx==0 else blue,linewidth=1.35,linestyle='--' if idx==0 else '-'))
 for j,xy in enumerate(p):
  removed=idx==0 and j<2
  ax.add_patch(Circle(xy,.075,facecolor='white',edgecolor=gray if removed else ink,lw=1.3,zorder=3))
  if removed:ax.plot([xy[0]-.065,xy[0]+.065],[xy[1]-.065,xy[1]+.065],color='#a83f37',lw=1.5,zorder=4);ax.plot([xy[0]-.065,xy[0]+.065],[xy[1]+.065,xy[1]-.065],color='#a83f37',lw=1.5,zorder=4)
 ax.text(cx,cy-.75,('$v='+['00','01','10','11'][idx]+'$')+(' (two deleted)' if idx==0 else ''),ha='center',fontsize=9.4,color=ink)
ax.set_xlim(-1.05,3.05);ax.set_ylim(-1.0,2.52);ax.set_title('(b) Intact odd cycles',fontweight='medium',pad=6)
fig.subplots_adjust(left=.025,right=.98,bottom=.06,top=.89,wspace=.10)
fig.savefig('figure-1.pdf',metadata={'Title':'Translation-cycle obstructions','Author':'Alexander Tolmachev','Creator':'Matplotlib'})
fig.savefig('figure-1.png',dpi=180)
plt.close(fig)
