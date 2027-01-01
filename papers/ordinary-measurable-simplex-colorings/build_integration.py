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
    e['what_improved']=paragraph(r'Fix a finite palette. If every finite set of points with real algebraic coordinates can be colored to avoid the prescribed monochromatic simplices, then all of $\mathbb R^d$ can be so colored with Lebesgue measurable classes. The infimum of the finite independence ratios equals the maximum upper density of a measurable avoiding set, for both centered cubes and translated cubes. For unit regular simplices of dimension $1\le s<d$, tests in $\mathbb Q(\sqrt2)^d$ suffice. This proves the corresponding cases of Conjecture 5.9 in the thesis of Castro-Silva.')
    e['method']=paragraph(r'Fix every vertex of a simplex except one. Positive codimension leaves room for the last vertex to move on a circle while preserving every edge length. Along a sequence of distinct exact completions approaching the original vertex, a spectral decomposition gives weak convergence of the corresponding color indicator to its conditional expectation. The other factors stay fixed, so the forbidden pattern still has probability zero after this replacement. Repeating the argument one vertex at a time transfers constraints involving more than two labels.')
    e['scope']=paragraph(r'The theorem assumes $d\ge 3$, positive codimension, real algebraic squared edge lengths and a finite palette. It allows arbitrary families of such simplices with $2\le k\le d$ vertices and prescribed forbidden color patterns on ordered copies. It does not cover the plane or full-dimensional simplices, or compare infinite cardinals. For pairs alone the transfer over real algebraic coordinates follows from the December 2026 theorem of OpenAI. Here the extensions concern constraints on three or more vertices and finite tests over suitable fixed number fields.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['arXiv','Thesis','DOI','arXiv','arXiv','Preprint','OpenCombGeo','OpenCombGeo'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
