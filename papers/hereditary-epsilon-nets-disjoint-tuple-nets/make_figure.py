"""Schematic pigeonhole step for three witnesses, not theorem constants."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch
from pathlib import Path
fig,ax=plt.subplots(figsize=(8,4.6),dpi=160)
ink='#1d3550'; green='#086756'; blue='#e2f1f0'; orange='#a35219'
ax.set(xlim=(0,12),ylim=(0,7)); ax.axis('off')
ax.text(.3,6.45,'From witnesses to a complete tuple',color=ink,weight='bold',size=15)
ax.text(.3,5.83,'One witness from each sample lies in the same heavy range.',color=ink,size=10)
for j,s in enumerate(((1,1,0,1),(1,0,0,1),(1,1,1,1))):
    y=4.8-1.42*j; c=green if all(s) else orange
    ax.text(.3,y,'Sample '+str(j+1),va='center',color=ink,size=10)
    ax.add_patch(FancyBboxPatch((3,y-.47),4.7,.94,boxstyle='round,pad=0.07,rounding_size=0.18',fc=blue if all(s) else '#fff7ed',ec=c,lw=1.1))
    for k,b in enumerate(s):
        x=3.65+1.12*k
        ax.scatter(x,y,s=105,c=green if b else 'white',edgecolors=green if b else '#8391a0',zorder=3)
        if k==0:ax.scatter(x,y,s=236,facecolors='none',edgecolors=ink,lw=1.25,zorder=4)
    ax.text(8.15,y,'Inside the range' if all(s) else 'Mixed block',va='center',color=c,weight='bold',size=10)
ax.text(.3,.55,'Ring: selected witness.    Filled: inside the range.    Open: outside.',size=9.6,color=ink)
fig.subplots_adjust(left=.01,bottom=.01,right=.99,top=.99)
fig.savefig(Path(__file__).with_name('figure-1.png'))
