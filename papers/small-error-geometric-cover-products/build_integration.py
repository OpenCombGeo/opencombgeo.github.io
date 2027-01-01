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
    e['what_improved']=paragraph(r'On a regular pentagon inscribed in the unit circle, take disks of radius between $\cos(\pi/10)$ (included) and $1$ (excluded). Every pair fits, but some triples do not. If each triple of words fails to fit in at most $3nD$ coordinates, the maximum family size for fixed sufficiently small $D>0$ is within a constant factor of $\sum_{j=0}^{\lfloor nD\rfloor}\binom nj 3^{n-j}2^j$. This counts words straying from one prescribed sequence of three-vertex blocks at most $nD$ times. Helly’s theorem makes the triple test applicable to any finite planar point set covered by translates of a compact convex set.')
    e['method']=paragraph(r'Fix the windows before sampling. Couple the words one coordinate at a time, adapting to the prefixes already drawn. On unmarked steps a single miss forces a violation. A hypercontractive inequality for pairs of prefixes controls simultaneous exceptions. Changing the conditional law of just one randomly selected word on unmarked steps compares its miss count with a binomial variable. The largest atom of that variable supplies the factor $(1+nD)^{-1/2}$ missing from an exponential estimate alone.')
    e['scope']=paragraph(r'For a finite cover with minimal obstructions of size at most $k$, let $a<1$ be the greatest mass of a window under a probability on the alphabet. At fixed sufficiently small $D>0$, the largest product mass under the violation, average-radius or ordinary-radius test on $k$ words is comparable to $\Pr\{\operatorname{Bin}(n,1-a)\le\lfloor nD\rfloor\}$. This holds uniformly at integral $nD$, and for ordinary radius throughout the small-error interval. Families of comparable mass concentrate in bounded mean deviation about one shell, not necessarily inside a ball. For fixed-window balls the fractional covering number is exactly the reciprocal tail at every budget, replacing $a$ by the reciprocal one-coordinate fractional covering number. Exact extremal sizes for general windows remain open.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['Digitized volume','DOI','Author PDF','Author PDF','DOI','arXiv']+['OpenCombGeo']*3,strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
