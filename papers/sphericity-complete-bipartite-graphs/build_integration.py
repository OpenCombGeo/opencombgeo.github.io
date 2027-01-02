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
    for field,terms in [('question',['N']),('answer',['N ≥ 3','N−⌊(N+1)/4⌋−1'])]:
        value=card[field]
        spans=s['reviewed_spans'].setdefault(hashlib.sha256(value.encode()).hexdigest(),[])
        revised=[[value.index(x),value.index(x)+len(x),x] for x in terms]
        assert all(any(a<=i<j<=b for a,b,_ in revised) for i,j,_ in spans),spans
        spans[:]=revised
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
    e['what_improved']=paragraph(r'The maximum sphericity over all graphs on $N\ge3$ vertices is $D(N)=N-\lfloor(N+1)/4\rfloor-1$. The balanced complete bipartite graph attains it. For $a\ge b\ge1$, the sphericity of $K_{a,b}$ equals its contact dimension: $b-1$ plus the least dimension admitting $a$ unit vectors with pairwise inner products strictly below $1/(b+1)$.')
    e['method']=paragraph(r'For the upper bound, a packing of triples spanning an odd number of edges helps select pairs of vertices that can share a coordinate axis. For the lower bound, a signed squared-distance matrix yields a spherical code. A weighted cut and a compression of two pairs show that among $2d+1$ unit vectors in dimension $d$ some two have inner product at least $1/(2d+1)$.')
    e['scope']=paragraph(r'For all sufficiently large $N$, the maximizer is unique up to isomorphism exactly when $N$ is one or two modulo four. If vertices must lie on a unit sphere and every edge must be shorter than every nonedge, the least sphere dimension sufficient for every graph is $D(N)$ for $N\ge3$, except at orders five and six, when it is $D(N)-1$.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['DOI']*5+['arXiv source'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
