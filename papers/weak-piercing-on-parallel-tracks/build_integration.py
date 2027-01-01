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
    e['what_improved']=paragraph(r"Theorem 2 guarantees $\lceil(n+1)/2\rceil$ hits and shows that no fraction above $1/2$ works uniformly. For $k$-wise intersection at most $\lfloor(n-k+1)/k\rfloor$ members need be missed. On three tracks the minimum maximum depth is either $\lceil n/4\rceil$ or one more.")
    e['method']=paragraph(r"Choose the least right endpoint on each track among the same $k-1$ members. For any intersecting $k$ members, at most one deletion can lose the endpoint witnessing their intersection. For the upper examples, paired stars place disjoint short intervals inside coincident long ones.")
    e['scope']=paragraph(r"The half is uniform, not a sharp formula for each fixed number of tracks. Sharpness for $k\ge3$ is not asserted. In a separate half-open construction, balanced families of equal total lengths have maximum matching length approaching $1/2$. A modification of Figure 3 of Barát, Gyárfás and Sárközy already gives a balanced example with matching length $9/10$.")
    e.setdefault('history_labels', {})
    for item in card['prior_work']:
        u=item['url']
        if u.startswith('https://doi.org/'):
            label='DOI: '+u.removeprefix('https://doi.org/')
        elif u.startswith('https://arxiv.org/abs/'):
            label='arXiv:'+u.removeprefix('https://arxiv.org/abs/')
        elif u=='https://users.renyi.hu/~gyarfas/Cikkek/02_GyarfasLehel_AHellyTypeProblemInTrees.pdf':
            label='Gyárfás and Lehel, Theorem 4'
        elif u=='https://real.mtak.hu/232154/1/13267-PDFfile-56565-2-10-20250910.pdf':
            label='Barát, Gyárfás and Sárközy, Section 3'
        else: raise ValueError(u)
        e['history_labels'][u]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
