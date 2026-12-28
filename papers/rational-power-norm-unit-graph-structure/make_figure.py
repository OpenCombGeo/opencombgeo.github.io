import os
os.environ.setdefault('SOURCE_DATE_EPOCH','1798416000')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle
from datetime import datetime, timezone
from pathlib import Path
p=Path(__file__).resolve().parent
plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.linewidth':.8,'pdf.fonttype':42})
fig=plt.figure(figsize=(10.1,3.8))
a=fig.add_axes([.04,.52,.92,.4])
a.set_xlim(0,32);a.set_ylim(-.45,1.3);a.axis('off')
segments=[(1,2,'#d9eae4','grid'),(3,11,'#ededed','odd denominators\nother bounds ?'),(12,15,'#afd6c9','all odd\nprime powers'),(16,23,'#9dacd4','connected\ntriangle-free'),(24,31,'#ccd3e8','connected\ntriangles exist')]
for low,high,c,l in segments:
 a.add_patch(Rectangle((low-.5,0),high-low+1,.78,facecolor=c,edgecolor='#2a3e45',lw=.8))
 a.text((low+high)/2,.39,l,ha='center',va='center',fontsize=9)
a.text(.5,1.05,'Numerator 4: component phases; triangle threshold shown for p = 4/3',fontweight='bold',ha='left')
for x in [1,3,12,16,24,31]: a.text(x,-.1,str(x),ha='center',va='top',fontsize=9)
a.text(32,-.1,'d',ha='left',va='top',fontsize=9)
b=fig.add_axes([.08,.03,.84,.42]);b.axis('off');b.set_xlim(-4,25);b.set_ylim(-.75,3.5)
b.text(-3.6,3.25,'A rational unit triangle in 24 coordinates',fontweight='bold')
for i in range(3):
 y=2-i
 b.text(-.4,y+.34,f'v{i+1}',ha='right',va='center')
 for j in range(24):
  active=(j//8==i)
  b.add_patch(Rectangle((j+.12,y),.8,.65,facecolor='#4b8f82' if active else '#f0f3f5',edgecolor='#a5adb0',lw=.5))
for j in range(3): b.text(4+8*j,-.12,'8 coordinates',ha='center',va='top',fontsize=9)
b.text(24.2,1.4,'1/8',color='#326e64',fontsize=9)
fig.savefig(p/'figure-1.pdf',metadata={'CreationDate':datetime.fromtimestamp(1798416000,timezone.utc),'ModDate':datetime.fromtimestamp(1798416000,timezone.utc)})
fig.savefig(p/'figure-1.png',dpi=180)
