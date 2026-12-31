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
    e['what_improved']=paragraph(r'At most $d+1$ tiles may meet any ball in the maximum norm. Vander Woude proved the optimal radius $1/(2d)$ for aligned unit cubes. The same bound holds when side lengths may vary up to one. By contrast, connected staircases of diameter one attain $1/(2\lceil(d+1)/2\rceil)$. For translates of a single aligned box of volume at most one, the best radius over shapes is $1/(2(d!)^{1/d})$. In dimensions two through four even varying the box shapes cannot improve it. In every dimension the same optimum holds for boxes obtained by recursive interval cuts in a common coordinate order.')
    e['method']=paragraph(r'For a fixed box, sort the ratios of side lengths to test widths. The $j$th ratio must be at least $j$, and these inequalities suffice. For recursive stacks an entropy estimate on the sequence of cuts gives a weighted bound for several layers. The fixed-box proof uses the corner tournament of Cardinal, Felsner and Fusy and measures the spacing between changes of neighbors along an edge. For varying boxes in dimension four, normalize the test width to one. If every volume were below $24$, a cluster of boxes would each host eight vertices on their facets. One possible shape type would require $56$ neighbor changes on just $32$ edges, each allowing at most one. For the other two types, the middle neighbor cannot change without exceeding a facet capacity. Following that neighbor along two edges rules out both types, giving the sharp radius $1/(2\sqrt[4]{24})$ under the unit volume cap. A balanced tournament instead gives the staircases: superstable configurations from chip-firing describe the tile, and a coloring controls each list. In dimension three the tile is the notched cube of Stein.')
    e['scope']=paragraph(r'The optimal radius for arbitrary shapes of diameter at most one remains open, as does the varying-box volume problem for $d\ge5$. For larger lists, one sequence of periodic unit-cube tilings works simultaneously for every radius $p/2$, $0<p\le1$. With $h=\min\{d,\lfloor1/p\rfloor\}$, the list size is at most $C h\log(2h)(1+p)^d$. For fixed $p$ the factor over the volume lower bound is independent of dimension. The exponential rate alone was already available for unrestricted shapes by adapting the argument of Ghentiyala and coauthors.')
    e['history_labels']={}
    for item in card['prior_work']:
        u=item['url']
        if u.startswith('https://digitalcommons.unl.edu/'): label='Ph.D. dissertation'
        elif u.startswith('https://doi.org/'): label='DOI: '+u.removeprefix('https://doi.org/')
        elif u.startswith('https://arxiv.org/abs/'): label='arXiv:'+u.removeprefix('https://arxiv.org/abs/')
        else: raise ValueError(u)
        e['history_labels'][u]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
