from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Circle
p = Path(__file__).resolve().parent
fig, ax = plt.subplots(figsize=(7.1,3.0))
h=.60; y0=.10
for x in (-1,1):
    ax.add_patch(Circle((x,y0),1,facecolor='#e4efed',edgecolor='#1b726f',linewidth=1.6))
    ax.scatter([x],[y0],s=15,color='#1b726f',zorder=4)
for y,lab in [(0,r'$y=0$'),(h,r'$y=h$')]:
    s=np.sqrt(1-(y-y0)**2)
    lo=-1+s; hi=1-s
    ax.plot([-1.9,1.9],[y,y],color='#64748b',lw=.8,ls='--',zorder=2)
    ax.plot([lo,hi],[y,y],color='#ad463c',lw=3.0,solid_capstyle='butt',zorder=5)
    pts=np.arange(-1.87,1.91,.115)
    ax.scatter(pts,[y]*len(pts),s=7,color='#344c5a',zorder=4)
    ax.text(-1.98,y,lab,ha='right',va='center',fontsize=12)
ax.annotate(r'$G(0)$',(0,0),xytext=(-.15,-.52),arrowprops={'arrowstyle':'->','color':'#ad463c'},ha='center',color='#8f2924',fontsize=12)
ax.annotate(r'$G(h)$',(0,h),xytext=(.15,.88),arrowprops={'arrowstyle':'->','color':'#ad463c'},ha='center',color='#8f2924',fontsize=12)
ax.text(-1,y0-.13,r'$A$',ha='center',va='top',fontsize=12,color='#225754')
ax.text(1,y0-.13,r'$B$',ha='center',va='top',fontsize=12,color='#225754')
ax.set_xlim(-2.2,2.1); ax.set_ylim(-.96,1.16); ax.set_aspect('equal'); ax.axis('off')
fig.subplots_adjust(left=.055,right=.985,top=.985,bottom=.02)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
