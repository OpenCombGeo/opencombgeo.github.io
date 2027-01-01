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
    e['what_improved']=paragraph(r'A nondegenerate simplex in any dimension is diameter-Ramsey if and only if $R\le D/\sqrt2$, where $D$ is its diameter and $R$ its circumradius. This includes triangles with largest angle $135^\circ$. The optimal uniform witness diameter is $\max\{D,\sqrt2 R\}$, attained for all numbers of colors $r$. If $D<\sqrt2 R$, then $R^2-d_S(r)^2/2=\Theta_S((N/P)^r)$, where $N$ and $P$ are the negative absolute mass and positive mass of the affine coordinates of the circumcenter. For $n\ge3$ vertices, the sharp inclusive bound on the maximum normalized squared-distance deficit is $1/\sqrt{\lfloor n^2/4\rfloor}$.')
    e['method']=paragraph('Ordered combinatorial lines and tensor products realize positive definite correlation matrices by placements of one common vector profile. At the singular boundary, several layers of different norms with a signed perturbation preserve all diametral distances while giving a positive definite remaining matrix. Only ordinary finite subset Ramsey theory is needed. Geometric shell colorings and the two-radius construction give matching exponential bounds.')
    e['scope']=paragraph('The classification covers every affinely independent finite simplex, but not arbitrary affinely dependent configurations. The sharp tolerance concerns the maximum, not the previously studied average, normalized squared-distance deficit. Witness diameters are infimal at a fixed number of colors; the optimal uniform bound over all numbers of colors is attained.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['JCTA','arXiv:1702.03707','arXiv:1708.07373v2','arXiv:2604.19126','arXiv:2604.22090v1','Hexagon:2611.00890v1','OpenCombGeo'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
