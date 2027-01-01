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
    for token in ('q','n','2nD','nD','1/q'):
        a=answer.index(' '+token+('.' if token=='n' else ' '))+1
        spans.append([a,a+len(token),token])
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
    heads=[q for q in doc.xpath('//h2') if collector['substantive_head'](q)]
    assert len(heads)==10
    e['proof_outline']=[{'id':q.get('id'),'text':visible(q),'html':safe(q,slug,ids,inner=True)} for q in heads]
    def paragraph(tex):
        result=subprocess.check_output(['pandoc','-f','latex','-t','html5','--mathml','--wrap=none'],input=tex,text=True)
        return safe(html.fragment_fromstring(result),slug,ids)
    e['what_improved']=paragraph(r'For normalized metrics on $q\ge3$ points, the sharp universal endpoint for equality of the rates is $2/[3(q-1)]$. Up to this endpoint the logarithms of the two counts differ by at most $O_q(\log(n+1))$. If every point has the same distance multiset, the sharp endpoint is $1/q$.')
    e['method']=paragraph('A weighted inequality for two functions passes to products and bounds the weight of each cell. A first variation of the covering linear program retains the distances between letters. This yields the required lower bound on the total weight at a maximizing scale even when the deficit is concentrated on two letters.')
    e['scope']=paragraph(r'The sharpness statements concern balls centered in the word space. A ternary equilateral cluster with any remaining letters far apart separates the rates just beyond $2/[3(q-1)]$. Allowing centers in a metric extension preserves equality on the stated intervals but can remove the obstruction. For two letters the rates agree at every budget.')
    e['history_labels']={}
    for item in card['prior_work']:
        u=item['url']
        if u.startswith('https://doi.org/'):
            label='DOI: '+u.removeprefix('https://doi.org/')
        elif u.startswith('https://arxiv.org/abs/'):
            label='arXiv:'+u.removeprefix('https://arxiv.org/abs/')
        elif u.startswith('https://opencombgeo.github.io/preprints/'):
            label='OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry'
        elif u=='https://www.math.uni-bielefeld.de/ahlswede/homepage/public/132.pdf':
            label='Advances in Applied Mathematics 20, 429–449'
        else:raise ValueError(u)
        e['history_labels'][u]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
