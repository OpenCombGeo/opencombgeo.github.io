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
    # The conservative automatic trigger does not detect ordinary plus signs
    # or products. These two explicit side-count expressions are source-bound.
    sys.path.insert(0,str(public))
    from math_markup import wrap
    answer=card['answer'];key=hashlib.sha256(answer.encode()).hexdigest()
    for raw,context in [('2m+2','2m+2 sides'),('2m','2m sides')]:
        assert answer.count(context)==1
        a=answer.index(context);wrap(raw)
        s['reviewed_spans'].setdefault(key,[]).append([a,a+len(raw),raw])
    s['reviewed_spans'][key].sort()
    (root/'reviewed-card-spans.json').write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
    old=sys.argv[:]
    try:
        sys.argv=[str(public/'collect_note_public_excerpts.py'),str(stage)]
        collector=runpy.run_path(str(public/'collect_note_public_excerpts.py'))
    finally:sys.argv=old
    x=json.loads((stage/'tools/note_public_excerpts.json').read_bytes());assert list(x['entries'])==[slug]
    e=x['entries'][slug];assert e['reader_sha256']==hashlib.sha256((root/'index.html').read_bytes()).hexdigest()
    doc=html.fromstring((root/'index.html').read_bytes());ids=set(doc.xpath('//@id'));visible=collector['visible'];safe=collector['safe_html']
    for key,prefix in [('what_improved','The improvement is an exact area-error comparison'),('method','The proof is based on the determinant representation'),('scope','The scope of Corollary')]:
        matches=[p for p in doc.xpath('//p') if visible(p).startswith(prefix)]
        assert len(matches)==1,(key,len(matches))
        selected=safe(matches[0],slug,ids);assert selected and len(visible(matches[0]))<=850,key;e[key]=selected
    for item in card['prior_work']:
        u=item['url']
        if u.startswith('https://doi.org/'):
            label='DOI: '+u.removeprefix('https://doi.org/')
        elif u.startswith('https://arxiv.org/abs/'):
            label='arXiv:'+u.removeprefix('https://arxiv.org/abs/')
        elif u.startswith('https://hexagonmath.org/'):
            label='Hexagon '+u.removeprefix('https://hexagonmath.org/')
        elif u.startswith('https://github.com/openai/math/'):
            label='OpenAI preprint'
        elif u.startswith('https://link.springer.com/chapter/'):
            label='Book chapter'
        elif u=='https://carmamaths.org/resources/mahler/docs/098.pdf':
            label='Full text'
        else:
            raise ValueError(u)
        e['history_labels'][u]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
