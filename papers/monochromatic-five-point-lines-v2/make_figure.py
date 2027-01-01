"""Two exact height trajectories for the diagonal problem."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig,ax=plt.subplots(1,2,figsize=(8,3.55))
for i,(a,y,c) in enumerate(zip(ax,[[40,10,0,10,40],[0,0,20,60,120]],['#08786e','#253b54'])):
    a.set(xlim=(-.28,4.28),ylim=(-14,138),xticks=range(5),yticks=[0,40,80,120])
    a.set_yticklabels(['0','40','80','120'] if i==0 else [])
    a.grid(axis='y',color='#dfe6e9',lw=.8)
    a.set_axisbelow(True)
    a.plot(range(5),y,'-o',color=c,lw=1.65,ms=6.5)
    for x,v in enumerate(y):
        a.text(x,v+6,str(v),ha='center',va='bottom',fontsize=11,color=c)
    a.tick_params(length=0,pad=7,colors='#405366')
    a.set_xlabel('$i$',fontsize=12,color='#253b54')
    for s in a.spines.values():s.set_visible(False)
ax[0].set_ylabel('$t_i$',fontsize=13,rotation=0,labelpad=13,color='#253b54')
fig.subplots_adjust(left=.1,right=.982,top=.95,bottom=.18,wspace=.10)
for ext in ('pdf','png'):fig.savefig('figure-1.'+ext,dpi=180)
