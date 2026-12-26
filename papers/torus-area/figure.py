import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Rectangle
import numpy as np
from pathlib import Path
w=.1;q=.25;r=np.sqrt(1/4+w*w)/2;a=np.sqrt(q*q-3*w*w/4)
fig, (ax,bx)=plt.subplots(1,2,figsize=(8,3.8),gridspec_kw={'width_ratios':[1,1.08]})
fig.subplots_adjust(left=.04,right=.96,bottom=.10,top=.81,wspace=.32)
fill='#daeae6'; dark='#204b51'; accent='#bb5939'
g=lambda x:np.sqrt(r*r-x*x)
for sp in [ax,bx]:
 sp.set_aspect('equal')
 sp.tick_params(length=0,labelsize=9)
 sp.spines[['top','right']].set_visible(False)
 sp.spines[['bottom','left']].set_color('#aab7b7')
disk=Circle((0,0),r,facecolor=fill,edgecolor='none')
ax.add_patch(disk)
clip=Rectangle((-q,-q),2*q,2*q,transform=ax.transData)
disk.set_clip_path(clip)
ax.add_patch(Circle((0,0),r,fill=False,ls=(0,(3,3)),lw=.9,color=dark,alpha=.72))
xs=np.linspace(q,.5-a,101); cap=w-g(.5-xs)
for flip in [1,-1]:
 ax.fill_between(flip*xs,-cap,cap,color=accent)
 ax.fill_betweenx(flip*xs,-cap,cap,color=accent)
ax.add_patch(Rectangle((-q,-q),2*q,2*q,fill=False,lw=.8,edgecolor='#839f9f'))
ax.set(xlim=(-.288,.288),ylim=(-.288,.288),xticks=[-q,0,q],yticks=[-q,0,q])
ax.set_xticklabels(['−1/4','0','1/4']);ax.set_yticklabels(['−1/4','0','1/4'])
ax.set_title('A. An area-maximizing shape',size=11,color=dark,pad=10,loc='left')
xc=np.linspace(0,q,400);top=np.minimum(q,g(xc))
bx.fill_between(xc,0,np.minimum(xc,top),color=fill)
bx.fill_between(xc,np.minimum(xc,top),top,color='#e7e7f2')
bx.plot(xc,top,color=dark,lw=1)
bx.plot([0,.222],[0,.222],color='#7b7d83',ls=(0,(3,3)),lw=1)
bx.fill_between(xs,0,cap,color=accent)
xp=.506; xp=.254; xm=.5-xp; yy=w-g(xm)
bx.vlines(xm,0,g(xm),color=accent,lw=1.75)
bx.vlines(xp,0,yy,color=accent,lw=1.75)
bx.annotate('paired fibers',xy=(xm,g(xm)*.75),xytext=(.11,.105),
            color=accent,fontsize=8,arrowprops=dict(arrowstyle='->',color=accent,lw=.75))
bx.annotate('',xy=(xp,yy*.70),xytext=(.22,.094),arrowprops=dict(arrowstyle='->',color=accent,lw=.75))
bx.set_title('B. Charging the right cap',size=11,color=dark,pad=10,loc='left')
bx.set(xlim=(0,.287),ylim=(0,.287),xticks=[0,q],yticks=[0,q])
bx.set_xticklabels(['0','1/4']);bx.set_yticklabels(['0','1/4'])
for ext in ('pdf','svg'):fig.savefig(Path(__file__).with_name('torus-threshold.'+ext),bbox_inches='tight',pad_inches=.05)
