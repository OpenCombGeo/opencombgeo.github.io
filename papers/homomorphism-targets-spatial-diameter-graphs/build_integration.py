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
    e['what_improved']=paragraph(r'Hujter and Lángi showed that certain layered cones occur as diameter graphs in three dimensions. The converse mapping result makes these examples decisive: every spatial diameter graph with sufficiently long odd cycles maps into any prescribed cone over an odd cycle. Thus the targets are precisely the graphs $H$ satisfying $\operatorname{coind}\operatorname{Hom}(K_2,H)\ge 2$. The undecidability theorem answers a question of Simons, Tardif and Wehlau.')
    e['method']=paragraph(r'If any two odd cycles meet, deleting a shortest odd cycle leaves a bipartite graph. Its two parts determine how to round distances to the cycle into levels. A winding estimate in the double cover gives cyclic labels near the cycle; the remaining levels fold alternately onto the apex and its neighbors. For undecidability, a separate construction encodes a group word problem in a double cover of a two-dimensional complex.')
    e['scope']=paragraph(r'For an odd rim length $m\ge3$ and $h\ge1$ layers, odd girth at least $m+3h$ suffices for the map whenever every two odd cycles meet. For finite sets of positive diameter in $\mathbb R^3$ whose diameter graphs have odd girth at least $5k+1$, the maximum $k$-fold Borsuk number is exactly $2k+2$.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['DOI','arXiv','arXiv','arXiv'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
