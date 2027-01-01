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
    e['what_improved']=paragraph(r'The inversion theorem allows the shared inversion to involve any two values, not just consecutive ones, and covers all $1\le k\le n/32$. For Kendall distance, the sufficient rank for an exact classification drops from quadratic to linear in the radius.')
    e['method']=paragraph(r'Encode each permutation by counting, for each letter, the smaller letters to its right. A spectral estimate identifies a frequent coordinate. Counting the words lost by departing from the corresponding star proves the intersection theorem. For the diameter problem, compress the family and compare the number of words in high layers with the number missing from the layer of $r$ inversions. In the odd case the intersection theorem controls the extra layer of $r+1$ inversions.')
    e['scope']=paragraph(r'The permutations have $n+1$ letters. For integers $r\ge 1$ and $n\ge 32(r+1)$, the only maximizers for diameter at most $2r$ are balls of radius $r$. For diameter at most $2r+1$ they are unions of two such balls whose centers differ by one adjacent swap. These sufficient bounds do not settle the full middle-rank conjecture or the diameter problem for arbitrary radii.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['arXiv','arXiv','OpenCombGeo (v2)','OpenCombGeo'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
