"""Illustrate the exact three-cell and two-class sign-label reductions."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle, Polygon
from datetime import datetime, timezone
from matplotlib.lines import Line2D
a,q=.375,.2
fig,(ax,bx)=plt.subplots(1,2,figsize=(8,3.3),gridspec_kw={'width_ratios':[1.15,1]},layout='constrained')
# Three projected cells: overlaps are intentionally allowed.
ax.add_patch(Rectangle((0,-a),a,a+q,fc='#75adcc',alpha=.47,ec='#24678e',lw=1.4))
ax.add_patch(Rectangle((-a,0),a+q,a,fc='#63b583',alpha=.44,ec='#25794e',lw=1.4))
ax.add_patch(Rectangle((-a,-a),a,a,fc='#dfc278',alpha=.48,ec='#9b7a29',lw=1.4))
ax.add_patch(Rectangle((-a,-a),2*a,2*a,fill=False,ec='#34495a',lw=1.4))
# Forbidden points with both magnitudes >q; the larger infeasible triangle x+y>2q.
ax.add_patch(Polygon([(2*q-a,a),(a,a),(a,2*q-a)],closed=True,facecolor='#f6d8d5',edgecolor='#a0372f',hatch='///',lw=.8,alpha=.95))
ax.axhline(0,color='#56616a',lw=.7);ax.axvline(0,color='#56616a',lw=.7)
ax.plot([0,a],[q,q],color='#24678e',lw=1,ls='--');ax.plot([q,q],[0,a],color='#25794e',lw=1,ls='--')
ax.text(.27,-.20,r'$C_1$',ha='center',color='#15496a',fontsize=11)
ax.text(-.21,.26,r'$C_2$',ha='center',color='#1c5e40',fontsize=11)
ax.text(-.22,-.23,r'$C_3$',ha='center',color='#725718',fontsize=11)
ax.text(.24,.28,'no points',ha='center',rotation=-35,fontsize=9,color='#8b2f26')
ax.set(xlim=(-.43,.43),ylim=(-.43,.43),xticks=[-a,0,q,a],yticks=[-a,0,q,a],xticklabels=[r'$-3/8$','$0$','$q$',r'$3/8$'],yticklabels=[r'$-3/8$','$0$','$q$',r'$3/8$'],xlabel=r'$z_i$',ylabel=r'$z_j$',title='Three central cells')
ax.set_aspect('equal')
for sp in ax.spines.values():sp.set_visible(False)
ax.tick_params(length=0)
pts={'v':(0,1.3),'vi':(-.9,0),'vj':(.9,0),'vij':(0,-1.3)}
for a1,a2,c,lw,ls in [('v','vi','#24678e',3,'-'),('v','vj','#25794e',3,'-'),('vi','vij','#abb4bd',1.2,'--'),('vj','vij','#abb4bd',1.2,'--')]:
 x,y=pts[a1];u,w=pts[a2];bx.plot([x,u],[y,w],color=c,lw=lw,ls=ls,zorder=1)
for k,(x,y) in pts.items():
 bx.scatter(x,y,s=125,facecolor='#fafafa' if k=='vij' else '#173c55',edgecolor='#173c55',zorder=3)
bx.text(0,1.56,r'$v=(+,+)$',ha='center',fontsize=11)
bx.text(-.9,-.26,r'$v^i=(-,+)$',ha='center',fontsize=11)
bx.text(.9,-.26,r'$v^j=(+,-)$',ha='center',fontsize=11)
bx.text(0,-1.55,r'$v^{ij}=(-,-)$',ha='center',fontsize=10,color='#78828a')
bx.text(-.84,.85,r'$|z_i|\leq q$',color='#15496a',ha='center',fontsize=10)
bx.text(.84,.85,r'$|z_j|\leq q$',color='#1c5e40',ha='center',fontsize=10)
bx.set(xlim=(-1.5,1.5),ylim=(-1.82,1.83),title='Two classes for a hyperedge')
bx.axis('off');bx.set_aspect('equal')
meta={'Creator':'OpenCombGeo','CreationDate':datetime(2026,12,28,tzinfo=timezone.utc),'ModDate':datetime(2026,12,28,tzinfo=timezone.utc)}
fig.savefig('figure-1.pdf',metadata=meta);fig.savefig('figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
