"""Schematic projected grid and vertical section; no numerical certificate."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import Polygon
from matplotlib import rcParams
rcParams.update({'font.size':10,'font.family':'DejaVu Sans','pdf.fonttype':42})
root=Path(__file__).resolve().parent
fig,axes=plt.subplots(1,2,figsize=(10,3.8),gridspec_kw={'width_ratios':[1.35,1]})
ax=axes[0]
blue='#2e7298'; red='#b64b48'; grey='#53616b'
# Projectively warp a planar grid, then show its square chart.
def warp(x,y):
    w=1+.44*x-.18*y
    return np.array([(.95*x+.15*y)/w,(.16*x+.85*y)/w])
for shift,fn in [(0,warp),(1.38,lambda x,y:np.array([.92*x,.92*y]))]:
    for t in (0,.23,.49,.74,1):
        p,q=fn(t,0),fn(t,1)
        ax.plot([p[0]+shift,q[0]+shift],[p[1],q[1]],color=red,lw=1.5 if t not in (0,1) else 2)
        p,q=fn(0,t),fn(1,t)
        ax.plot([p[0]+shift,q[0]+shift],[p[1],q[1]],color=blue,lw=1.5 if t not in (0,1) else 2)
    for x in (.23,.49,.74):
        for y in (.23,.49,.74):
            p=fn(x,y);ax.plot(p[0]+shift,p[1],'.',color='#30343a',ms=3)
ax.annotate('',xy=(1.34,.49),xytext=(1.02,.49),arrowprops={'arrowstyle':'->','lw':1.5,'color':grey})
ax.text(.42,-.13,'Projected carriers',ha='center')
ax.text(1.84,-.13,'Square chart',ha='center')
ax.set(xlim=(-.12,2.4),ylim=(-.24,1.22),aspect='equal');ax.axis('off')
ax=axes[1]
# Example with horizontal G and triangle of column contacts; trial meets near i.
ax.add_patch(Polygon([(0,0),(.46,.79),(1,0)],closed=True,facecolor='#d8edf4',edgecolor=blue,lw=1.6))
ax.plot([0,1],[0,0],color=blue,lw=1.8)
ax.plot([.46,.46],[0,1.1],'--',color=grey,lw=1)
ax.scatter([.46],[.79],color=blue,zorder=4)
ax.scatter([.46],[1.1],color=red,zorder=4)
ax.plot([.15,.85],[1.1,1.1],color=red,lw=1.5)
ax.scatter([.61],[.22],color='#357b3c',marker='D',zorder=5)
ax.annotate('trial incidence',xy=(.61,.22),xytext=(.84,.52),arrowprops={'arrowstyle':'->','color':'#357b3c'},ha='center',color='#357b3c')
ax.text(.43,1.16,r'$H_i$',ha='right',color=red)
ax.text(.42,.85,r'$z_{ij}$',ha='right',color=blue)
ax.text(.99,-.10,r'$G_j$',ha='right',color=blue)
ax.annotate('',xy=(.4,1.1),xytext=(.4,.79),arrowprops={'arrowstyle':'<->','color':grey})
ax.text(.36,.95,r'$X_{ij}$',ha='right',va='center',color=grey)
ax.annotate('',xy=(.4,.79),xytext=(.4,0),arrowprops={'arrowstyle':'<->','color':grey})
ax.text(.35,.38,r'$Y_{ij}$',ha='right',va='center',color=grey)
ax.text(.5,-.22,'Vertical section in column plane',ha='center')
ax.set(xlim=(-.12,1.13),ylim=(-.26,1.23),aspect='equal');ax.axis('off')
fig.subplots_adjust(left=.025,right=.97,bottom=.07,top=.96,wspace=.12)
fig.savefig(root/'figure-1.pdf',metadata={'Creator':'OpenCombGeo','CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
