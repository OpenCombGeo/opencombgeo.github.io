"""The even example with two blocks of four coordinates."""
import os
os.environ['SOURCE_DATE_EPOCH']='1798761600'
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle,Circle
rows=['0100001000','1111000011','0000111111']
assert [sum(x!=y for x,y in zip(rows[i],rows[j])) for i,j in [(0,1),(0,2),(1,2)]]==[6,6,8]
fig=plt.figure(figsize=(7.1,2.52))
ax=fig.add_axes([0,0,1,1],aspect='equal',xlim=(-1.1,10.15),ylim=(-.24,3.8))
ax.axis('off')
navy='#102f4c'
for lo,hi,c,label in [(0,4,'#e6f4f3',r'$A_1$'),(4,8,'#e9effb',r'$A_2$'),(8,10,'#fbeddc',r'$P$')]:
    ax.add_patch(Rectangle((lo+.045,0),hi-lo-.09,2.86,fc=c,ec='none'))
    ax.text((lo+hi)/2,3.28,label,color=navy,ha='center',va='center',fontsize=15)
for i,(bits,label) in enumerate(zip(rows,[r'$c$',r'$y_1$',r'$y_2$'])):
    y=2.38-i*.95
    ax.text(-.54,y,label,ha='center',va='center',fontsize=15,color=navy)
    for j,b in enumerate(bits):
        ax.add_patch(Circle((j+.5,y),.158,fc=navy if b=='1' else 'white',ec=navy,lw=1.1))
fig.savefig('figure-1.pdf')
fig.savefig('figure-1.png',dpi=240)
