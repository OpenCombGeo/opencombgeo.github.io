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
    e['what_improved']=paragraph(r'Consider $n+1$ pairwise disjoint closed disks in the plane, every three of which meet a common line. Fix a disk $A$. For each other disk divide its radius by the distance of its center from the center of $A$, and let $c_n$ be the smallest ratio. If $nc_n/\log n\to\infty$, a line meeting $A$ meets at least $(1/2-o(1))n$ other disks. For instance, $c_n\ge(\log n)^2/n$ suffices.')
    e['method']=paragraph(r'First take a fixed number of disks at widely separated distances. Their arcs of directions can have small gaps. Collapsing nearby endpoints recovers the circular order, but an apparent contact need not give a line. A nearer disk determines which way to shift the line to restore the contacts needed for the count. A packing bound shows why a random sample typically has the required separation, and a uniform sampling argument transfers the estimate to the full family.')
    e['scope']=paragraph(r'The factor $1/2$ is sharp even when the minimum ratio is at least $1/\sqrt{2}$, by the construction of Garcia, Lidický and Zerbib. The theorem allows unbounded ratios between disk radii but requires a lower bound on angular sizes as viewed from the center of $A$. It gives neither the unrestricted half bound nor an exact rounding rule for general finite families.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['DOI','Hexagon v1','Hexagon v2'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
