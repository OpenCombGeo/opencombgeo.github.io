"""Reproduce the two-disk overlap and the quartic multiplier in Figure 1."""
from pathlib import Path
import os
os.environ['MPLBACKEND']='Agg'
import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
w=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.linewidth':.8,'pdf.fonttype':42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(7.1,2.4),gridspec_kw={'width_ratios':[1,1.52]})
fig.subplots_adjust(left=.01,bottom=.2,right=.986,top=.95,wspace=.31)
teal='#006966'; ink='#27363A'; gray='#687A7A'
tau=.5
star=(1-tau*tau)/np.sqrt(1+tau*tau)
x0=(star*star+1-tau*tau)/(2*star); h=np.sqrt(1-x0*x0)
base=Circle((0,0),1,edgecolor=ink,facecolor='#f6f7f3',lw=1.1);ax.add_patch(base)
lens=Circle((star,0),tau,edgecolor='none',facecolor='#98c8b7');ax.add_patch(lens);lens.set_clip_path(base)
ax.add_patch(Circle((star,0),tau,edgecolor=teal,facecolor='none',lw=1.3))
ax.plot([x0,x0],[-h,h],color=gray,lw=1,ls='--');ax.plot([0,star],[0,0],color=ink,lw=.8);ax.scatter([0,star],[0,0],s=[12,12],color=ink,zorder=3);ax.scatter([x0,x0],[-h,h],s=11,color=teal,zorder=4)
ax.text(star/2,-.16,r'$s_*$',ha='center',color=ink);ax.text(-.48,.45,'unit disk',ha='center',color=ink,fontsize=8)
ax.set(xlim=(-1.08,1.25),ylim=(-1.04,1.06),aspect='equal');ax.axis('off')
s=np.linspace(.50016,1.49984,650);t=(s*s+1-tau*tau)/(2*s);h2=np.maximum(0,1-t*t);m=-h2*((1+tau*tau)*s*s-(1-tau*tau)**2)/(tau*tau*s*s)
bx.plot(s,m,color=teal,lw=2);bx.axhline(0,color=ink,lw=.75);bx.axvline(star,color=gray,ls=':',lw=.9);bx.scatter([star],[0],s=22,color=teal,zorder=4)
bx.set(xlim=(.5,1.5),xlabel='translation scale',ylabel=r'$M_4(s)-1$')
bx.set_xticks([.5,star,1,1.5],['0.5',r'$s_*$','1','1.5']);bx.tick_params(labelsize=8,colors=ink,direction='out',length=3)
fig.savefig(w/'figure-1.pdf',metadata={'Title':'Proper overlap and the quartic crossing','Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(w/'figure-1.png',dpi=180,facecolor='white')
