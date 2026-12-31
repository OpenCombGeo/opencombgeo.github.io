import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

fig, axs = plt.subplots(1, 2, figsize=(7.1, 3.2), constrained_layout=True)
xs = np.array([-2., -1., 0., 1., 2.])
xx = np.linspace(-2.2, 2.2, 400)
for ax, a, title in zip(axs, (1.5, 1.0), ('Proper included tight subset', 'All included points tight')):
    ax.plot(xx, xx**2, color='#8c99a5', linewidth=1.6, zorder=1)
    ax.plot(xx, a*xx, color='#273b51', linewidth=1.7, zorder=2)
    ax.fill_between(xx, -2.0, a*xx, color='#dcebf6', alpha=.65, zorder=0)
    vals=a*xs-xs**2
    included=(xs==0)|(xs==1)
    tight=np.isclose(vals,0)
    for x, ins, ti in zip(xs,included,tight):
        ax.scatter([x],[x*x],s=64 if ti else 38,
                   facecolor=('#ffffff' if ti else '#2876a7') if ins else '#828a94',
                   edgecolor='#1b5279' if ins else '#5d6670',
                   linewidth=1.8 if ti else .8,zorder=4)
    ax.annotate('tight', (0,0), xytext=(-1.95,-.22),
                fontsize=8, arrowprops={'arrowstyle':'->','color':'#40566b','lw':.8})
    if a==1.5:
        ax.annotate('strictly included', (1,1), xytext=(-.10,3.8), ha='center',
                    fontsize=8, arrowprops={'arrowstyle':'->','color':'#40566b','lw':.8})
    else:
        ax.annotate('supported edge', (.68,.68), xytext=(-.10,3.8), ha='center',
                    fontsize=8, arrowprops={'arrowstyle':'->','color':'#40566b','lw':.8})
    ax.set_xlim(-2.25,2.25)
    ax.set_ylim(-1.0,5.1)
    ax.set_aspect('equal', adjustable='box')
    ax.set_title(title, fontsize=11, pad=8)
    ax.set_xlabel('x')
    ax.set_ylabel('z')
    ax.spines[['top','right']].set_visible(False)
    ax.tick_params(labelsize=8)
fig.savefig('figure-1.png',dpi=250,facecolor='white',metadata={'Software':'OpenCombGeo'})
plt.close(fig)
