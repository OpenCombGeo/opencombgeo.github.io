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
    e['what_improved']=paragraph(r'For $n\ge160$ the maximum illumination number of real $1$-symmetric noncubical convex bodies equals $2^{n-1}$. The maximum X-ray number is $2^{n-2}$ for even $n$ and $2^{n-2}+\frac12\binom{n-1}{(n-1)/2}$ for odd $n$. Both are attained by the truncated cube. In fact every vertex cover of the sign cube can serve as the sign set of an illuminating family for every such body, with antipodally invariant covers giving paired directions.')
    e['method']=paragraph('Mark a sparse subset of the sign rows using independent selections of prefix blocks. Each block fixes one coordinate of smallest direction magnitude. Supporting-normal comparisons show that all boundary points are illuminated, including a replacement step for an adverse large coordinate. The odd-dimensional X-ray optimum then follows from the folded-cube independence formula via Kleitman’s diametric theorem.')
    e['scope']=paragraph(r'The results concern real $1$-symmetric noncubical convex bodies in dimensions $n\ge160$, not arbitrary centrally symmetric bodies or smaller dimensions. The folded-cube independence formula and the ordinary truncated-cube value are known; the new ingredient is the general sign-cover realization theorem.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['DOI','DOI','MathWorld','arXiv:1606.08976','arXiv:2407.10314','arXiv:2612.09059','Hexagon 2611.00011v1','AIRR.SCIENCE','DOI'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
