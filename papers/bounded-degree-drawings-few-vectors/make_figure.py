from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
p=Path(__file__).resolve().parent
fig, (ax,bx)=plt.subplots(1,2,figsize=(9,2.85),gridspec_kw={'width_ratios':[1.05,1]})
blue='#15657a'; red='#b64b3a'; gray='#dce6e9'
bits=[[0,1,1,0,1,0,0,1,1,1,0,0],[0,1,1,0,0,1,1,0,1,0,0,0]]
xpos=[]
for j in range(3):
    off=4.5*j
    for i in range(4): xpos.append(off+i)
    ax.text(off+1.5,2.0,f'group {j+1}',ha='center',va='center',fontsize=10,color=blue if j!=1 else '#666')
    for row in range(2):
        y=0.8-0.8*row
        for i in range(4):
            k=j*4+i; x=xpos[k]
            fc='#d2e7ec' if j!=1 else '#eee'
            ec=red if j==2 and i==1 else '#999'
            ax.add_patch(Rectangle((x-.42,y-.29),.84,.58,facecolor=fc,edgecolor=ec,linewidth=1.5 if ec==red else .7))
            ax.text(x,y,str(bits[row][k]),ha='center',va='center',fontsize=11,color=red if ec==red else '#222')
    if j!=1:
        ax.annotate('',xy=(off-0.25,1.35),xytext=(off+3.25,1.35),arrowprops={'arrowstyle':'|-|','color':blue,'lw':1.2})
ax.text(-0.75,.8,'$u$',ha='right',va='center',fontsize=12)
ax.text(-0.75,0,'$v$',ha='right',va='center',fontsize=12)
ax.text(5.5,-.83,'only one possible exception in the two selected groups',fontsize=9.0,ha='center',color=blue)
ax.set_xlim(-1.5,13.2); ax.set_ylim(-1.3,2.35); ax.axis('off')
H=1; M=4
for c in range(3):
    x=M*c*c+np.linspace(.08,.92,9)
    bx.scatter(x,np.full_like(x,c),s=18,color=blue,zorder=3)
    bx.plot([M*c*c,M*c*c+H],[c,c],color=gray,lw=3,zorder=1)
    bx.text(M*c*c+.5,c+.17,f'row {c}',ha='center',va='bottom',fontsize=9,color=blue)
x0=.5; x2=16.5
bx.plot([x0,x2],[0,2],color=red,lw=1.6,zorder=2)
bx.scatter([x0,x2],[0,2],s=29,c=red,zorder=4)
bx.annotate('',xy=(8.5,1),xytext=(5,1),arrowprops={'arrowstyle':'<->','lw':1.1,'color':'#777'})
bx.text(6.75,.82,'offset gap',ha='center',va='top',color='#555',fontsize=9)
bx.set_xlim(-1,18);bx.set_ylim(-.45,2.53);bx.axis('off')
fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.96,wspace=.10)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
