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
    e['what_improved']=paragraph(r'For four ternary words the two radii give different answers. At radius $\lfloor n/2\rfloor$ the ordinary test allows only an exponentially small fraction of all words, whereas the average test at budget $n/2$ allows the entire cube. More generally, the size exponent is the upper boundary under the budget constraint of a convex hull built from the ball entropy curve and one point for unrestricted coordinates. The same exponent bounds the geometric mean of the sizes of different families when every choice of one word from each passes the test.')
    e['method']=paragraph(r'In one coordinate, couple the letters in the different rows so that a common random integer bounds the largest number of occurrences of any letter. This yields a product inequality for the disagreement count with any integer cutoff. Applying it to subtuples gives the ordinary radius bound. A ball on one block and unrestricted words on another attain the exponent. Translates of this family cover the cube and give the partition bound.')
    e['scope']=paragraph(r'The estimates for tuples with repetitions have logarithmic error $O_q(\log(n+1))$ in log size and log partition number, uniformly in the tuple length $k$, budget and cutoff for fixed alphabet size $q$. They also give the minimum Rényi color entropy at every order for a uniform word. Testing only distinct words in one family adds at most $\log k$ to the error bound. Matching weighted estimates require a fixed finite set of coordinate types and concern clipped disagreement counts, not the ordinary radius. Agreement of exponents does not imply a common point of all balls or classify finite extremizers.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['DOI', 'Author manuscript', 'DOI', 'arXiv', 'arXiv', 'arXiv', 'OpenCombGeo', 'OpenCombGeo (v3)', 'OpenCombGeo (v2)', 'OpenCombGeo'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
