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
    e['what_improved']=paragraph('The ordinary chromatic number and the finite independence infimum of a fixed real number field agree with those of real three-space under an even-degree condition at the dyadic completions. A completion of odd local degree instead forces bipartiteness at unit distance. The resulting dichotomy also describes real algebraic subfields.')
    e['method']=paragraph('An affine spectral map sends invariant laws on finite labels to measures on the additive dual. An S-adic suspension, homogeneous-measure classification and passage through all finite levels lead to real characters. At an odd-degree dyadic completion the local bipartite input is the Type I case of the earlier OpenCombGeo article on circular colorings of quadratic graphs over local fields.')
    e['scope']=paragraph('The transfer works for a finite collection of distances with rational squares when every dyadic local degree is even, and preserves one-point marginals and finite target relations. The bipartite alternative concerns unit distance. No numerical evaluation of the Euclidean chromatic number or priority claim for ambient ordinary and measurable chromatic equality is made. Random colorings are understood through finite-dimensional distributions.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['Journal article','arXiv','arXiv','Preprint and sources','OpenCombGeo article','OpenCombGeo article'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
