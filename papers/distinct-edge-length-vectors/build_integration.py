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
    e['what_improved']=paragraph(r'A fixed connected graph on $v$ vertices gives at least $c n^{v-1}$ distinct lists of edge lengths on every set of $n$ points in the Euclidean plane if and only if it has no bridge. Two triangles joined by an edge disprove the proposed minimum-degree criterion. On the square grid the number of lists has order $n^{v-1}/(\log n)^{b/2}$ for $b$ bridges.')
    e['method']=paragraph('The proof counts collisions of long cycles with a common pin. For triangles it groups pairs of placements by the number of points matched by their direct isometry. Starting with the triangle whose motion matches the fewest points, up to a factor of two, avoids a logarithmic loss. A separate tangent-space argument transfers rigidity to polynomial measurements.')
    e['scope']=paragraph(r'The planar characterization is unpinned. A connected spanning union of cycles of length at least four suffices for the pinned bound. For graphs rigid in $\ell_p^d$, the pinned result covers even $p\ge4$ in dimension three and even $p$ with $p-1\ge(d-1)^{2d-3}$ for $d\ge4$.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['arXiv:1805.08065', 'arXiv:2010.14210v3', 'arXiv:2505.06590v1', 'arXiv:2611.32669v1'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
