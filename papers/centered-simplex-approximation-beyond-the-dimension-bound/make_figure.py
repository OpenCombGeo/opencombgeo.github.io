from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Circle
out=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','mathtext.fontset':'dejavuserif','font.size':10,'pdf.fonttype':42})
fig,axs=plt.subplots(1,2,figsize=(7.8,2.52),gridspec_kw={'width_ratios':[1.12,1]})
dark='#27383e'; ink='#255e61'; pale='#e6efed'; warm='#955332'
for ax in axs: ax.set_aspect('equal'); ax.axis('off')
ax=axs[0]
V=np.array([[0,2],[-np.sqrt(3),-1],[np.sqrt(3),-1]])
ax.add_patch(Polygon(V,closed=True,facecolor='#f9f8f2',edgecolor=dark,lw=1.4))
ax.add_patch(Circle((0,0),1,facecolor=pale,edgecolor=ink,lw=1.4))
ax.plot([0,0],[-1,2],ls=(0,(3,3)),color='#6b7477',lw=.8)
ax.plot(*V.T,'o',color=dark,ms=3.0);ax.plot(0,0,'o',color=dark,ms=2.5)
ax.plot(0,1,'o',color=warm,ms=4.5);ax.plot(0,-1,'o',color=ink,ms=4.0)
ax.text(-.1,-.12,'0',fontsize=8,ha='right');ax.text(.11,1.9,r'$t_i$',color=dark)
ax.annotate(r'$t_i/d=x_i$',xy=(.02,1.01),xytext=(1.03,1.41),ha='left',va='center',color=warm,arrowprops={'arrowstyle':'-','color':warm,'lw':.7})
ax.text(.08,-1.23,r'$-x_i$',color=ink);ax.set_xlim(-2.05,2.24);ax.set_ylim(-1.37,2.18)
ax=axs[1];t=np.linspace(.56,2.55,180)
ax.fill_between(np.cos(t)[::-1],.25,np.sin(t)[::-1],color=pale)
ax.plot(np.cos(t),np.sin(t),color=ink,lw=1.6);ax.plot([-1.0,1.05],[1,1],color=dark,lw=.9)
u=np.array([.78,1.]);z=u/np.linalg.norm(u)
ax.plot([0,u[0]],[0,u[1]],ls=(0,(2.5,2.5)),color='#68787b',lw=1)
ax.plot([0,u[0]],[1,1],color=warm,lw=2.2);ax.plot([0,u[0]],[1,1],'o',ms=4.0,color=warm)
ax.plot(*z,'o',color=ink,ms=3.4);ax.text(-.12,1.08,r'$x_i$',color=ink)
ax.text(.81,1.03,r'$u_i$',color=warm);ax.text(.34,1.08,r'$e_i$',color=warm)
ax.annotate('radial contact',xy=z,xytext=(1.0,.48),color=dark,fontsize=8,ha='center',arrowprops={'arrowstyle':'-','color':dark,'lw':.7})
ax.set_xlim(-.92,1.48);ax.set_ylim(.28,1.45)
fig.subplots_adjust(left=.02,right=.99,top=.98,bottom=.02,wspace=.18)
for ext in ('pdf','png'): fig.savefig(out/f'figure-1.{ext}',dpi=230,facecolor='white',bbox_inches='tight',pad_inches=.05)
