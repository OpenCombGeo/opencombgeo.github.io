"""Exact polygonal multiplicity diagrams for the two square covers."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Rectangle, Patch
p=Path(__file__).parent
matplotlib.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','mathtext.fontset':'cm','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(6.8,3.55))
fig.subplots_adjust(left=.06,right=.94,bottom=.18,top=.9,wspace=.31)
base='#dceae6'; triple='#89b5a7'; line='#254d47'
for ax in axs:
    ax.add_patch(Rectangle((-1,-1),2,2,facecolor=base,edgecolor='none'))
    ax.set_aspect('equal'); ax.set_xlim(-1.07,1.07); ax.set_ylim(-1.07,1.07)
    ax.set_xticks([-1,0,1]);ax.set_yticks([-1,0,1]);ax.tick_params(length=2.5,pad=2,labelsize=9)
    for spine in ax.spines.values():spine.set_visible(False)
    ax.add_patch(Rectangle((-1,-1),2,2,facecolor='none',edgecolor='#2a3c39',linewidth=1.3,zorder=6))
u=math.sqrt(2)-1; a=1-u
axs[0].add_patch(Polygon([(a,-1),(a,1),(1,0)],closed=True,facecolor=triple,edgecolor='none'))
axs[0].plot([a,a],[-1,1],color=line,lw=1.25,ls='--')
axs[0].plot([a,1,a],[1,0,-1],color=line,lw=1.25,ls='--')
axs[0].text(a-.045,.06,r'$x=1-u$',ha='right',va='center',fontsize=9)
axs[0].set_title('Three planks',fontweight='medium')
c=1+math.sqrt(2);t=1-1/c
for s in (-1,1):
    axs[1].add_patch(Polygon([(-1,s*t),(1,s*t),(0,s)],closed=True,facecolor=triple,edgecolor='none'))
    axs[1].plot([-1,1],[s*t,s*t],color=line,lw=1.25,ls='--')
    axs[1].plot([-1,0,1],[s*t,s,s*t],color=line,lw=1.25,ls='--')
axs[1].text(.03,t-.1,r'$y=t$',va='top',ha='left',fontsize=9)
axs[1].text(.03,-t+.1,r'$y=-t$',va='bottom',ha='left',fontsize=9)
axs[1].set_title('Four planks',fontweight='medium')
fig.legend(handles=[Patch(facecolor=base,label='Covered twice'),Patch(facecolor=triple,label='Covered three times')],loc='lower center',bbox_to_anchor=(.5,.025),ncol=2,frameon=False)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Three-plank and four-plank double covers of a square'})
fig.savefig(p/'figure-1.png',dpi=180)
