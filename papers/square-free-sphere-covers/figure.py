"""Draw the six paired Voronoi regions of the regular icosahedron."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
p=Path(__file__).parent
phi=(1+5**.5)/2
U=np.array([(0,1,phi),(0,1,-phi),(1,phi,0),(1,-phi,0),(phi,0,1),(phi,0,-1)])/(1+phi**2)**.5
lon=np.linspace(-np.pi,np.pi,721); lat=np.linspace(-np.pi/2,np.pi/2,361)
theta,eta=np.meshgrid(lon,lat)
V=np.stack([np.cos(eta)*np.cos(theta),np.cos(eta)*np.sin(theta),np.sin(eta)],axis=-1)
C=np.argmax(np.abs(V@U.T),axis=-1)
colors=['#86c7bc','#f0c98e','#c5b6dd','#9cbde0','#f0a8a6','#a7c28c']
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':11,'pdf.fonttype':42})
fig=plt.figure(figsize=(8,4.7))
ax=fig.add_subplot(111,projection='mollweide')
ax.pcolormesh(theta,eta,C,cmap=ListedColormap(colors),vmin=-.5,vmax=5.5,shading='auto',rasterized=True)
for j,u in enumerate(U):
    for v in [u,-u]:
        lam=np.arctan2(v[1],v[0]);lati=np.arcsin(v[2])
        ax.scatter(lam,lati,s=40,facecolor='white',edgecolor='#263f45',linewidth=.9,zorder=3)
        ax.text(lam,lati,str(j+1),ha='center',va='center',fontsize=6.5,color='#263f45',zorder=4)
ax.set_xticklabels([]);ax.set_yticklabels([]);ax.grid(color='white',alpha=.5,lw=.55)
ax.spines['geo'].set_color('#577878');ax.spines['geo'].set_linewidth(.8)
fig.tight_layout(pad=.4)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo original mathematical diagram'})
fig.savefig(p/'figure-1.png',dpi=180)
