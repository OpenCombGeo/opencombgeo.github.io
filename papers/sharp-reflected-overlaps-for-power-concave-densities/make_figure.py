"""Reproduce the two explanatory diagrams. No input data are required."""
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).parent
ink='#253845';blue='#326389';teal='#087d74';mist='#bedfda'
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'axes.edgecolor':'#84949c','xtick.color':'#364a56','ytick.color':'#364a56','pdf.fonttype':42})
fig,(a,b)=plt.subplots(1,2,figsize=(8.1,2.55),gridspec_kw={'width_ratios':[1.12,1]})
for j,z in enumerate([.19,.33,.49,.67,.84]):
    L=1.65*(1-z)
    mid=.12+.21*L
    a.plot([mid-L/2,mid+L/2],[z,z],color=blue,lw=2.15,solid_capstyle='round')
    a.plot([mid],[z],'.',color=ink,ms=4.5)
    a.plot([1.62,1.62+L],[z,z],color=teal,lw=2.15,solid_capstyle='round')
    a.plot([1.62+L/2],[z],'.',color=ink,ms=4.5)
a.axvline(1.62,.10,.91,color=teal,lw=.8,ls=':')
a.text(.20,.01,'original levels',ha='center',color=blue);a.text(2.23,.01,'one endpoint aligned',ha='center',color=teal)
a.set(xlim=(-.55,3.10),ylim=(-.07,1.04),xticks=[],yticks=[.2,.5,.8],ylabel='height')
a.set_title('A. Equimeasurable intervals',loc='left',fontweight='semibold',fontsize=10,color=ink)
c=np.log(2.);v=2*c;t=np.linspace(0,v,601)
b.fill_between(t,0,np.minimum(np.exp(-t),np.exp(t-v)),color=mist)
u=np.linspace(0,2.13,400);b.plot(u,np.exp(-u),color=blue,lw=1.7)
u=np.linspace(-.48,v,400);b.plot(u,np.exp(u-v),color=teal,lw=1.7)
b.plot([0,0],[0,1],color=blue,lw=.8);b.plot([v,v],[0,1],color=teal,lw=.8)
b.plot([c,c],[0,.5],':',color=ink,lw=.8)
b.text(c,.18,'area ½',ha='center',color=ink)
b.set(xlim=(-.5,2.13),ylim=(0,1.07),xticks=[0,c,v],xticklabels=['0',r'$\log 2$',r'$2\log 2$'],yticks=[.5,1.],ylabel='density')
b.set_title('B. A least symmetric log-concave law',loc='left',fontweight='semibold',fontsize=10,color=ink)
fig.subplots_adjust(left=.066,right=.989,bottom=.18,top=.85,wspace=.31)
fig.savefig(p/'figure-1.pdf',metadata={'Title':'Level intervals and reflected exponential','Author':'Alexander Tolmachev'})
fig.savefig(p/'figure-1.png',dpi=180,facecolor='white');plt.close(fig)
