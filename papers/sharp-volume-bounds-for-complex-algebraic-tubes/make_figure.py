"""Generate Figure 1. Analytic illustration; no numerical claim depends on it."""
import os
os.environ['MPLBACKEND']='Agg'
import numpy as np
from scipy.stats import binom
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from pathlib import Path
w=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.8,'pdf.fonttype':42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.4),gridspec_kw={'width_ratios':[1,1.42]})
fig.subplots_adjust(left=.075,bottom=.22,right=.98,top=.95,wspace=.31)
teal='#006966'; ink='#27363A'; gray='#687A7A'
p,q=.22,.14
ax.add_patch(Polygon([(0,0),(1,0),(0,1)],facecolor='#e7e9e3',edgecolor=ink,lw=1))
ax.add_patch(Polygon([(p,q),(1-q,q),(p,1-p)],facecolor='#84b6a9',edgecolor=teal,lw=1.2))
ax.plot([p,p],[0,q],':',color=teal,lw=1);ax.plot([0,p],[q,q],':',color=teal,lw=1)
ax.set(xlim=(0,1.02),ylim=(0,1.02),aspect='equal',xlabel=r'$|z_1|^2$',ylabel=r'$|z_2|^2$')
ax.set_xticks([0,p,1],['0','0.22','1']);ax.set_yticks([q,1],['0.14','1'])
ax.text(.42,.29,'missed',ha='center',color='#143d35',fontsize=8)
s=np.linspace(0,1,600);cut=.3
for k,c,style in [(10,'#80928b','-.'),(60,'#4e6465','--'),(240,teal,'-')]:
    bx.plot(s,binom.sf(int(np.ceil(k*cut))-1,k,s),color=c,ls=style,lw=1.6,label=rf'$k={k}$')
bx.axvline(cut,color='#9b7564',ls=':',lw=1);bx.set(xlim=(0,1),ylim=(-.015,1.025),xlabel='squared chordal distance',ylabel='weight tail')
bx.set_xticks([0,.3,.6,1]);bx.set_yticks([0,.5,1]);bx.legend(loc='lower right',frameon=False,fontsize=7.5)
for axes in (ax,bx): axes.tick_params(labelsize=8,colors=ink,direction='out',length=3)
fig.savefig(w/'figure-1.pdf',metadata={'Title':'Uncovered simplex and projection weight concentration','Creator':'OpenCombGeo','CreationDate':None,'ModDate':None});fig.savefig(w/'figure-1.png',dpi=180,facecolor='white')
