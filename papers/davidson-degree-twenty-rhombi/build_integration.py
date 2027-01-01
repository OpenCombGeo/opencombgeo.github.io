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
    e['what_improved']=paragraph(r'A finite subgraph has circular chromatic number at least four. Any proper four-coloring realizes all three cyclic orders on rainbow rhombi in every translate of that subgraph. With colors labeled by pairs of bits, at least 216 of every 2046 consecutive directions exhibit all three nonzero differences. On finite additive quotients of order divisible only by $2,3,5,7$, every four-color assignment has conflict rate at least $1/62$. Without loops the fractional chromatic number is at least $122/29$.')
    e['method']=paragraph(r'An absent cyclic order would lift the color increments to a height function, contradicting a finite system of inequalities. A separate parity count bounds the number of directions missing a difference. Character averages control conflicts, even when periods at distinct primes share factors. A product with a finite plane graph then bounds the density of open monochromatic patches.')
    e['scope']=paragraph(r'The steps are $\pm\alpha^j$ for $j\ge0$, where $\alpha$ is any unit-modulus root of the specified polynomial. The conflict rate samples a uniform vertex and an independent uniform index over one period, counting repeated steps and loops. In the joint space of nonexpanding embeddings and the four local completions, no proper four-coloring extends to a map continuous almost everywhere. Ordinary four-colorability of the original graph remains open.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['DOI','arXiv','GitHub','OpenCombGeo','Hexagon','arXiv'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
