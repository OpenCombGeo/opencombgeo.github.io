"""Illustrate the two incident triangles of a saturation witness."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
P=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':12,'font.family':'DejaVu Sans','pdf.fonttype':42,'ps.fonttype':42})
n=12
theta=np.pi/2-2*np.pi*np.arange(n)/n
V=np.array([np.cos(theta),np.sin(theta)]).T
fig,ax=plt.subplots(figsize=(6,3.8))
Q=V[[0,2,5,9,0]]
ax.fill(Q[:,0],Q[:,1],color='#e5edf5',zorder=0)
W=np.vstack([V,V[0]])
ax.plot(W[:,0],W[:,1],color='#858585',lw=1.2)
ax.plot(Q[:,0],Q[:,1],color='#244b75',lw=2.2)
a,b=V[0],V[5]
ax.plot([a[0],b[0]],[a[1],b[1]],ls='--',lw=1.5,color='#b24c36')
ax.scatter(V[:,0],V[:,1],s=18,color='#333333',zorder=3)
for i,l in [(0,'$i$'),(2,'$a$'),(5,'$j$'),(9,'$b$')]:
    p=V[i]*1.17
    ax.text(*p,l,ha='center',va='center')
ax.set_xlim(-1.35,1.35); ax.set_ylim(-1.30,1.30); ax.set_aspect('equal'); ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(P/'figure-1.pdf',metadata={'Title':'Two complementary witnesses','Creator':'Matplotlib'})
fig.savefig(P/'figure-1.png',dpi=180,metadata={'Title':'Two complementary witnesses'})
