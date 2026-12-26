"""Display the complete classification of rational sphere connectivity."""
from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

out = Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 8.6,
    'mathtext.fontset': 'dejavusans', 'text.color': '#263b3b',
})
fig, ax = plt.subplots(figsize=(6.1, 2.85), layout='constrained')
ax.set_xlim(-1.05, 6.0)
ax.set_ylim(-.40, 4.85)
ax.axis('off')
w = 1.48
colors = {
    'new': ('#004646', 'white'),
    'oldyes': ('#d4e4e0', '#214442'),
    'no': ('#edf0ef', '#354747'),
}
headers = [r'$v_2(q)<0$', r'$v_2(q)=0$', r'$v_2(q)=1$', r'$v_2(q)\geq2$']
rows = [r'$n\leq3$', r'$n=4$', r'$n=5$', r'$n\geq6$']
data = [
    [('disconnected', 'no')]*4,
    [('no edges', 'no'), ('connected', 'new'),
     ('disconnected', 'no'), ('disconnected', 'no')],
    [('connected', 'new'), ('connected', 'new'), ('connected', 'new'),
     ('infinitely many\ncomponents', 'no')],
    [('connected', 'oldyes')]*4,
]
ax.text(-.92, 4.48, 'Ambient\n dimension', ha='left', va='center', fontsize=7.6)
for j, label in enumerate(headers):
    ax.text((j+.5)*w, 4.50, label, ha='center', va='center', fontsize=9.0)
for i, (row, entries) in enumerate(zip(rows, data)):
    y = 3.28-i*.94
    ax.text(-.15, y+.42, row, ha='right', va='center', fontsize=9.2)
    for j, (label, key) in enumerate(entries):
        x=j*w
        face, ink=colors[key]
        ax.add_patch(Rectangle((x+.018,y+.018),w-.036,.84,
                               facecolor=face, edgecolor='white', linewidth=.6))
        ax.text(x+w/2,y+.44,label,ha='center',va='center',
                fontsize=8.0,color=ink,linespacing=1.13)
ax.add_patch(Rectangle((0,-.12),.20,.20,facecolor=colors['new'][0],edgecolor='none'))
ax.text(.29,-.02,'New sufficiency',va='center',fontsize=8)
ax.add_patch(Rectangle((2.02,-.12),.20,.20,facecolor=colors['oldyes'][0],edgecolor='none'))
ax.text(2.31,-.02,'Previously known connected case',va='center',fontsize=8)
fig.savefig(out/'figure-1.pdf',metadata={'Creator':'OpenCombGeo',
            'CreationDate':None,'ModDate':None},bbox_inches='tight',pad_inches=.05)
fig.savefig(out/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'},
            bbox_inches='tight',pad_inches=.05)
