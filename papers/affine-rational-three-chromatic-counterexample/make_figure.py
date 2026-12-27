import json
from pathlib import Path
from itertools import product
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
ls=json.loads((p/'weights.json').read_text())['orbits']
fig=plt.figure(figsize=(7.1,2.7),layout='constrained')
ax=fig.add_subplot(121,projection='3d')
for a,b,c,w in ls:
    s=set()
    for x,y in [(a,b),(b,a)]:
        for i,j,k in product([-1,1],repeat=3):
            s.add((i*x/240,j*y/240,k*c*np.sqrt(83)/240))
    xs,ys,zs=np.array(list(s)).T
    ax.scatter(xs,ys,zs,s=3+28*w/50685,c='#1b777d' if w else '#aaaaaa',alpha=.67,linewidths=0)
ax.set_box_aspect((1,1,1));ax.view_init(elev=18,azim=30);ax.set_axis_off()
ax.set_title('Weighted shell',fontsize=11)
ax=fig.add_subplot(122)
x=np.arange(4)
ax.semilogy(x,[67831425,131646,13094,36],'-o',label='Tested',color='#1b777d')
ax.semilogy(x[:3],[9092,972,2],'-s',label='Retained',color='#c16730')
ax.scatter([3],[1],marker='s',facecolors='none',edgecolors='#c16730')
ax.annotate('0 retained',(3,1),xytext=(-10,12),textcoords='offset points',ha='right',fontsize=9)
ax.set_xticks(x,['2048','4096','8192','16384']);ax.set_xlabel('Grid denominator $m$')
ax.set_ylabel('Number of centers (log scale)');ax.set_ylim(.6,2e8);ax.grid(axis='y',alpha=.2);ax.legend(loc='upper right',fontsize=9,frameon=False)
for fmt in ('pdf','png'):fig.savefig(p/f'figure-1.{fmt}',dpi=150)
