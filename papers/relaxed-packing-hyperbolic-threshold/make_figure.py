from pathlib import Path
from math import exp
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.patches import Rectangle

root = Path(__file__).resolve().parent
plt.rcParams.update({
    'font.family': 'DejaVu Sans', 'font.size': 11,
    'mathtext.fontset': 'stix', 'pdf.fonttype': 42,
})

# Exact relative label pattern. The illustration uses a legitimate choice
# R=2, rho=0.9, h=0.1, and m=3; the second panel is only schematic.
R, rho, h, m = 2, 0.9, 0.1, 3
word = [0]
for j in range(1, m):
    word = word + [j] + word
period = [m] + word
assert word == [0, 1, 0, 2, 0, 1, 0]
assert rho*R > exp(h)
assert sum(rho*R**i for i in word) > exp(h)*R**m

palette = ['#d4e8e2', '#a8d1c5', '#619c90', '#367469']
ink = '#263d41'
fig, (ax, ay) = plt.subplots(1, 2, figsize=(7.1, 3.05),
                            gridspec_kw={'width_ratios':[1.22, 1]})
ax.set_title('Recursive horizontal word', fontweight='semibold',
             color=ink, fontsize=11, loc='left')
ax.set_xlim(-.15, sum(R**i for i in period)+.15)
ax.set_ylim(-.1, 4.1)
ax.axis('off')

def draw_word(axis, labels, x, y, scale=1, height=.54):
    pos = x
    for i in labels:
        width = scale*R**i
        axis.add_patch(Rectangle((pos,y),width,height,
                       facecolor=palette[i],edgecolor='white',linewidth=.75))
        axis.text(pos+width/2,y+height/2,str(i),ha='center',va='center',
                  fontsize=10 if width>=1 else 8,
                  color='white' if i>=2 else ink)
        pos += width
    return pos

def line_label(axis, x1, x2, y, label):
    axis.plot([x1,x2],[y,y], color=ink,lw=.7)
    for x in (x1,x2):
        axis.plot([x,x],[y,y+.08],color=ink,lw=.7)
    axis.text((x1+x2)/2,y-.10,label,ha='center',va='top',color=ink,
              fontsize=10)

draw_word(ax,[0],0,3.55)
ax.text(1.35,3.82,r'$W_0$',va='center',color=ink)
draw_word(ax,[0,1,0],0,2.61)
ax.text(4.35,2.88,r'$W_1$',va='center',color=ink)
end = draw_word(ax,word,0,1.67)
ax.text(end+.35,1.94,r'$W_2$',va='center',color=ink)
end = draw_word(ax,period,0,.49)
line_label(ax,0,R**m,.30,r'$I_3$')
line_label(ax,R**m,end,.30,r'$W_2$')
ax.text(end/2,-.01,'One period',ha='center',va='top',color=ink,
        fontsize=10)

ay.set_title('Horocyclic band schedule',fontweight='semibold',
             color=ink,fontsize=11,loc='left')
ay.set_xlim(-.3,9.2)
ay.set_ylim(-.15,6.1)
ay.axis('off')
# Different scales are intentionally schematic. Equal labels in the
# bottom and top bands use the same palette; the intervening example
# palette is distinct, and the intervening bands are omitted.
xleft,xright = 0,5.2
height=.80
bottom_y,top_y=0.48,4.96
draw_word(ay,period,xleft,bottom_y,(xright-xleft)/sum(R**i for i in period),
          height=height)
draw_word(ay,period,xleft,top_y,(xright-xleft)/sum(R**i for i in period),
          height=height)
# Restore schematic band cells without tiny label text in the right panel.
for item in list(ay.texts):
    item.remove()
# A distinct schematic palette in the next band.
ay.add_patch(Rectangle((xleft,1.30),5.2,.65,
                       facecolor='#eee7d9',edgecolor='white'))
for t in [1.1,2.8,4.3]:
    ay.plot([t,t],[1.30,1.95],color='white',lw=1)
ay.plot([xleft,xright],[bottom_y,bottom_y],color=ink,lw=.8)
ay.plot([xleft,xright],[top_y,top_y],color=ink,lw=.8)
ay.text(-.06,.43,r'$B_n$',va='top',ha='left',color=ink,fontsize=10)
ay.text(-.06,5.83,r'$B_{n+p_j}$',va='bottom',ha='left',color=ink,fontsize=10)
ay.text(2.6,.89,r'$P_j$',ha='center',va='center',color='white',
        fontsize=11, bbox=dict(facecolor='#367469',edgecolor='none',pad=2))
ay.text(2.6,1.62,'Other palette',ha='center',va='center',color=ink,fontsize=9)
ay.text(2.6,5.37,r'$P_j$',ha='center',va='center',color='white',
        fontsize=11, bbox=dict(facecolor='#367469',edgecolor='none',pad=2))
ay.plot([0,5.2],[2.25,2.25],linestyle='dotted',color='#9aa8a6',lw=1)
ay.text(2.6,3.25,'Bands omitted',ha='center',va='center',
        color='#647b79',fontsize=10)
ay.plot([0,5.2],[4.58,4.58],linestyle='dotted',color='#9aa8a6',lw=1)
ay.annotate('',xy=(6.1,top_y),xytext=(6.1,bottom_y+height),
            arrowprops=dict(arrowstyle='<->',color=ink,lw=1.1))
ay.text(6.32,(top_y+bottom_y+height)/2,
        r'$\frac{(p_j-1)h}{\kappa}$'+'\n'+r'$>M_j$',
        ha='left',va='center',color=ink,fontsize=10,linespacing=1.45)
fig.subplots_adjust(left=.025,right=.975,bottom=.11,top=.88,wspace=.22)
fig.savefig(root/'figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig(root/'figure-1.png',dpi=220,facecolor='white')
plt.close(fig)
