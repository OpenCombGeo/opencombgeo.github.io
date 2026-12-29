"""Reproduce the schematic (not a realization or a numerical certificate)."""
import datetime
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
import numpy as np
plt.rcParams.update({'font.family':'DejaVu Serif','font.size':10.2,
                     'mathtext.fontset':'dejavuserif','pdf.fonttype':42,
                     'axes.linewidth':.8,'savefig.dpi':180})
blue='#227389';red='#b54d48';gray='#777777';dark='#26353b'
fig,axs=plt.subplots(1,2,figsize=(7.1,2.52),gridspec_kw={'width_ratios':[1.32,1]})
fig.subplots_adjust(left=.025,right=.975,bottom=.09,top=.89,wspace=.17)
a=axs[0]
# Abstract level positions: two remaining separated groups.
a.plot([-.2,13],[0,0],c=gray,lw=1)
c,j0,cp=0,2,4.0
a.axvline(c,ymin=.10,ymax=.84,c=dark,lw=1,ls='--')
a.axvline(cp,ymin=.10,ymax=.84,c=red,lw=1,ls='--')
for left,right,col in [(1.7,4.3,red),(7.2,8.85,blue),(11.3,12.6,blue)]:
    a.add_patch(Rectangle((left,-.23),right-left,.46,fc=col,ec='none',alpha=.14))
for x,y,col in [(2,1.3,red),(3.1,.99,red),(4,1.45,red),(7.6,1.18,blue),(8.5,1.47,blue),(11.7,1.18,blue),(12.3,1.47,blue)]:
    a.annotate('',xy=(x,.12),xytext=(-.2,y),arrowprops={'arrowstyle':'->','color':col,'lw':1.13,'shrinkB':0,'shrinkA':0})
    a.plot(x,0,'o',c=col,ms=4.5)
for x,t,y in [(c,'$c$',-.39),(j0,'$j_0$',-.39),(cp,"$c'$",-.39)]:
    a.text(x,y,t,ha='center',va='top',color=dark)
a.annotate('',xy=(5.25,-.94),xytext=(2,-.94),arrowprops={'arrowstyle':'<->','lw':1.1,'color':dark})
a.text(3.625,-1.02,'charged levels',ha='center',va='top',fontsize=9.0)
a.text(2.9,1.84,'first group',ha='center',color=red,fontsize=9.3)
a.text(9.4,1.84,'surviving groups',ha='center',color=blue,fontsize=9.3)
a.set(xlim=(-.48,13.2),ylim=(-1.36,2.12));a.axis('off');a.set_title('(a) Frontier processing',fontsize=10.4,pad=3,color=dark)
a=axs[1]
# Cross-section in one strong thin direction and the extra weak direction.
a.add_patch(Rectangle((-1.12,-.22),2.24,.44,fc=blue,ec='none',alpha=.18))
a.add_patch(Rectangle((-.57,-1.00),1.14,2.,fc=red,ec='none',alpha=.15))
a.add_patch(Rectangle((-.57,-.22),1.14,.44,fc='#91b29d',ec=dark,lw=1.1))
a.plot([-1.12,1.12],[0,0],color=blue,ls='--',lw=1)
a.plot([0,0],[-1,1],color=red,ls='--',lw=1)
a.annotate('',xy=(1.29,.22),xytext=(1.29,-.22),arrowprops={'arrowstyle':'<->','lw':1,'color':blue})
a.text(1.43,0,r'$O(D^{-1})$',color=blue,ha='left',va='center',fontsize=9.5)
a.annotate('',xy=(.57,-1.12),xytext=(-.57,-1.12),arrowprops={'arrowstyle':'<->','lw':1,'color':red})
a.text(0,-1.24,r'$O(e^{-c_d l})$',color=red,ha='center',va='top',fontsize=9.5)
a.text(-.99,.29,'strong',color=blue,ha='left',va='bottom',fontsize=9.5)
a.text(.68,.77,'weak',color=red,ha='left',fontsize=9.5)
a.set(xlim=(-1.22,2.05),ylim=(-1.56,1.13),aspect='equal');a.axis('off');a.set_title('(b) Constrained coordinates',fontsize=10.4,pad=3,color=dark)
meta={'CreationDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc),'ModDate':datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc),'Creator':'OpenCombGeo'}
fig.savefig('figure-1.pdf',metadata=meta)
fig.savefig('figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
