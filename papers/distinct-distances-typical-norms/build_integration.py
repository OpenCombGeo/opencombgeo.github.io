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
    e['what_improved']=paragraph(r'Put $h=d-1$. For all sufficiently large $n$, the exact minimum number of positive distances among $n$ points affinely spanning $\mathbb R^d$ in a typical norm is $hn-h^2+\lceil n/(2h)\rceil-d^2$, with an extra $h-1$ when $n$ is odd. The leading coefficient $d-1+1/(2d-2)$ contradicts Conjecture 1.5 of Alon and Pinchasi. Near-minimizers are asymptotic to affine cross-polytope prisms, with two layers that are approximate reflections of each other.')
    e['method']=paragraph(r'If the number of distances is linear in the set size, only boundedly many directions share lengths with other directions. Near the minimum, the points lie on parallel lines projecting to the vertices of a cross-polytope. Counting differences along these lines gives the parity correction. A perturbation argument shows that in a typical norm one can match $d^2-1$ transverse lengths with lengths along the lines.')
    e['scope']=paragraph(r'Typical means outside a meagre set of norms in the Hausdorff metric on unit balls. The threshold for the exact formula can depend on the norm and dimension. Separately, over $\mathbb R$ and $\mathbb C$, at least $(d/2-25/8)n$ directions are represented by an ordinary line, one through exactly two of the points. The number of directions of all spanned lines is at least $(dn-\sqrt{nd(n-1-d)})/2$. The stronger conjecture of Alon and Pinchasi on all directions remains open.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['Combinatorica (2001)', 'Discrete & Computational Geometry (2007)', 'arXiv:2110.09053v2', 'arXiv:2302.09058v2', 'arXiv:2508.08870v2', 'arXiv:2610.21415v1'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label.replace('&','&amp;')}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
