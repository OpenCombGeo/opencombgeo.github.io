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
    e['what_improved']=paragraph(r'For $k$ families of words of length $n$ over $q$ letters, keep $\ell$ letters per position, chosen anew for each tuple. If every tuple drawn one word per family must admit at most $nD$ misses in total, the largest geometric mean of the family sizes is determined up to a polynomial factor in $n$. For $k>\ell$ the rate is an infimum in one variable with $O((k+1)^3(q+1)^5)$ branches. For $k=\ell+1$ only columns of distinct letters cost a miss, and three branches suffice.')
    e['method']=paragraph(r'The proof assigns costs to row and letter pairs so that their sum covers the loss in each column. Matching problems at consecutive integer capacities reduce the search to mixtures of two nested binary cuts. A fiber argument bounds the family sizes from above. For the reverse bound, divide the positions into at most three blocks, prescribe letter counts in each row of each block, and fill any leftover positions with a common letter.')
    e['scope']=paragraph(r'For three families over ten letters and lists of length two, the optimal geometric mean at zero misses is $10^{n/3}$, compared with $2^n$ for identical families. For $1\le\ell<q$, a single list ball gives the correct rate at every radius exactly when $q\mid k$ for average radius, or $k\ge q$ for ordinary radius. The general formula for total misses does not determine the ordinary cross rate or the rate for identical families in all regimes.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['DOI','Author PDF','DOI']+['arXiv']*3+['OpenCombGeo'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
