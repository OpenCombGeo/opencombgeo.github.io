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
    for token in ('n','k','2r+1'):
        a=answer.index(' '+token+' ' if token=='k' else ' '+token+(',' if token=='n' else '.'))+1
        if not any(start==a for start,_,_ in spans):spans.append([a,a+len(token),token])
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
    def paragraph(tex):
        result=subprocess.check_output(['pandoc','-f','latex','-t','html5','--mathml','--wrap=none'],input=tex,text=True)
        return safe(html.fragment_fromstring(result),slug,ids)
    e['what_improved']=paragraph(r'Every maximizer for sufficiently large $n$ lies on a strong Lenz system. In dimension seven the triangle maximum is $n^3/27+(2n/3)E(\lfloor n/3\rfloor)+O(n^2)$, where $E(m)$ counts as many orthogonal pairs as possible among $m$ unit vectors in three dimensions.')
    e['method']=paragraph('If no single replacement yields a substantial gain, an exceptional point would force almost all the spherical points onto a great circle. This would leave too few simplices to account for the excess over the balanced transversal count.')
    e['scope']=paragraph(r'The results concern arbitrary side lengths and fixed $r\ge k\ge3$ in dimension $2r+1$. The exact reduction still requires a weighted optimization on the two-sphere. The existence of a leading constant for the excess remains open.')
    e['history_labels']={}
    for item in card['prior_work']:
        u=item['url']
        if u.startswith('https://doi.org/'):
            label='DOI: '+u.removeprefix('https://doi.org/')
        elif u.startswith('https://arxiv.org/abs/'):
            label='arXiv:'+u.removeprefix('https://arxiv.org/abs/')
        elif u.startswith('https://opencombgeo.github.io/preprints/'):
            label='OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry'
        else:raise ValueError(u)
        e['history_labels'][u]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
