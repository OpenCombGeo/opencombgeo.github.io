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
    e['what_improved']=paragraph(r'The estimates for set size and partition number extend from products of tree metrics to products of finite subsets of planar length spaces, including weighted planar graphs with cycles. If only distances between two sets are bounded, the geometric mean of their sizes exceeds the maximum for a single set by at most a polynomial factor. Two six-point subsets of Euclidean three-space show that both implications, from the swapping condition to exponential equality and from exponential equality to universal ordinary factorization, are strict. Six letters and dimension three are minimal for each separation.')
    e['method']=paragraph(r'Assign a radius to each point and join two points when their distance exceeds the sum of their radii. Two disjoint odd cycles with no edge between them would force a drawing on the sphere in which certain paths never cross. A parity count rules this out. This permits a common shift and row exchanges that turn a pair of cross potentials into two ordinary potentials. Where swaps fail, a probability distribution over ordinary potentials can still certify equality. An example with endpoint offsets reduces ordinary factorization to the earlier theorem for two-distance costs, even though its ordinary and cross exponential bounds differ. A separate minimax argument expresses the worst factorization ratio using Lipschitz functions on a compact space determined by the original metric.')
    e['scope']=paragraph(r'The factors inherit their distances from length spaces admitting a continuous injection into the two-sphere. For $n$ finite factors of size at most $Q$, the logarithmic error is $O(\log(2nQ))$. The compact case gives a variational partition rate at fixed positive normalized diameter, with logarithmic error if the compact factor has finite upper box dimension. For a finite metric with fixed nonnegative masses of positive total mass and positive inverse temperature, the supremum of the ordinary factorization ratio over all finite symmetric remainder costs is unchanged if one uses counting measures on nearly equilateral metrics. The test is variational, not a geometric classification. The Euclidean examples establish strictness of both implications, but the variational test does not decide when failure of universal factorization entails failure in powers of the original metric alone.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['DOI','Author manuscript','arXiv','arXiv','DOI','Author manuscript','arXiv','arXiv','OpenCombGeo (v2)','OpenCombGeo (v4)','OpenCombGeo (v2)'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
