from pathlib import Path
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from datetime import datetime, timezone
from matplotlib.ticker import MultipleLocator
D=Path(__file__).parent
units=[35,111,168,158,157,164,137,165,165,165,301,165,165,157,162,155,162,167,129,61]
f,ax=plt.subplots(figsize=(8,2.4),layout='constrained')
ax.bar(range(20),units,color=['#aa633a' if g==10 else '#3a7292' for g in range(20)],width=.72)
ax.set(xlabel='Insertion gap',ylabel='Forced literals',xticks=range(20),ylim=(0,340))
ax.spines[['top','right']].set_visible(False)
ax.yaxis.set_major_locator(MultipleLocator(100))
ax.grid(axis='y',alpha=.2,zorder=0)
ax.annotate('2 splits',xy=(10,301),xytext=(12,315),arrowprops={'arrowstyle':'-','color':'#aa633a'},fontsize=9)
f.savefig(D/'figure-1.pdf',metadata={'CreationDate':datetime(2026,12,30,tzinfo=timezone.utc),'ModDate':datetime(2026,12,30,tzinfo=timezone.utc)})
f.savefig(D/'figure-1.png',dpi=180,metadata={'Software':'OpenCombGeo'})
