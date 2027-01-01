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
    e['what_improved']=paragraph(r'The product bound for unions of comparability graphs can be attained by internal tangencies of homothets of a single simplex. For a simplex with $m\ge3$ facets and clique number at most $w\ge2$, the maximum chromatic number and the supremum of the fractional chromatic number are both $w^m$. At arbitrarily large prescribed girth the corresponding value is $2^m$ exactly for $m\ge5$ among these simplices.')
    e['method']=paragraph(r'Each facet direction gives a partial order by containment with a common supporting hyperplane. For a simplex, one can prescribe all support coordinates independently. The construction matches groups of copies with a shared coordinate so that the restrictions on independent sets multiply across the orders. For a nonpolytope, exposed points of the polar allow the realization of induced subgraphs of Hamming graphs.')
    e['scope']=paragraph(r'Only containment with boundary contact counts as an edge. The examples can share an interior point and have distinct scales arbitrarily close to one. For a polygon with $m$ sides, girth greater than four gives a list coloring bound of $2m$; for a three-dimensional polytope with $m$ facets, girth greater than $4m+8$ gives an ordinary coloring bound of $2m$. Only the lower bound for a prescribed number of normalized contact vectors uses the preprint of Ganz.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['DOI','arXiv','DOI','arXiv','arXiv','Hexagon','OpenCombGeo','OpenCombGeo'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
