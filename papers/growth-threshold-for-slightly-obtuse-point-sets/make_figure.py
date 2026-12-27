from pathlib import Path
from datetime import datetime, timezone
from math import atan2, degrees
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Arc
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'pdf.fonttype':42})
fig,ax=plt.subplots(figsize=(5.25,1.82));fig.subplots_adjust(left=.025,right=.975,bottom=.07,top=.96)
P,Q,J=(0,0),(4,0),(.35,.8);ink='#233738'; accent='#20726d'
ax.plot([P[0],Q[0]],[P[1],Q[1]],color=ink,lw=1.55)
ax.plot([P[0],J[0]],[P[1],J[1]],color=accent,lw=2)
ax.plot([J[0],Q[0]],[J[1],Q[1]],color='#748481',lw=1.3,linestyle=(0,(4,2)))
a=degrees(atan2(J[1],J[0]));start=180+a;end=360+degrees(atan2(Q[1]-J[1],Q[0]-J[0]))
ax.add_patch(Arc(P,.55,.55,theta1=0,theta2=a,color=accent,lw=1.0))
ax.add_patch(Arc(J,.48,.48,theta1=start,theta2=end,color=ink,lw=1.0))
ax.scatter([P[0],J[0],Q[0]],[P[1],J[1],Q[1]],s=18,c=[ink,accent,ink],zorder=4)
ax.text(-.12,-.14,'$p$',fontsize=12);ax.text(.27,.93,'$q_j$',fontsize=12);ax.text(4.01,-.14,'$q_i$',fontsize=12)
ax.text(.025,.43,'$r_j$',fontsize=11,color=accent,ha='right');ax.text(1.9,-.15,'$r_i$',ha='center',fontsize=11,color=ink)
ax.text(2.15,.62,'long direction seen at $q_j$',color='#52615f',fontsize=8,ha='center')
ax.set_xlim(-.31,4.27);ax.set_ylim(-.3,1.16);ax.set_aspect('equal');ax.axis('off')
meta={'Title':'Two angles on a branch of the diameter tree','Author':'Alexander Tolmachev'}
fig.savefig(p/'figure-1.pdf',metadata=dict(meta,CreationDate=datetime(2026,12,27,tzinfo=timezone.utc)))
fig.savefig(p/'figure-1.png',dpi=180,metadata=meta)
