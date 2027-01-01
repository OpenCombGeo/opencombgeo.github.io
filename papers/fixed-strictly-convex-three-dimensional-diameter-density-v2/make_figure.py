from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
from datetime import datetime, timezone
import numpy as np
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10,'mathtext.fontset':'stix','pdf.fonttype':42})
fig,(ax,bx)=plt.subplots(1,2,figsize=(8.55,3.0),gridspec_kw={'width_ratios':[1,1.15]})
# Abstract evaluation plane, each vector in its theorem's prescribed sign quadrant.
x=np.array([[-1,-.8],[.95,-.55],[1.0,.95],[-.65,1.1]])
ax.add_patch(Polygon(x,closed=True,facecolor='#e5eff0',edgecolor='#2a6869',lw=1.6))
ax.axhline(0,color='#869191',lw=.8);ax.axvline(0,color='#869191',lw=.8)
for xy,t,ofs in zip(x,[r'$f_{00}$',r'$f_{10}$',r'$f_{11}$',r'$f_{01}$'],[(-.21,-.19),(.11,-.16),(.08,.15),(-.28,.13)]):
 ax.plot(*xy,'o',color='#2a6869',ms=4.8,zorder=4)
 ax.text(xy[0]+ofs[0],xy[1]+ofs[1],t,ha='center',va='center',fontsize=12)
ax.plot(0,0,'o',color='#d1824f',ms=6,zorder=5);ax.text(.09,-.13,r'$0$',ha='left',va='top',fontsize=12)
ax.text(1.40,-.10,r'$f(h)$',ha='right',va='top',fontsize=12)
ax.text(-.06,1.51,r'$f(k)$',ha='right',va='top',fontsize=12)
ax.set(xlim=(-1.5,1.5),ylim=(-1.3,1.6),aspect='equal');ax.axis('off')
ax.set_title('(a) Averaging in the evaluation plane',loc='center',fontsize=11,pad=7)
# The slab pictured in affine coordinates chosen so fbar is horizontal.
bx.axvspan(-1.6,1.6,color='#e5eff0',alpha=.7)
bx.axvline(-1.6,color='#275e63',lw=1.4,ls='--');bx.axvline(1.6,color='#275e63',lw=1.4,ls='--')
for xx,yy,c,lbl in [(-1.6,0,'#2a6869',r'$I_j$'),(1.6,0,'#2a6869',r'$I_i$')]:
 bx.plot([xx,xx],[yy-.59,yy+.59],'-',color=c,lw=3.0,solid_capstyle='round');bx.plot(xx,yy,'o',color=c,ms=4)
 bx.text(xx+(.16 if xx<0 else -.16),yy+.76,lbl,ha=('left' if xx<0 else 'right'),va='bottom',fontsize=12)
bx.plot([-.36,.34],[.89,.34],color='#677d82',lw=2.7,solid_capstyle='round')
bx.plot(-.01,.615,'o',color='#677d82',ms=4);bx.text(.04,.98,r'$I_t$',ha='center',fontsize=12)
bx.plot([-.52,.11],[-.54,-.84],color='#677d82',lw=2.7,solid_capstyle='round')
bx.plot(-.205,-.69,'o',color='#677d82',ms=4);bx.text(-.45,-1.03,r'$I_u$',ha='center',fontsize=12)
bx.annotate('',xy=(1.68,-1.15),xytext=(-1.65,-1.15),arrowprops=dict(arrowstyle='->',lw=1.25,color='#3a555b'))
bx.text(.02,-1.33,r'$\overline{f}_{ij}$ increases',ha='center',va='top',fontsize=11)
bx.set(xlim=(-2.0,2.0),ylim=(-1.60,1.52),aspect='equal');bx.axis('off')
bx.set_title('(b) The strict supporting slab',loc='center',fontsize=11,pad=7)
fig.subplots_adjust(left=.025,right=.98,bottom=.03,top=.89,wspace=.10)
metadata={'CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc),'Title':'Four-corner averaging and the strict supporting slab'}
fig.savefig(p/'figure-1.pdf',metadata=metadata)
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Title':metadata['Title']})
plt.close(fig)
