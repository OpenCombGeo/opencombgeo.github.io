from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(7.1,2.1))
cuts=[0,.24,.49,.75,1]
for j,(a,b) in enumerate(zip(cuts,cuts[1:]),1):
    ax.axvspan(a,b,color=('#eaf3f8' if j%2 else '#f7ede4'),alpha=.95)
    ax.text((a+b)/2,1.58,rf'$I_{j}$',ha='center',va='center',fontsize=12)
for b in cuts:
    ax.axvline(b,color='#888888',lw=.8,ls='--')
for y in [1,0]:
    ax.hlines(y,0,1,color='#34495e',lw=.8)
for y,pts,c in [(1,[0,.06,.12,.19,.55,.63,.69,1],'#226387'),(0,[0,.30,.34,.40,.45,.81,.88,.95,1],'#b25b2c')]:
    ax.scatter(pts,[y]*len(pts),s=29,c=c,zorder=4,edgecolor='white',linewidth=.4)
ax.text(-.035,1,'$A$',va='center',ha='right',fontsize=12,color='#226387')
ax.text(-.035,0,'$B$',va='center',ha='right',fontsize=12,color='#b25b2c')
for j,b in enumerate(cuts):
    txt='$0$' if j==0 else '$\\pi$' if j==len(cuts)-1 else rf'$a_{j}$'
    ax.text(b,-.42,txt,ha='center',va='center',fontsize=10)
ax.set_xlim(-.09,1.04);ax.set_ylim(-.62,1.94);ax.axis('off')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.03)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.03)

