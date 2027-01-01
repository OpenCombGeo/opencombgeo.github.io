"""Generate this manuscript's reviewed presentation sidecars."""
from pathlib import Path
import hashlib,json,runpy,shutil,subprocess,sys,tempfile
from lxml import html
root=Path(__file__).resolve().parent;public=Path(sys.argv[1]).resolve();assert public!=root
card=json.loads((root/'card.json').read_bytes());slug=card['slug']
with tempfile.TemporaryDirectory(prefix='integration-one-',dir=root) as d:
    stage=Path(d);(stage/'papers'/slug).mkdir(parents=True);(stage/'reading'/slug).mkdir(parents=True);(stage/'tools').mkdir()
    shutil.copyfile(root/'card.json',stage/'papers'/slug/'card.json');shutil.copyfile(root/'index.html',stage/'reading'/slug/'index.html')
    s=json.loads(subprocess.check_output([sys.executable,'-B',str(public/'propose_card_math.py'),str(stage)],text=True));assert s['format']=='literal-span-v1' and not s['unresolved'],s['unresolved']
    (root/'reviewed-card-spans.json').write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
    old=sys.argv[:]
    try:
        sys.argv=[str(public/'collect_note_public_excerpts.py'),str(stage)]
        collector=runpy.run_path(str(public/'collect_note_public_excerpts.py'))
    finally:sys.argv=old
    x=json.loads((stage/'tools/note_public_excerpts.json').read_bytes());assert list(x['entries'])==[slug]
    e=x['entries'][slug];assert e['reader_sha256']==hashlib.sha256((root/'index.html').read_bytes()).hexdigest()
    doc=html.fromstring((root/'index.html').read_bytes());ids=set(doc.xpath('//@id'));visible=collector['visible'];safe=collector['safe_html']
    def paragraph(tex):
        result=subprocess.check_output(['pandoc','-f','latex','-t','html5','--mathml','--wrap=none'],input=tex,text=True)
        return safe(html.fragment_fromstring(result),slug,ids)
    e['what_improved']=paragraph(r'Let $B_n$ be the unit ball of the $\ell_p$ sum of $n$ copies of a fixed normed space of dimension $d$, where $1\le p<\infty$. At each fixed $0<D<1$, covering a fraction $\exp(-o(n))$ by $\exp(nd\log(1/D)+o(n))$ diameter-$2D$ cells is equivalent to the Gibbs convolution identity $G=DG^\prime+Y$ in law, with $G^\prime$ an independent copy independent of $Y$ and density of $G$ proportional to $\exp(-N^p)$. In the sharp case full translative coverage requires at most $n^{O(1)}D^{-nd}$ translates; otherwise at most $\exp(nd(\log(1/D)+\varepsilon))$ cells cover less than $\exp(-\varepsilon nd)$ of the volume for some $\varepsilon>0$ and all sufficiently large $n$. Polyhedral blocks of dimension $d\ge2$ attain sharpness exactly when $p=1$ and the block is linearly isometric to $\ell_1^d$. For smooth norms sharpness holds exactly when $p\in\{1,2\}$ and the norm comes from an inner product.')
    e['method']=paragraph('Conditional reflected quantile couplings in a countable family of orthonormal frames yield the convolution condition. A vector form of the scalar interpolation and band argument proves sufficiency. Jumps across the linearity cones and a planar Fourier obstruction classify polyhedral norms. Homogeneous Fourier analysis, curvature estimates and a multivariate stationary phase adaptation of the scalar complex-ray argument handle smooth nonpolynomial potentials. For higher polynomial powers, propagation of zeros matches complex saddle expansions to all orders, forcing a symmetry of the level density that contradicts transitivity on the critical values.')
    e['scope']=paragraph('Smoothness means infinitely differentiable off the origin. Exact rates in the deficit regime remain open; the classification does not cover every rough norm. The ordinary scalar cases and the scalar additive deconvolution and covering machinery are prior; the new claims concern repeated vector blocks.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['Numdam','arXiv:1904.04619','Journal article','Math Not Slop','arXiv:2608.17232','arXiv:2612.46396','AIRR.SCIENCE','OpenCombGeo','OpenCombGeo'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
