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
    answer=card['answer']
    spans=s['reviewed_spans'][hashlib.sha256(answer.encode()).hexdigest()]
    for phrase,term in [('tolerance t,','t'),('the n sets','n'),('order log log n members','log log n')]:
        start=answer.index(phrase)+phrase.rindex(term)
        spans.append([start,start+len(term),term])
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
    e['what_improved']=paragraph(r'The critical hypergraph bound gives $O_d((t+1)^d)$ for tolerance $t$. For convex sets in fixed dimension $d\ge 3$, the upper bound saves one power and the lower construction matches it in order. Even a fixed number of members need not cover all points of maximum depth when that depth is $n-o(n)$.')
    e['method']=paragraph(r'At an isolated vertex, one of two opposite linear objectives has a unique optimum certified by at most $d-1$ constraints in addition to the ambient polytope. Sampling bounds the number of such vertices. For the lower bounds, nested choices of coordinate levels control which sets a deepest point misses.')
    e['scope']=paragraph(r'For $d$-Leray complexes with $d\ge 2$ and a fixed positive integer $a$, the least deficit from $n$ allowing every $a$-set to miss some maximum face has order $n^{1-((d-1)/d)^a}$. The matching examples are $d$-collapsible. Realizability as convex nerves is not asserted. This does not settle whether sufficiently high relative depth in the plane forces two members to cover all deepest points.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['DOI','DOI','arXiv','DOI','arXiv'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
