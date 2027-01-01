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
    e['what_improved']=paragraph(r"Any $n$ points in dimension $d\ge 2$ can be completed by adding at most $21n+70$ points. The resulting linear order is uniform in the dimension. For the unit ball, Hausdorff error $O_d(n^{-1/d})$ and spread $O_d(n^{1/d})$ are attainable together. In three dimensions the number of odd plane directions can be reduced to $O(n/\log n)$ for spanning sets of every sufficiently large even size $n$.")
    e['method']=paragraph(r"A configuration of $22$ layers and $48$ points on an auxiliary axis balances every projection. A final affine projection preserves the input and creates no new parallelisms among the secants. For the plane count, approximate invariance of the axis heights under affine maps controls the exceptional directions.")
    e['scope']=paragraph(r"The theorem concerns occupied lines. It neither gives the optimal constant nor settles the corresponding question about hyperplanes in dimensions above two.")
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['arXiv:2610.38864','arXiv:2612.11566','MathWorld'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
