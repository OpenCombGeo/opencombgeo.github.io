"""Illustrate two-column shortening of the Sylvester Hadamard matrix H_8."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Rectangle
P=Path(__file__).resolve().parents[1]
H=np.array([[1]])
for _ in range(3): H=np.block([[H,H],[H,-H]])
assert H.shape==(8,8) and np.array_equal(H@H.T,8*np.eye(8))
H=H[np.argsort(-H[:,1],kind='stable')]
Z=H[:,2:]
assert np.sum(Z[:1]!=Z[1],axis=1)[0]==4
assert np.sum(Z[:1]!=Z[4],axis=1)[0]==3
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(7.1,2.4))
ax.set_aspect('equal')
for i in range(8):
 for j in range(8):
  x=j+(0.26 if j>=2 else 0)
  y=7-i+(0.10 if i<4 else 0)
  c=('#9ba3a8' if H[i,j]>0 else '#e4e6e8') if j<2 else ('#3e7397' if H[i,j]>0 else '#f0d7b6')
  ax.add_patch(Rectangle((x,y),.9,.9,facecolor=c,edgecolor='white',linewidth=.6))
  ax.text(x+.45,y+.45,'+' if H[i,j]>0 else '−',ha='center',va='center',color='white' if H[i,j]>0 else '#3a3b3c',fontsize=8)
ax.text(.95,8.43,'Delete',ha='center',fontsize=8,color='#50575a')
ax.text(5.2,8.43,'Retain',ha='center',fontsize=9)
ax.plot([0,1.9],[8.18,8.18],color='#606060',lw=.8)
ax.plot([2.26,8.16],[8.18,8.18],color='#606060',lw=.8)
ax.text(-.5,6.1,'A',ha='center',va='center',weight='bold',color='#25516d')
ax.text(-.5,1.9,'B',ha='center',va='center',weight='bold',color='#25516d')
ax.text(9.0,6.4,'Same group',ha='left',va='center',weight='bold')
ax.text(9.0,5.25,'4 different signs',ha='left',va='center')
ax.text(9.0,2.8,'Opposite groups',ha='left',va='center',weight='bold')
ax.text(9.0,1.65,'3 different signs',ha='left',va='center')
ax.set_xlim(-1,15);ax.set_ylim(-.12,9.1);ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(P/'figures/hadamard-shortening.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(P/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05,metadata={'Software':'OpenCombGeo'})
