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
    e['what_improved']=paragraph(r'Biniaz, Bose, Maheshwari and Smid asked whether the bound $n-1$ could be lowered for $n>6$. For every even $n$ some configuration attains it. If deleting one point leaves a convex configuration and $n\ge4$, the original hull must be a triangle, and that condition suffices. The rounds are unique up to order.')
    e['method']=paragraph(r'Place the extra point below the tangents at the chosen parabola points. Its edge in each round avoids the convex polygon, while the other pairs nest. Every round consumes at least one polygon side. A full packing can afford only one per round, forcing all the pairs. For $n\ge6$, if $t$ spokes cross their prescribed neighboring chords, the packing loses at least $\lceil t/2\rceil$ rounds.')
    e['scope']=paragraph(r'The maximum over configurations is not a guarantee for every set. Without the deletion hypothesis a triangular hull need not suffice. In a full packing every triangle of hull vertices encloses an odd number of points. A split into two mutually avoiding sets of size at least two is impossible. Whether more than three hull vertices are possible remains open here.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['Journal article','Doctoral dissertation','SLOP, Note 388']):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
