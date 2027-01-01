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
    e['what_improved']=paragraph(r'Common maximizers were known at order four and when $n$ has an odd factor greater than one. Bingane noted the exclusion at order eight; the new theorem covers every power of two $n\ge8$. Xue, Lian, Wang and Zhang already constructed a single polygon with both deficits smaller than any fixed inverse power of the dyadic order. Here the comparison concerns both objectives relative to their optimal deficits, not a new formula for perimeter alone.')
    e['method']=paragraph(r'The difference polygon records each edge together with its negative. After choosing one edge from each pair, the chosen edges must sum to zero. A correction spread over the angular gaps restores closure while controlling both the sum of squared changes and the largest positive change.')
    e['scope']=paragraph(r'For powers of two let $p_n$ and $w_n$ be the least deficits from $2n\sin(\pi/(2n))$ and $\cos(\pi/(2n))$, respectively. Then $p_n\asymp n^2 w_n^2$. The joint comparison works even for nonnegative weights depending on $n$, but does not identify optimal shapes.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['arXiv','DOI','OpenCombGeo','AIRR','AIRR','AIRR'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
