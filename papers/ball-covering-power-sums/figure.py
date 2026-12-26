#!/usr/bin/env python3
"""Cap radius and its trace, drawn from the defining equations (PDF, SVG, mobile)."""
from pathlib import Path
import math
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon
D=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'svg.fonttype':'path','svg.hashsalt':'ocg-cap-power-20261221'})
ink='#344448'; green='#226e61'; light='#d8eae5'; rust='#a04f32'; gray='#7b8380'
def show(ax,section):
    b=.47; q=.65; h=b/q if section else b
    a=math.acos(h); z=math.sin(a); theta=np.linspace(0,2*math.pi,301); arc=np.linspace(-a,a,121)
    ax.plot(np.cos(theta),np.sin(theta),color=ink,lw=1.35)
    ax.plot([-1.06,1.10],[0,0],color=gray,lw=.6)
    if not section:
        xy=np.column_stack([np.cos(arc),np.sin(arc)])
        ax.add_patch(Polygon(xy,facecolor=light,edgecolor='none'))
    ax.plot(np.cos(arc),np.sin(arc),color=green,lw=3.0,solid_capstyle='round')
    ax.plot([h,h],[-z,z],color=rust,lw=1.1,ls='--' if section else '-')
    ax.plot([0,h],[0,z],color=gray,lw=.8,ls=':')
    ax.scatter([0,h],[0,0],color=ink,s=9,zorder=5);ax.scatter([h,h],[z,-z],color=green,s=13,zorder=5)
    ax.text(-.06,.06,'0',fontsize=8,ha='right',color=ink)
    ax.text(h/2,-.12,r'$b/q$' if section else '$b$',ha='center',color=rust,fontsize=9)
    if section:
        ax.annotate('trace', xy=(.96,.29),xytext=(1.03,.72),ha='left',color=green,fontsize=8,arrowprops={'color':green,'arrowstyle':'-','lw':.7})
        ax.text(0,-1.23,r'$q=\|P_L u\|$',ha='center',fontsize=9.4,color=ink)
    else:
        ax.text(h+.06,.4*z,'$s$',color=rust,fontsize=10); ax.text(0,-1.23,r'$s=\sqrt{1-b^2}$',ha='center',fontsize=9.4,color=ink)
    ax.set_title('Trace on the great circle' if section else 'Meridian through the cap',loc='center',fontsize=10.5,color=ink,fontweight='semibold',pad=2)
    ax.axis('off');ax.set(xlim=(-1.29,1.42),ylim=(-1.35,1.09),aspect='equal')
def save_svg(fig,path):
    fig.savefig(path,metadata={'Date':None}); x=path.read_text();i=x.index('>',x.index('<svg'))+1
    path.write_text(x[:i]+'\n<title>A spherical cap and its trace on a great circle</title>\n<desc>The cap cut by the plane at height b has Euclidean radius s. Projecting the cap axis into the great-circle plane gives a trace of length strictly less than a semicircle when q exceeds b.</desc>'+x[i:])
for mobile in (False,True):
    if mobile:
        fig,ax=plt.subplots(2,1,figsize=(3.55,5.55));fig.subplots_adjust(left=.06,right=.94,top=.94,bottom=.025,hspace=.22)
    else:
        fig,ax=plt.subplots(1,2,figsize=(6.15,2.50));fig.subplots_adjust(left=.015,right=.98,top=.86,bottom=.035,wspace=.02)
    show(ax[0],False);show(ax[1],True)
    save_svg(fig,D/('cap-sections-mobile.svg' if mobile else 'cap-sections.svg'))
    if not mobile:fig.savefig(D/'cap-sections.pdf',metadata={'Title':'A spherical cap and its great-circle trace','CreationDate':None,'ModDate':None})
    plt.close(fig)
