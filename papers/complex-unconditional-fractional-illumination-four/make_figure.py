"""Reproduce the scale/order schematic. No numerical data or optimizer."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from datetime import datetime, timezone
from math import *
p=Path(__file__).parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False})
fig,(a,b)=plt.subplots(2,1,figsize=(8.0,3.8),gridspec_kw={'height_ratios':[1.1,1.]})
blue='#2a668b'; orange='#d48630'; pale='#e6ecef'; gray='#59626a'; green='#30775c'
a.set_xlim(0,10);a.set_ylim(-.48,1);a.axis('off')
a.annotate('',xy=(9.85,.1),xytext=(.15,.1),arrowprops=dict(arrowstyle='->',color=gray,lw=1.2))
a.text(.12,-.10,'small moduli',color=gray,va='top',ha='left');a.text(9.80,-.10,'large moduli',color=gray,va='top',ha='right')
for x1,x2,j in [(1.0,2.1,3),(3.25,4.35,2),(5.6,6.7,1)]:
 a.add_patch(Rectangle((x1,.045),x2-x1,.11,color=pale,zorder=1));a.plot([x1,x1],[.02,.18],color=gray,lw=.8);a.plot([x2,x2],[.02,.18],color=gray,lw=.8)
 a.text(x1,.21,rf'$\tau_{j}$',ha='center',color=gray);a.text(x2,.21,rf'$\delta_{j}$',ha='center',color=gray)
a.scatter([.65,3.8,7.95,9.20],[.1]*4,s=40,zorder=4,c=[blue,orange,blue,blue],edgecolors='white',linewidths=.6)
a.text(3.8,.60,'one gap occupied',ha='center',color=orange,fontweight='bold')
a.annotate('',xy=(3.8,.19),xytext=(3.8,.50),arrowprops={'arrowstyle':'->','color':orange,'lw':1.0})
a.text(6.15,.61,'good gap',ha='center',color=green,fontweight='bold')
a.annotate('',xy=(6.15,.16),xytext=(6.15,.50),arrowprops={'arrowstyle':'->','color':green,'lw':1.0})
a.text(.15,.83,'Magnitude scales (schematic)',fontweight='bold')
b.set_xlim(0,10);b.set_ylim(-.45,1.3);b.axis('off')
b.text(.15,1.13,'Order of coordinate amplitudes',fontweight='bold')
centers=[2.0,4.0,6.0,8.0]; names=[r'$i_1$',r'$j$',r'$i_2$',r'$i_3$']
for xc,n,c in zip(centers,names,[blue,orange,blue,blue]):
 b.add_patch(Rectangle((xc-.55,.20),1.1,.48,fc=c,ec='none'))
 b.text(xc,.44,n,color='white',ha='center',va='center',fontsize=13)
b.annotate('',xy=(9.35,.04),xytext=(.65,.04),arrowprops={'arrowstyle':'->','color':gray,'lw':1.1})
b.text(.64,-.10,'large',ha='left',va='top',color=gray);b.text(9.35,-.10,'small',ha='right',va='top',color=gray)
b.plot([5.44,8.56],[.86,.86],color=blue,lw=1);b.plot([5.44,5.44],[.77,.86],color=blue,lw=1);b.plot([8.56,8.56],[.77,.86],color=blue,lw=1)
b.text(7,.94,r'$T_j=\{i_2,i_3\}$',ha='center',color=blue)
b.text(4,-.17,'small coordinate',ha='center',color=orange)
b.text(2,.94,r'$A_j=\{i_1\}$',ha='center',color=blue)
fig.subplots_adjust(left=.05,right=.95,top=.96,bottom=.07,hspace=.37)
fig.savefig(p/'figure-1.png',dpi=180,facecolor='white')
dt=datetime(2026,12,28,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':dt,'ModDate':dt})
