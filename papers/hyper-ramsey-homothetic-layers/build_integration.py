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
    e['what_improved']=paragraph(r'Every isosceles trapezoid is hyper-Ramsey. More generally, suppose $F$ has Gaussian witnesses: finite rational scalar slice laws converging in quadratic Wasserstein distance to the centered Gaussian with variance $r(F)^2$, each having exponentially small relative avoidance number. If $b_1,\ldots,b_m$ are affinely independent centers in a perpendicular space, and $l_i\in\mathbb R$ are arbitrary signed scales, then $\bigcup_{i=1}^m\{(b_i,l_if):f\in F\}$ has Gaussian witnesses. Thus for any fixed sphere radius strictly larger than its circumradius there exist witnesses of at most exponential size whose relative avoidance number is exponentially small. The result extends beyond subsets of products of simplices.')
    e['method']=paragraph('Joint-type supersaturation supplies many tuples in large slices. Active mixtures of affine scalar rows and a diagonal averaging argument synchronize congruent copies in all layers. Common additive smoothing nearly equalizes their marginal laws, a small inactive measure equalizes them exactly, and perturbation of layer distances and the implicit function theorem give exact squared-distance moments.')
    e['scope']=paragraph('The operation requires affinely independent layer centers in a perpendicular subspace, and a base with Gaussian witnesses. It includes right pyramids and signed homothetic simplex frusta but gives no result for arbitrary oblique pyramids, general cyclic quadrilaterals, or optimal exponential constants. Ordinary Ramsey properties were already established for cyclic trapezoids and all cyclic quadrilaterals. Simplices, products and crosspolytopes are not new hyper-Ramsey examples.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['Author PDF','DOI','Author PDF','DOI','arXiv:2211.17150','arXiv:2608.09649','arXiv:2608.10865','Preprint','Hexagon 2611.00890'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
