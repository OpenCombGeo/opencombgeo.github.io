"""Propose presentation sidecars; these require actual review."""
from pathlib import Path
import hashlib,json,runpy,shutil,subprocess,sys,tempfile
from lxml import html
root=Path(__file__).resolve().parent;public=Path(sys.argv[1]).resolve();assert public!=root
card=json.loads((root/'card.json').read_bytes());slug=card['slug']
with tempfile.TemporaryDirectory(prefix='integration-one-',dir=root) as d:
    stage=Path(d);(stage/'papers'/slug).mkdir(parents=True);(stage/'reading'/card['citation_id']).mkdir(parents=True);(stage/'tools').mkdir()
    shutil.copyfile(root/'card.json',stage/'papers'/slug/'card.json');shutil.copyfile(root/'index.html',stage/'reading'/card['citation_id']/'index.html')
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

    outline=[]
    for q in doc.xpath('//h2'):
        if not collector['substantive_head'](q):continue
        title=visible(q)
        rich=safe(q,card['citation_id'],ids,inner=True)
        if title and rich:outline.append({'id':q.get('id'),'text':title,'html':rich})

    e['proof_outline']=outline
    # Collector proposes passages; author and independent reviewer MUST inspect.
    # Preserve the actual reviewed edition and its reader anchors.
    payload=json.dumps(x,ensure_ascii=False,indent=2).replace('../../reading/'+slug+'/#','../../reading/'+card['citation_id']+'/#')
    (root/'reviewed-note-excerpts.json').write_text(payload+'\n')
