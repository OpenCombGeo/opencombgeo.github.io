"""Reproduce the diameter pairs and the six disjoint weighted replacements."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','pdf.fonttype':42,'font.size':9})
fig,axs=plt.subplots(1,2,figsize=(7.1,2.52),constrained_layout=True)
teal='#075951'; brown='#a74a25'; grey='#738188'
d=np.array([[np.cos(w),np.sin(w)] for w in [np.pi/2,np.pi/2+2*np.pi/3,np.pi/2+4*np.pi/3]])
R,r=.55,.45;ax=axs[0]
ax.set_title('(a) Three diameter pairs',loc='left',fontsize=11)
ax.plot(*np.vstack([R*d,R*d[0]]).T,color=teal,lw=1,ls='--',alpha=.8)
for v in d:
 ax.plot([-r*v[0],R*v[0]],[-r*v[1],R*v[1]],color=grey,lw=1.1)
ax.scatter(*(R*d).T,s=36,c=teal,zorder=3)
ax.scatter(*(-r*d).T,s=37,facecolors='white',edgecolors=brown,linewidths=1.45,zorder=3)
ax.scatter(0,0,s=10,c='#253138',zorder=4)
ax.set(xlim=(-.64,.64),ylim=(-.54,.64),aspect='equal');ax.axis('off')
ax=axs[1];ax.set_title('(b) The sixteen product labels',loc='left',fontsize=11)
sel={}
for j in range(1,4):
 for i in [0,j]:sel[i,j]=(r'$C_'+str(j)+'$',teal,'#e3eeeb')
for l in range(1,4):
 i=l%3+1
 for j in [0,l]:sel[i,j]=(r'$R_'+str(l)+'$',brown,'#f6ebe4')
for i in range(4):
 for j in range(4):
  s,c,b=sel.get((i,j),('·',grey,'#fff'))
  ax.add_patch(Rectangle((j-.5,i-.5),1,1,edgecolor='#939e9e',facecolor=b,lw=.75))
  ax.text(j,i,s,ha='center',va='center',fontsize=12,color=c)
ax.set(xlim=(-.55,3.55),ylim=(3.55,-.55),aspect='equal',xticks=range(4),yticks=range(4),xlabel='column',ylabel='row')
for sp in ax.spines.values():sp.set_visible(False)
ax.tick_params(length=0,pad=2)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)

