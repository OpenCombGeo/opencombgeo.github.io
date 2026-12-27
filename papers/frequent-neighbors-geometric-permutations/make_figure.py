"""Reproduce the two explanatory panels for three interlaced blocks."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from matplotlib import rcParams
rcParams.update({'font.family':'DejaVu Sans','font.size':9,'pdf.fonttype':42})
root=Path(__file__).resolve().parent
fig,(l,r)=plt.subplots(1,2,figsize=(7.85,2.4),gridspec_kw={'width_ratios':[1.15,.85]})
fig.subplots_adjust(left=.12,right=.99,top=.81,bottom=.22,wspace=.31)
cols=('#2c5668','#ad6528','#4d805d')
l.axvspan(2,3,color='#e6f0ed',zorder=0)
for i in range(3):
 y=2-i
 l.plot([.88,4.78],[y,y],color='#c4ccd0',lw=.8,zorder=1)
 for j in range(1,5):
  x=j+i/3
  l.plot([x,x],[y-.14,y+.14],color=cols[i],lw=2,zorder=2)
l.set_yticks([2,1,0],['block 0','block 1','block 2'])
l.set_xticks([1,2,3,4]);l.set_ylim(-.45,2.4);l.set_xlim(.85,4.85)
l.tick_params(axis='y',length=0,pad=3,labelsize=8);l.tick_params(axis='x',length=2,labelsize=8)
l.spines[['left','right','top']].set_visible(False);l.spines['bottom'].set_color('#9da8ad')
l.set_xlabel('coordinate thresholds',fontsize=8,labelpad=2)
l.set_title('Offsets interlace the three lists',loc='left',fontsize=10,fontweight='medium',pad=6)
r.set_aspect('equal')
r.add_patch(Rectangle((2,1),1,1,edgecolor=cols[0],facecolor='#e6f0ed',lw=1.5))
for i in (1,2):
 r.plot([2+i/3]*2,[1,2],color=cols[i],lw=1,ls='--' if i==1 else ':')
 r.plot([2,3],[1+i/3]*2,color=cols[i],lw=1,ls='--' if i==1 else ':')
for i in range(3):
 for j in range(3):
  r.plot(2+(i+.5)/3,1+(j+.5)/3,marker='o',ms=4,color='#283c46')
r.set_xlim(1.95,3.05);r.set_ylim(.95,2.05)
r.set_xticks([2,3]);r.set_yticks([1,2]);r.tick_params(length=0,pad=2,labelsize=8)
r.set_xlabel(r'$x$',fontsize=9,labelpad=-8);r.set_ylabel(r'$y$',fontsize=9,rotation=0,labelpad=-8)
r.spines[['left','right','top','bottom']].set_visible(False)
r.set_title('One pair, nine sign words',loc='center',fontsize=10,fontweight='medium',pad=6)
fig.savefig(root/'figure-1.pdf',bbox_inches='tight',pad_inches=.05,metadata={'Title':'Staggered threshold blocks','Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=215,bbox_inches='tight',pad_inches=.05)
