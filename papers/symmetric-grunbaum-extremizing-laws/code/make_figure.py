"""Reproducible schematic of median tail replacement; no computed optimizer."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch
from datetime import datetime, timezone
root=Path(__file__).resolve().parents[1]
plt.rcParams.update({'font.size':10,'mathtext.fontset':'stix','font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'axes.spines.left':False,'axes.spines.bottom':False,'pdf.fonttype':42})
fig,axs=plt.subplots(2,1,figsize=(6.3,2.7),sharex=True)
x=np.array([-2.8,-1.7,-.85,-.35,0,.4,.85,1.3,2.3]);p=np.array([.04,.045,.08,.105,.25,.19,.16,.09,.04]);L=1.5
p=p/p.sum();tail=np.abs(x)>L
core='#286875';outer='#bb613d'
for ax,rep in zip(axs,[False,True]):
 ax.axhline(0,color='#586069',lw=.8);ax.axvspan(-L,L,color='#edf5f5');ax.axvline(-L,color='#729297',ls='--',lw=.7);ax.axvline(L,color='#729297',ls='--',lw=.7)
 q=p.copy()
 if rep:q[4]+=q[tail].sum();q[tail]=0
 for xx,yy,is_tail in zip(x,q,tail):
  if yy:
   color=outer if is_tail else core
   ax.vlines(xx,0,yy,color=color,lw=1.8);ax.plot(xx,yy,'o',color=color,ms=4.5)
 ax.set_ylim(-.023,.46);ax.set_yticks([]);ax.set_xlim(-3.25,3.0);ax.text(-3.18,.39,'Original law' if not rep else 'Tail-replaced law',weight='medium',color='#263a3c')
 if not rep:
  for xx in [-2.8,2.3]:
   ax.add_patch(FancyArrowPatch((xx,.09),(0,.32),arrowstyle='-|>',mutation_scale=9,connectionstyle='arc3,rad=-.12' if xx<0 else 'arc3,rad=.12',color=outer,lw=.8,alpha=.8))
axs[-1].set_xticks([-L,0,L],['$-L$','median $0$','$L$']);axs[-1].tick_params(axis='x',length=0,pad=1)
axs[0].tick_params(axis='x',length=0)
fig.subplots_adjust(left=.055,right=.98,top=.98,bottom=.12,hspace=.09)
fig.savefig(root/'figures/tail-replacement.pdf',metadata={'Title':'Median tail replacement schematic','CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Title':'Median tail replacement schematic'})
