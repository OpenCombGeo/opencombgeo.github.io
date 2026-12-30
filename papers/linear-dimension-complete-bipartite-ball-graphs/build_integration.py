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
    # The conservative automatic trigger omits a plain plus-expression.
    # This manually reviewed literal is part of the mathematical answer.
    answer=card['answer']; key=hashlib.sha256(answer.encode()).hexdigest()
    a=answer.index('n+1'); raw=answer[a:a+3]; assert raw=='n+1'
    sys.path.insert(0,str(public))
    from math_markup import wrap
    wrap(raw)
    vals=s['reviewed_spans'][key]; assert all(not(x[0]<a+3 and a<x[1]) for x in vals)
    vals.append([a,a+3,raw]); vals.sort()
    (root/'reviewed-card-spans.json').write_text(json.dumps(s,ensure_ascii=False,indent=2)+'\n')
    old=sys.argv[:]
    try:
        sys.argv=[str(public/'collect_note_public_excerpts.py'),str(stage)]
        collector=runpy.run_path(str(public/'collect_note_public_excerpts.py'))
    finally:sys.argv=old
    x=json.loads((stage/'tools/note_public_excerpts.json').read_bytes());assert list(x['entries'])==[slug]
    e=x['entries'][slug];assert e['reader_sha256']==hashlib.sha256((root/'index.html').read_bytes()).hexdigest()
    doc=html.fromstring((root/'index.html').read_bytes());ids=set(doc.xpath('//@id'));visible=collector['visible'];safe=collector['safe_html']
    for key,prefix in [('what_improved','The contribution is the dimension obstruction'),('method','Our method uses one bilinear separation lemma'),('scope','The theorem is specific to intersection graphs of filled balls')]:
        matches=[p for p in doc.xpath('//p') if visible(p).startswith(prefix)]
        assert len(matches)==1,(key,len(matches))
        selected=safe(matches[0],slug,ids);assert selected and len(visible(matches[0]))<=850,key;e[key]=selected
    for item in card['prior_work']:
        u=item['url']
        if u.startswith('https://doi.org/'):
            label='DOI: '+u.removeprefix('https://doi.org/')
        elif u.startswith('https://arxiv.org/abs/'):
            label='arXiv:'+u.removeprefix('https://arxiv.org/abs/')
        elif u=='https://old.renyi.hu/~p_erdos/1988-13.pdf':
            label='PDF'
        elif u=='https://opencombgeo.github.io/preprints/critical-windows-random-convex-coverings.pdf':
            label='OpenCombGeo preprint'
        else:
            raise ValueError(u)
        e['history_labels'][u]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
