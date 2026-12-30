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
    for key,prefix in [('method','Each virtual box has grid side lengths'),('scope','These are quantitative guarantees on approximation')]:
        matches=[p for p in doc.xpath('//p') if visible(p).startswith(prefix)];assert len(matches)==1,(key,len(matches))
        selected=safe(matches[0],slug,ids);assert selected,key;e[key]=selected
    theorem_nodes=[doc.xpath('//*[@id=$id]',id=k) for k in ('thm:main','cor:lassak')]
    assert all(len(nodes)==1 for nodes in theorem_nodes)
    result_fragments=[safe(nodes[0],slug,ids) for nodes in theorem_nodes]
    assert all(result_fragments)
    e['what_improved']=''.join(result_fragments)
    for item in card['prior_work']:
        u=item['url']
        if u.startswith('https://doi.org/'):
            label='DOI: '+u.removeprefix('https://doi.org/')
        elif u.startswith('https://arxiv.org/abs/'):
            label='arXiv:'+u.removeprefix('https://arxiv.org/abs/')
        elif u=='https://www.researchgate.net/publication/2301293_On-line_Packing_Sequences_of_Segments_Cubes_and_Boxes':
            label="Author's full text"
        else:
            raise ValueError(u)
        e['history_labels'][u]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
