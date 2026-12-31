"""Generate neutral article-scoped presentation data, no repository writes."""
from pathlib import Path
import hashlib,json,runpy,shutil,subprocess,sys,tempfile
from lxml import html
root=Path(__file__).resolve().parent
public=Path(sys.argv[1]).resolve();assert public!=root
card=json.loads((root/'card.json').read_bytes());slug=card['slug'];edition=card['citation_id']
with tempfile.TemporaryDirectory(prefix='integration-one-',dir=root) as d:
    stage=Path(d);(stage/'papers'/slug).mkdir(parents=True);(stage/'reading'/edition).mkdir(parents=True);(stage/'tools').mkdir()
    shutil.copyfile(root/'card.json',stage/'papers'/slug/'card.json')
    shutil.copyfile(root/'index.html',stage/'reading'/edition/'index.html')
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
    main=doc.xpath('//*[@id="thm:unitthree"]');assert len(main)==1
    e['what_improved']=safe(main[0],slug,ids)
    for key,prefix in [('method','The fixed-radius obstruction in dimension three is resolved'),('scope','The results do not settle the finite translate question')]:
        matches=[p for p in doc.xpath('//p') if visible(p).startswith(prefix)]
        if len(matches)!=1 and key=='method':
            matches=[p for p in doc.xpath('//p') if visible(p).startswith('The fixed-radius obstruction in dimension three is resolved')]
        assert len(matches)==1,(key,len(matches));selected=safe(matches[0],slug,ids);assert selected
        e[key]=selected
    for item in card['prior_work']:
        u=item['url']
        if u.startswith('https://doi.org/'):label='DOI: '+u.removeprefix('https://doi.org/')
        elif u.startswith('https://arxiv.org/abs/'):label='arXiv:'+u.removeprefix('https://arxiv.org/abs/')
        elif u.startswith('https://documents.uow.edu.au/'):label='Original article'
        elif u.startswith('https://hexagonmath.org/'):label='Hexagon '+u.removeprefix('https://hexagonmath.org/')
        elif u.startswith('https://airr.science/'):label='AIRR working paper'
        elif u.startswith('https://research.luminaryoddities.org/'):label='Luminary working paper'
        elif u.startswith('https://opencombgeo.github.io/preprints/'):label='OpenCombGeo: first edition'
        else:raise ValueError(u)
        e['history_labels'][u]={'text':label,'html':label}
    for key in ('what_improved','method','scope'):
        fragment=html.fragment_fromstring(e[key],create_parent='div')
        for a in fragment.xpath('.//a[@href]'):
            href=a.get('href');prefix='../../reading/'+slug+'/#'
            if href.startswith(prefix):
                anchor=href[len(prefix):];assert anchor in ids
                a.set('href','../../reading/'+edition+'/#'+anchor)
        e[key]=''.join(html.tostring(child,encoding='unicode',method='html') for child in fragment)
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
