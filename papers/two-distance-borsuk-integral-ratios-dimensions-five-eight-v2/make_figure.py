"""Generate the four antipodal pairs in the even half of the 4-cube."""
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
fig, ax = plt.subplots(figsize=(7,1.08))
ax.set_aspect('equal')
ax.set_xlim(-0.65, 20.15)
ax.set_ylim(-0.8, 2.25)
ax.axis('off')
for j, a in enumerate(('0000','0011','0101','0110')):
    for k, bit in enumerate(a):
        x=5.5*j+k
        ax.plot([x,x],[0,1.45],lw=0.85,color='#a5afbe',zorder=1)
        for t in (0,1):
            ax.add_patch(plt.Circle((x,1.45*t),0.29,edgecolor='#103749',
                         facecolor='#137979' if int(bit)==t else 'white',lw=1.35,zorder=2))
    if j<3:
        ax.plot([5.5*j+4.25]*2,[-0.52,1.97],lw=0.9,color='#c2ccd1')
fig.subplots_adjust(0,0,1,1)
fig.savefig('figure-1.pdf',metadata={'CreationDate':None,'ModDate':None})
fig.savefig('figure-1.png',dpi=240)
