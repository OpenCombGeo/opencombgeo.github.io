"""One diagonal in each lift of the quadrangle."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig, ax=plt.subplots(figsize=(7.2,2.4))
fig.subplots_adjust(left=0,bottom=0,right=1,top=1)
ax.set(xlim=(-1.72,5.72),ylim=(-1.23,1.23),aspect='equal')
ax.axis('off')
for j,c in enumerate(('#165c92','#ae481e')):
    v=[(4*j+x,y) for x,y in [(-1.28,.94),(1.28,.94),(.96,-.94),(-.96,-.94)]]
    ax.plot(*zip(*(v+[v[0]])),color='#4e5e6b',lw=1.35)
    ax.plot(*zip(v[j],v[j+2]),color=c,lw=2.55)
    for i,(x,y) in enumerate(v):
        ax.plot(x,y,'o',mec='#151c24',mew=1.55,ms=10.4,mfc='white' if (i+j)%2 else '#151c24')
        ax.text(x+(.225 if x>4*j else -.225),y,'$'+'abcd'[i]+'$',fontsize=16,ha='center',va='center',color='#151c24')
    ax.text(4*j+(.48 if not j else -.48),.43,r'$\ell('+('ac' if not j else 'bd')+')$',fontsize=15,ha='center',va='center',color=c)
fig.savefig('figure-1.pdf')
fig.savefig('figure-1.png',dpi=180)
