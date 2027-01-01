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
    e['what_improved']=paragraph(r'For a $d$-Leray complex and a matroid of rank $r\ge d+1$, consider the tolerance $m$ and rank threshold $k$ of Rao’s Conjecture 2.6. Under the strengthened condition (3) the conjectured conclusion holds except for $m=k=2$ and $d\ge2$, where the optimal guarantee is two subsets instead of $d+1$. Under the original condition the parameter classification is complete for $m\le3$. Counterexamples exist whenever $2\le m=k\le d$.')
    e['method']=paragraph(r'Alexander duality gives connectivity of the exchange graph on nonfaces of size $d+1$. This confines the nonfaces in the critical rank case. Counting basis subsets with weights from links then gives the required dimension sum.')
    e['scope']=paragraph(r'For the original condition the classification is incomplete for $m\ge4$. The positive results apply to nerves of convex sets. The counterexamples concern link-Leray dimensions and do not refute an affine-dimension conclusion.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['Journal article','arXiv:0710.1172','arXiv:2305.12360','arXiv:2609.36242'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
