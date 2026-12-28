"""Schematic only: reproduce PDF/PNG figure; no numerical evidence is used."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
import numpy as np
import datetime
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':9,'mathtext.fontset':'dejavuserif','pdf.fonttype':42})
fig,axes=plt.subplots(1,2,figsize=(8.5,3.2),gridspec_kw={'width_ratios':[1,1.3]})
blue='#236b8e';red='#bd4c49'; gray='#61727d'; teal='#1d766c'
ax=axes[0]; ax.set_aspect('equal'); ax.axis('off'); ax.set_xlim(-1.72,1.72);ax.set_ylim(-1.72,1.72)
ax.add_patch(Circle((0,0),1.48,fill=False,lw=1,color='#88939b'))
ax.plot([-1.48,1.48],[0,0],ls='--',color=gray,lw=1,alpha=.7)
centers=[(-.70,0),(.70,0)]
for j,(x,y) in enumerate(centers):
 ax.add_patch(Circle((x,y),.30,fill=False,lw=1,ls=':',color=red))
 ax.add_patch(Circle((x,y),.21,facecolor='#f6d5d3',edgecolor=red,lw=1.1,alpha=.85))
 for dx,dy in [(-.06,.02),(.045,-.055),(.06,.06)]:
  ax.add_patch(Rectangle((x+dx-.029,y+dy-.029),.058,.058,facecolor=red,edgecolor='none'))
 ax.text(x-.02,-.40 if j==0 else .40,r'$B$' if j==0 else r'$-B$',ha='center',va='center',color=red)
# Deflect antipodally (upper around left, lower around right).
for x0,x1 in [(-1.48,-1.0),(-.40,.40),(1.0,1.48)]: ax.plot([x0,x1],[0,0],color=blue,lw=2)
for (x,y),sign in zip(centers,[1,-1]):
 t=np.linspace(np.pi,0,120);ax.plot(x+.30*np.cos(t),sign*.30*np.sin(t),color=blue,lw=2)
ax.annotate(r'$\Sigma$',xy=(-.7,.3),xytext=(-.27,1.02),arrowprops={'arrowstyle':'->','color':blue,'lw':.8},color=blue,ha='center')
ax.text(0,1.56,'Antipodal equator deformation',ha='center',va='bottom',weight='medium')
ax.text(0,-1.63,'One odd-degree boundary',ha='center',color=gray)
ax=axes[1];ax.set_aspect('equal');ax.axis('off');ax.set_xlim(-2.2,2.2);ax.set_ylim(-1.5,1.63)
for x,sign in [(-1.10,'+'),(1.10,'-')]:
 ax.add_patch(Circle((x,0),.88,facecolor='#eef5f7',edgecolor=blue,lw=1.1))
 ax.add_patch(Circle((x,0),.64,facecolor='white',edgecolor=blue,lw=.9,ls='--'))
 ax.add_patch(Circle((x,0),.39,facecolor='#fbe9e8',edgecolor=red,lw=1.2))
 for dx,dy in ([(-.07,.03),(.06,.08),(.10,-.06)] if sign=='+' else [(-.08,-.06),(.02,.07)]):
  ax.add_patch(Rectangle((x+dx-.045,dy-.045),.09,.09,facecolor=red,edgecolor='none'))
 ax.text(x,-.23,rf'$E_{{{sign}}}$',ha='center',va='center',color=red)
 ax.text(x,1.07,rf'Chart ${sign}$',ha='center',va='center')
ax.annotate('odd degree',xy=(-1.1,.39),xytext=(-.55,1.30),arrowprops={'arrowstyle':'->','color':red,'lw':.8},color=red,ha='center')
ax.text(0,-1.06,r'Radial extension, then homotopy to $(Q(u),Q(-u))$',ha='center',color=gray,fontsize=8)
ax.text(0,1.51,'One transported local defect',ha='center',va='bottom',weight='medium')
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.03,wspace=.07)
meta={'Title':'Local odd-degree defect, schematic','Creator':'Matplotlib','CreationDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc),'ModDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc)}
fig.savefig(p/'figure-1.pdf',metadata=meta,bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},bbox_inches='tight',pad_inches=.05)
