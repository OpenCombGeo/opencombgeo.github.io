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
    e['what_improved']=paragraph(r'Sharir, Smorodinsky, Valculescu and de Zeeuw explicitly proved the exponent $4/3$. Applying the proximity method of Solymosi and Zahl to their reduction for many collinear points gives $3/2$ in that case, hence $7/5$ overall. We raise the general exponent to $10/7$. We do not know whether it is optimal.')
    e['method']=paragraph('Fix a center and a prescribed height. The opposite lines are tangent to a circle. For three tangents on the same branch, the three pairwise signed bisectors determine all three tangent directions. This lets us use the bound on the number of parallel lines when counting repeated heights.')
    e['scope']=paragraph(r'If the retained fraction is $0<\rho\le 1$, the lower bound is $\Omega(\max\{\rho^{47/28}n^{10/7},\rho^{8/5}n^{7/5}\})$. The denominator of the fraction counts only nondegenerate triangles. One chosen height per triangle would not suffice: with $n-1$ points on a line, always choosing the remaining vertex gives just one value.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['DOI','DOI'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
