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
    spans,=s['reviewed_spans'].values()
    for expr in ('Q','1/(2|Q|)'):
        i=card['answer'].index(expr)
        spans.append([i,i+len(expr),expr])
    spans.sort()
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
    e['what_improved']=paragraph(r'Balitskiy, Mitrofanov and Polyanskii found four candidate covers for certain nonregular hexagons. For the family below the area bound is now proved, and there are no other minimizers up to translation.')
    e['method']=paragraph(r'It suffices to fit three segments and two triangles by translation. Join the ends of the horizontal test segment to a highest and a lowest point of the cover. The resulting two triangles give an initial area bound. The other tests force extra area whenever the cover is too short to attain the bound by those two triangles alone.')
    e['scope']=paragraph(r'The dual unit ball is $Q=\{(u,v): |u|\le a,\ |v|\le b,\ |u+v|\le b\}$ with $0<a\le 3/11$ and $a+2b=1$. The minimum area is $1/(2|Q|)$. Equivalently, $c_{\mathrm{EHZ}}(K\times Q)^2\le 2|K|\,|Q|$ for every planar convex body $K$, with equality precisely for translates of positive dilates of the four covers. The parameter range is not claimed to be sharp.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['arXiv'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
