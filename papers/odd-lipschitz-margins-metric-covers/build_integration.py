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
    e['what_improved']=paragraph(r'Let an isometric involution move every point by at least $2T$. If no odd $1$-Lipschitz map into $\ell_\infty^p$ meets the prescribed positive margins $b_v$ in norm, then $\sum_v b_v^p\ge T^p/p!$. One sample orbit works for every $0<r\le T$: count each cost $b_v^p$ in full up to distance $r$, then reduce it linearly to zero at distance $r+b_v$. The resulting sum is at least $r^p/p!$.')
    e['method']=paragraph(r'Choose one coordinate at a time to minimize the weighted cost of the margins it misses. Keep only the missed constraints and decrease the exponent of the weights by one. A point left at the end fixes the center before the radius is chosen. Truncating each coordinate between two moving distance cones gives a comparison of gains and losses. Convexity compares the average over an interval with the average at its endpoints, linking consecutive exponents.')
    e['scope']=paragraph(r'For a finite simple graph of chromatic number at least $p+2$ with nonnegative vertex weights $h_v$, some simple odd cycle weighs at most $3(p!)^{1/p}\|h\|_p$, with smaller factors for $p=1,2$. On a compact space where every continuous odd map to $\mathbb R^p$ has a zero, the local estimate applies to each finite ball cover of the quotient. One point of the quotient also satisfies $\mu(B(y,r))\ge r^p/p!$ for all $0<r\le T$, where $\mu$ is Hausdorff measure computed using half the diameters. This last assertion concerns fine covers, not unrestricted content. The exponent is sharp, but the optimal constants remain open in general.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['Author PDF']+['arXiv']*6+['OpenCombGeo'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
