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
    e['what_improved']=paragraph('Bogosel had integrated the prescribed directions along paths. We show that no two resulting points coincide and that no distance exceeds one, proving Conjecture 9. We also establish stable convergence in the sense of Bogosel’s Definition 4, ruling out the multiplicities discussed in his Remark 7 for limits of exact extremal sets.')
    e['method']=paragraph('We glue Liu’s local upper filling on both rectangles of each antipodal pair to the functions on the polygons. The glued function is convex, and subtracting it from the Euclidean norm also gives a convex function. Together these two facts give the missing distance bounds. The directions where the ball polytope has width greater than one recover the open rectangles. The support points at their corners recover the endpoints of the dual edges.')
    e['scope']=paragraph(r'For two extremal sets of possibly different sizes, let $\delta$ be the uniform distance between the width functions of their ball polytopes. The peak width excesses can be partially matched with error at most $\delta$, leaving only peaks of height at most $2\delta$ unmatched. The existence result for the spherical length functional assumes a vertex bound. It neither identifies the maximizer nor establishes attainment within a prescribed graph.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['arXiv','arXiv','arXiv','arXiv','Hexagon'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
