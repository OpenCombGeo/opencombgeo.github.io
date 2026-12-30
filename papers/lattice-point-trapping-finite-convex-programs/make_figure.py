"""Deterministic pedagogical diagram; no numerical proof dependency."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle,Polygon,FancyArrowPatch
import numpy as np
import os,datetime
P=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.titlesize':11,'mathtext.fontset':'dejavusans','pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.1,3.05),gridspec_kw={'width_ratios':[1.15,1]},layout='constrained')
s=1.8; ax=axs[0]; ax.set_aspect('equal')
ax.set_xlim(-.48,2.28);ax.set_ylim(-.48,2.28);ax.axis('off');ax.set_title('Fundamental tile and covered sides')
ax.add_patch(Polygon([(0,0),(s,0),(s,s)],facecolor='#e5f1ed',edgecolor='none'))
ax.add_patch(Polygon([(0,0),(0,s),(s,s)],facecolor='#e7edf7',edgecolor='none'))
for x in [0,s]:
 for y in [0,s]:
  ax.add_patch(Circle((x,y),1,facecolor='#7bafa7',edgecolor='#26736a',lw=1,alpha=.27))
  ax.plot(x,y,'o',color='#225f57',ms=4.5,zorder=4)
ax.plot([0,s],[0,s],lw=2.2,color='#ba6130',zorder=3)
ax.plot([0,s,s,0,0],[0,0,s,s,0],color='#153e39',lw=2.4,zorder=4)
ax.text(1.40,.41,'$A$',ha='center',va='center',fontsize=12,color='#213a34')
ax.text(.40,1.40,'$B$',ha='center',va='center',fontsize=12,color='#213a34')
ax.plot([s/2],[s/2],'o',color='#ba6130',ms=4,zorder=5)
ax.annotate('uncovered\ncenter',xy=(.9,.9),xytext=(1.61,1.19),ha='center',va='center',fontsize=8.5,arrowprops=dict(arrowstyle='-',color='#774421',lw=.8),zorder=6,bbox=dict(facecolor='white',edgecolor='none',alpha=.9,pad=1.5))
ax.text(.9,-.22,'side $9/5$',ha='center',va='center',fontsize=9,bbox=dict(facecolor='white',edgecolor='none',alpha=.9,pad=1.5))
ax=axs[1];ax.set_title('Quotient adjacency graph');ax.set_xlim(-.23,1.23);ax.set_ylim(-.55,.55);ax.axis('off')
for u,rad,label,col,style,dy in [(0,.72,'$(1,0)$','#557a77','--',.31),(1,0,'$(0,0)$','#ba6130','-',.08),(2,-.72,'$(0,-1)$','#557a77','--',-.31)]:
 ax.add_patch(FancyArrowPatch((.07,0),(.93,0),arrowstyle='-|>',mutation_scale=12,connectionstyle=f'arc3,rad={rad}',linestyle=style,color=col,lw=2 if u==1 else 1.4))
 # Arc3 bends positive radius downward when u->v; locate labels accordingly.
 if u==0:dy=-.34
 elif u==2:dy=.34
 ax.text(.5,dy,label,color=col,ha='center',va='center',bbox=dict(facecolor='white',edgecolor='none',pad=1.0),fontsize=10)
for x,t in [(0,'A'),(1,'B')]:
 ax.add_patch(Circle((x,0),.075,color='#205d55',zorder=5));ax.text(x,0,t,color='white',ha='center',va='center',fontsize=10,zorder=6)
ax.text(.5,-.51,'solid: retained tree edge   dashed: covered facet',ha='center',va='bottom',fontsize=8.2,color='#273d39')
# Matplotlib metadata fixed by SOURCE_DATE_EPOCH; explicitly bind the date too.
when=datetime.datetime.fromtimestamp(int(os.environ.get('SOURCE_DATE_EPOCH','1798588800')),datetime.timezone.utc)
fig.savefig(P/'figure-1.pdf',metadata={'CreationDate':when,'ModDate':when,'Title':'Fundamental tile certificate'})
fig.savefig(P/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo figure generator'})
