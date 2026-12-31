"""Sign sorting for a mirror in the three-line reflection arrangement."""
import math
import matplotlib as mpl
mpl.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch
mpl.rcParams.update({'pdf.fonttype':42, 'font.family':'DejaVu Sans'})
fig, ax = plt.subplots(figsize=(7.1,3.54))
fig.subplots_adjust(left=.01,right=.99,top=.98,bottom=.02)
blue, red, ink = '#24638c', '#a04732', '#252b33'
ax.axvspan(0,3.0,color='#eaf3f8')
ax.axvspan(-3.0,0,color='#fcf1ec')
for slope in (-math.sqrt(3),math.sqrt(3)):
    ax.plot([-1,1],[-slope,slope],lw=1.6,color=ink)
ax.axvline(0,color=ink,lw=2.1)
for sign, color in [(1,blue),(-1,red)]:
    for x,y,label in [(.37,1.22,'++'), (.37,-1.22,'--'),
                      (1.7,-.20,'+-' if sign==1 else '-+')]:
        ax.text(sign*x,y,'$(' + label + ')$',ha='center',va='center',
                fontsize=14,color=color)
    ax.text(sign*1.98,1.22,'positive side' if sign==1 else 'negative side',
            color=color,ha='center',va='center',fontsize=11)
    ax.text(sign*1.30,-1.30,r'$\beta^\perp$' if sign==1 else r'$(t\beta)^\perp$',
            fontsize=12,color=ink,ha='center')
ax.add_patch(FancyArrowPatch((1.68,.16),(-1.68,.16),arrowstyle='-|>',
                             color=blue,lw=1.5,mutation_scale=12,
                             connectionstyle='arc3,rad=.20'))
ax.text(.18,.67,'$t$',color=blue,fontsize=14,ha='center')
ax.set(aspect='equal',xlim=(-3,3),ylim=(-1.5,1.5))
ax.axis('off')
for fmt in ('pdf','png'):
    fig.savefig('figure-1.'+fmt,dpi=180)
