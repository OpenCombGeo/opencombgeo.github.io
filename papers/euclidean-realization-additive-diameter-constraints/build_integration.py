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
    e['what_improved']=paragraph(r'A constant added to the off-diagonal entries can make distances Euclidean, but it does not account for coordinates where two words agree. Here each letter becomes a finite set of points, called a fiber. For any symmetric cost table and any bounded interval of inverse temperatures, this construction preserves both exponential optimizations over potentials up to an explicit factor, even in a product with another table. For metrics it transfers diameter and partition rates to nearly equilateral Euclidean alphabets without assuming transitivity.')
    e['method']=paragraph(r'Label the points in each fiber by ternary words and put different fibers in mutually orthogonal directions. Distances within a fiber dominate a scaled Hamming distance. A three-letter inequality then allows one to average exponentials over each fiber without losing the constraints on pairs of potentials. To transfer the rates, group words by the frequencies of their projected letters and control the attainable entropy uniformly as the permitted block length grows.')
    e['scope']=paragraph(r'For each cutoff $\delta_0>0$ one lift works at every budget $\delta\ge\delta_0$ per coordinate, shifted to $L+\delta$ on the sphere. Relative sizes use the full alphabet as denominator; for two sets the size is their geometric mean. The ordinary and partition results cover disjoint blocks, weighted overlapping blocks and unrestricted sets. The cross result covers disjoint blocks and unrestricted pairs. Partition entropy rates agree for every Rényi order from zero to infinity for independent letters with any common law lifted uniformly on each fiber. Product distances are sums of Euclidean distances. The rate transfer fails at zero budget for nonsingleton metrics. The dimension bounds match up to a logarithmic factor for a family of two-distance metrics under the prescribed fiber constraints, not for arbitrary representations.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['DOI','Author manuscript','DOI','DOI','arXiv','arXiv','OpenCombGeo (v2)','OpenCombGeo (v4)','OpenCombGeo (v3)'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
