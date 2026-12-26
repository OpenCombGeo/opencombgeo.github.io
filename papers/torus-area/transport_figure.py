from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
import numpy as np
fig,axes=plt.subplots(1,2,figsize=(8,4))
fig.subplots_adjust(left=.05,right=.97,bottom=.07,top=.86,wspace=.25)
q=.25
for j,(ax,w) in enumerate(zip(axes,[.15,.22])):
 b=w/2;r=np.hypot(q,b);d=q-b;C=q+b
 g=lambda x:np.sqrt(np.maximum(0,r*r-x*x))
 if j==0:
  a=g(w);A=.5-a;k=w/(2*(q-a));xs=np.linspace(0,A,1001)
  ys=np.where(xs<=w,A-xs/k,np.where(xs<=a,g(xs),k*(A-xs)))
 else:
  A=d+g(d);xs=np.linspace(0,A,1001)
  ys=np.where(xs<=b,d+g(xs+d),np.where(xs<=q,C-g(C-xs),g(xs-d)-d))
 ax.fill_between(xs,0,ys,color='#e7e5ef',alpha=.9)
 ax.add_patch(Rectangle((0,0),q,w,facecolor='#d5e9e3',edgecolor='none',alpha=.9))
 ax.add_patch(Rectangle((0,0),w,q,facecolor='#d5e9e3',edgecolor='none',alpha=.9))
 corner=w if j==0 else d
 u=np.linspace(corner,g(corner),300)
 if j==0:ax.fill_between(u,corner,g(u),color='#cd7450',alpha=.9)
 else:ax.fill_between(C-u,C-g(u),C-corner,color='#cd7450',alpha=.9)
 ax.plot(xs,ys,color='#22474d',lw=1.5)
 ax.axvline(q,ls=(0,(3,3)),color='#718888',lw=.8)
 ax.axhline(q,ls=(0,(3,3)),color='#718888',lw=.8)
 ax.set(aspect='equal',xlim=(0,.405),ylim=(0,.405),xticks=[0,w,q],yticks=[0,w,q])
 ax.set_xticklabels(['0','$w$','$1/4$']);ax.set_yticklabels(['0','$w$','$1/4$'])
 ax.tick_params(length=0,labelsize=9)
 ax.spines[['top','right']].set_visible(False)
 ax.spines[['bottom','left']].set_color('#aab7b7')
 ax.set_title('A. Disk corner outside the cross' if j==0 else 'B. Overlap inside the cross',size=11,loc='left',pad=10)
for ext in ('pdf','svg'):fig.savefig(Path(__file__).with_name('torus-transport.'+ext),bbox_inches='tight',pad_inches=.05)
