from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

ROOT = Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family': 'DejaVu Sans',
    'font.size': 9,
    'pdf.fonttype': 42,
    'savefig.facecolor': 'white',
})
fig, ax = plt.subplots(figsize=(6.1, 3.15))
ax.set_aspect('equal')
ax.set_xlim(-2.10, 7.35)
ax.set_ylim(-0.15, 5.30)
ax.axis('off')

# An illustrative rank-three multihypergraph incidence matrix.
# A and D form a matching; B and C are unselected; row 7 is uncovered.
cols = ['A', 'B', 'C', 'D']
supports = [{0, 1, 2}, {1, 3, 6}, {0, 4, 6}, {3, 4, 5}]
chosen = {0, 3}
blue, navy, gray = '#d7e8f4', '#234d71', '#d2d6d9'
ink, orange = '#202830', '#a35424'
x0, y0, dx, dy = 0.0, 3.85, 0.78, 0.50
for j, label in enumerate(cols):
    x = x0 + j*dx
    ax.text(x, 4.52, label, ha='center', va='center',
            weight='bold' if j in chosen else 'normal',
            color=navy if j in chosen else ink)
    if j in chosen:
        ax.add_patch(Rectangle((x-.35, y0-6*dy-.23), .70, 3.46,
                               facecolor='#edf4f9', edgecolor=navy,
                               linewidth=1.15, zorder=0))
for i in range(7):
    y = y0-i*dy
    ax.text(-.58, y, f'T{i+1}', ha='right', va='center',
            color=orange if i == 6 else ink)
    for j in range(4):
        x=x0+j*dx
        if i in supports[j]:
            fc=navy if j in chosen else gray
            ax.add_patch(Rectangle((x-.16,y-.16),.32,.32,facecolor=fc,
                                   edgecolor='none',zorder=3))
        else:
            ax.plot(x,y,'.',color='#b7bfc6',markersize=2.7,zorder=2)
ax.text(-.68,4.52,'t-orbits',ha='right',va='center',color=ink)
ax.text(1.17,4.98,'m-orbits',ha='center',va='center',color=ink)

# Braces and explanation, without suggesting actual finite parameters.
xline=2.90
ax.plot([xline,xline+.15,xline+.15,xline],[y0+.18,y0+.18,y0-5*dy-.18,y0-5*dy-.18],
        color=navy,lw=1.2)
ax.text(xline+.30,y0-2.5*dy,'Covered by the\nmatching A, D',
        ha='left',va='center',color=navy)
ax.annotate('Complete this orbit', xy=(2.65,y0-6*dy), xytext=(3.20,y0-6*dy),
            ha='left',va='center',color=orange,
            arrowprops=dict(arrowstyle='->',color=orange,lw=1.0,shrinkA=2,shrinkB=1))

fig.subplots_adjust(left=.03,right=.99,top=.98,bottom=.03)
fig.savefig(ROOT/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(ROOT/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
plt.close(fig)
