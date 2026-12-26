#!/usr/bin/env python3
"""Draw a real schematic of the algebraic tangent chord identity."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
matplotlib.rcParams['pdf.fonttype']=42
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(figsize=(7.1,2.7),layout='constrained')
ax.set_aspect('equal')
t=np.linspace(-.12,2*np.pi,500)
ax.plot(np.cos(t),np.sin(t),color='#657477',lw=1.25)
h=.48;m=np.sqrt(1-h*h)
ax.plot([0,0],[0,1.14],ls='--',color='#8c9696',lw=1)
ax.plot([-1.18,1.18],[1,1],ls='--',color='#8c9696',lw=1)
ax.plot([-h,h],[m,m],color='#004646',lw=2.2)
ax.plot([0], [0],'.',color='#343434',ms=7)
ax.plot([0],[1],'.',color='#343434',ms=7)
ax.plot([-h,h],[m,m],'o',color='#004646',ms=5)
ax.text(.045,-.06,'$0$',fontsize=12,ha='left',va='top')
ax.text(.05,1.04,'$u$',fontsize=12,ha='left',va='bottom')
ax.text(-h-.24,m-.09,'$s_-(t)$',fontsize=12,ha='right',va='top')
ax.text(h+.24,m-.09,'$s_+(t)$',fontsize=12,ha='left',va='top')
ax.text(1.23,1.04,'direction $w\\in u^\\perp$',fontsize=11,ha='left',va='bottom')
ax.add_patch(FancyArrowPatch((-h,m-.31),(h,m-.31),arrowstyle='<->',mutation_scale=12,color='#004646',lw=1.3))
ax.text(0,m-.37,'$tw$',fontsize=12,ha='center',va='top',color='#004646',bbox={'facecolor':'white','edgecolor':'none','pad':0.5})
ax.text(1.22,.25,'$s_+(t)-s_-(t)=tw$',fontsize=15,ha='left',va='center',color='#004646')
ax.text(1.22,-.18,'$Q(s_+(t))=Q(s_-(t))=b$',fontsize=12,ha='left',va='center')
ax.set_xlim(-1.22,3.8);ax.set_ylim(-1.06,1.28);ax.axis('off')
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
