from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
p=Path(__file__).resolve().parent
fig,ax=plt.subplots(1,2,figsize=(8.6,2.7),gridspec_kw={'wspace':0.27})
colors=['#e6e9eb','#174c5b','#9c5636','#8094a0']
for a,title,rows in zip(ax,
    ('Star and avoiding hyperplanes','Fano product (dimension four)'),
    ((('Zero subspace','1'),('Planes through a line',r'$2^{n-1}-1$'),('Hyperplanes avoiding it',r'$2^{n-1}$')),
     (('Zero subspace','1'),('Complementary line','1'),('Planes in a three-space','7'),('Three-spaces containing line','7')))):
    a.set_xlim(0,1);a.set_ylim(0,1);a.axis('off')
    a.text(.5,.96,title,fontsize=11,weight='medium',ha='center',va='top')
    y0=.78
    n=len(rows)
    for i,(label,num) in enumerate(rows):
        y=y0-i*.187
        c=colors[i] if len(rows)==4 else colors[0] if i==0 else colors[1] if i==1 else colors[2]
        a.add_patch(plt.Rectangle((.025,y-.105),.95,.15,color=c,ec='none'))
        textcol='#29353b' if i==0 else 'white'
        a.text(.055,y-.03,label,ha='left',va='center',fontsize=9,color=textcol)
        a.text(.94,y-.03,num,ha='right',va='center',fontsize=11,color=textcol)
fig.savefig(p/'figure-1.pdf',bbox_inches='tight',pad_inches=.05)
fig.savefig(p/'figure-1.png',dpi=180,bbox_inches='tight',pad_inches=.05)
