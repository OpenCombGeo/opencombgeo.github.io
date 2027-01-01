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
    e['what_improved']=paragraph(r'For each $d\ge 4$, split $\mathbb Z^d$ into two repetitive sets. In either set every site has $2d-4$ neighbors of its own color and four of the other color. In every local limit of translates of either set, the balls of radius $1/2$ remain totally separable, their contact graph is connected and $(2d-4)$-regular, and the packing has no nonzero translation period.')
    e['method']=paragraph(r'Start with alternating layers of codimension two. Reverse colors on selected fibers of integer linear maps. The switches preserve the neighbor counts and connect layers of the same color. An irrational rotation determines which fibers to switch. Recovering those fibers from the colors rules out periods. In a local limit the selection may change, but each family of switches remains nonempty, so the connectivity proof applies again.')
    e['scope']=paragraph(r'Reid did not specify a notion of aperiodicity. Here the requirement extends to the whole translation hull. The neighbor counts in dimension four already follow from the work of van Hintum; the construction also enforces connectivity and aperiodicity in both colors. It does not assert that the local counts alone force aperiodicity.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['arXiv']*6,strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
