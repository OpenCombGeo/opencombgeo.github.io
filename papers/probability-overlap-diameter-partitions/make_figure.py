"""Illustrate the exact three coordinate-maximal chambers and two face witnesses."""
from pathlib import Path
import math
import datetime
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon
p = Path(__file__).parent
V=[(0,math.sqrt(3)/2),(-.5,0),(.5,0)]
mid=lambda a,b: ((a[0]+b[0])/2,(a[1]+b[1])/2)
g=(0,math.sqrt(3)/6)
m12,m13,m23=mid(V[0],V[1]),mid(V[0],V[2]),mid(V[1],V[2])
plt.rcParams.update({'font.size':12,'font.family':'DejaVu Sans','mathtext.fontset':'cm'})
fig,ax=plt.subplots(figsize=(5,3.8))
fig.subplots_adjust(left=.05,right=.95,bottom=.07,top=.95)
for poly,color in [([V[0],m12,g,m13],'#b4d9d4'),([V[1],m23,g,m12],'#f4dfbb'),([V[2],m13,g,m23],'#d9d2ec')]:
 ax.add_patch(Polygon(poly,closed=True,facecolor=color,edgecolor='#5e6572',linewidth=1))
ax.add_patch(Polygon(V,closed=True,fill=False,edgecolor='#253244',linewidth=1.6))
ax.plot([m12[0],m13[0]],[m12[1],m13[1]],linestyle=(0,(4,2)),lw=1.7,color='#185b55')
for q in (m12,m13):
 ax.scatter(*q,s=35,c='#185b55',zorder=10)
ax.annotate(r'$u_{\{1,2\}}$',m12,xytext=(-9,12),textcoords='offset points',ha='right',va='bottom',color='#185b55')
ax.annotate(r'$u_{\{1,3\}}$',m13,xytext=(9,12),textcoords='offset points',ha='left',va='bottom',color='#185b55')
ax.text(0,.62,r'$P_1$',ha='center',color='#185b55')
ax.text(-.255,.115,r'$P_2$',ha='center',color='#89601e')
ax.text(.255,.115,r'$P_3$',ha='center',color='#5b487f')
for (x,y),s,ofs in zip(V,('$e_1$','$e_2$','$e_3$'),[(0,8),(-7,-12),(7,-12)]):
 ax.annotate(s,(x,y),textcoords='offset points',xytext=ofs,ha='center',va='center',color='#253244')
ax.set(xlim=(-.70,.70),ylim=(-.11,1.00),aspect='equal');ax.axis('off')
epoch=datetime.datetime(2026,12,28,tzinfo=datetime.timezone.utc)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':epoch,'ModDate':epoch})
fig.savefig(p/'figure-1.png',dpi=180,metadata={'Software':'Matplotlib'})
