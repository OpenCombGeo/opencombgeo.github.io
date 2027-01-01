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
    e['what_improved']=paragraph(r'Every regular polygon of prime-power order $m\ge3$ is diameter-Ramsey. The spherical witnesses for a polygon of unit circumradius can have radius $\sqrt{m/(m-1)}$ for odd $m$ and $(1-2^{-s})^{-1/2}$ for $m=2^a$, $s\ge4a$. The odd construction also classifies its diametral pairs.')
    e['method']=paragraph('Polynomial Hales--Jewett yields a monochromatic progression in an additive group of phase words. For odd orders, a quadratic character matrix on projective lines bounds the distances. For powers of two, Boolean sign modulation and support estimates for polynomials control differences taking the antipodal residue.')
    e['scope']=paragraph('The exact theorem covers prime-power orders, not general mixed orders. The obstruction for orders with distinct prime factors applies only to the bounded-degree additive phase-word construction with all subset directions of full diameter. Nearcircumsphere and almost diameter-Ramsey results for every regular polygon follow from earlier work.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['PAMS','Annals of Mathematics','arXiv:1702.03707','arXiv:2608.10865','Hexagon:2611.00890v1'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
