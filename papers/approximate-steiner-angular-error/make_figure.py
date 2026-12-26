from pathlib import Path
from datetime import datetime, timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

# Draw the local transverse directions with exaggerated c and theta;
# the right panel depicts the abstract, mass-conserving binary recursion.
c, theta = .23, .36
b = np.sqrt(.75-c*c)
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'stix',
                     'font.size':11,'pdf.fonttype':42,'savefig.dpi':200})
fig, (ax,bx) = plt.subplots(1,2,figsize=(6.3,2.95),
                           gridspec_kw={'width_ratios':[1.1,1.]})
fig.subplots_adjust(left=.05,right=.97,bottom=.07,top=.88,wspace=.22)
ink='#263746'
edge='#54768d'
disp='#bd7748'
light='#c7d0d5'
def arrow(ax,x,y,color,lw=1.6,ls='-'):
    ax.annotate('',xy=(x,y),xytext=(0,0),
                arrowprops=dict(arrowstyle='-|>',lw=lw,color=color,
                                linestyle=ls,shrinkA=0,shrinkB=0))
ax.axhline(0,color=light,lw=.8)
ax.axvline(0,color=light,lw=.8)
arrow(ax,1.02,0,light,.8)
arrow(ax,0,.91,light,.8)
arrow(ax,b,c,edge)
arrow(ax,-b,c,edge)
arrow(ax,np.cos(theta),-np.sin(theta),disp)
ax.plot([-.24,.24],[c,c],color=edge,lw=.7,ls=':')
ax.plot([0,0],[0,c],color=edge,lw=.7,ls=':')
ax.text(.045,c/2,r'$c$',color=edge,va='center',fontsize=10)
ax.text(-.92,.34,r'$P_{e_1^\perp}u_-$',color=edge,ha='center')
ax.text(.89,.34,r'$P_{e_1^\perp}u_+$',color=edge,ha='center')
ax.text(.94,-.5,r'$\Delta_v/m_v$',color=disp,ha='center')
arc=np.linspace(-theta,0,50)
ax.plot(.45*np.cos(arc),.45*np.sin(arc),color=disp,lw=.85)
ax.text(.52,-.13,r'$\theta$',color=disp,fontsize=10,ha='left')
ax.scatter([0],[0],s=12,color=ink,zorder=4)
ax.text(1.055,.03,r'$e_2$',color=ink,ha='left',va='bottom')
ax.text(.03,.93,r'$e_3$',color=ink,ha='left',va='bottom')
ax.set_xlim(-1.27,1.27); ax.set_ylim(-.72,1.12)
ax.set_aspect('equal')
ax.set_title('(a) Transverse directions',fontsize=10.5,pad=8,color=ink)
ax.axis('off')

# Abstract internal generations. Labels are exact symbolic norms.
levels=[[(0,2.4)], [(-.68,1.5),(.68,1.5)],
        [(-1.02,.58),(-.34,.58),(.34,.58),(1.02,.58)]]
for k in range(len(levels)-1):
    for j,(x,y) in enumerate(levels[k]):
        for a in levels[k+1][2*j:2*j+2]:
            bx.plot([x,a[0]],[y,a[1]],color=edge,lw=1.2,zorder=1)
for row in levels:
    bx.scatter([x for x,y in row],[y for x,y in row],
               s=50,color=disp,edgecolors='white',linewidths=.65,zorder=2)
bx.plot([0,0],[2.4,2.96],color=edge,lw=1.2,zorder=1)
bx.scatter([0],[2.96],s=30,color=ink,zorder=2)
bx.text(.14,2.96,'root terminal',color=ink,va='center',fontsize=9.5)
bx.text(.13,2.4,r'$m=1$',color=ink,va='center')
bx.text(-.78,1.59,r'$mr_+/R_v$',color=ink,ha='right',fontsize=10)
bx.text(.78,1.59,r'$mr_-/R_v$',color=ink,ha='left',fontsize=10)
bx.plot([-1.19,1.19],[.24,.24],color=light,lw=.9)
bx.text(0,.01,r'$\sum m_v=1$ at every internal level',color=ink,ha='center',va='top',fontsize=10)
bx.set_xlim(-1.52,1.52);bx.set_ylim(-.32,3.22)
bx.set_aspect('equal')
bx.set_title('(b) Norm-preserving recursion',fontsize=10.5,pad=8,color=ink)
bx.axis('off')
p=Path(__file__).resolve().parent
stamp=datetime(2026,12,26,tzinfo=timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':stamp,'ModDate':stamp,
                                    'Title':'Local directions and recursive displacements'})
fig.savefig(p/'figure-1.png',metadata={'Software':'OpenCombGeo'})
plt.close(fig)
