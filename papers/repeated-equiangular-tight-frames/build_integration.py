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
    e['what_improved']=paragraph(r'Assume an equiangular tight frame of $L$ lines exists, and write $n=qL+r$ with $q\ge1$ and $0\le r<L$. For each pair of lines, measure the absolute deviation of the squared cosine from the frame value and raise it to the power $p$. For $0<p\le q/(q+1)$, the sum over pairs is minimized exactly by taking $q$ copies of each line of such a frame and one more copy of each of $r$ distinct lines. This answers Conjecture 5.2(ii) of Glazyrin and Park without assuming a maximal frame. For real simplex lines with $q=2$, the same characterization holds up to $2/3+\varepsilon$ for some absolute $\varepsilon>0$.')
    e['method']=paragraph(r'Replace each line by its rank-one projector, subtract the mean matrix $I/d$, normalize and add a common component. The desired angle becomes orthogonality. Competitors may span more than $L$ dimensions after this lift. The common component lets Selberg’s inequality control the reciprocal row sums, so Eriksson’s row estimate still applies. For sharpness, a cyclic tournament and weighted Hadamard rows produce clusters of lines whose angles between different blocks are exactly right. For real simplex lines, near equality forces clusters whose three-by-three sign blocks would have incompatible row constraints in the limit.')
    e['scope']=paragraph(r'The largest exponent valid for all parameters is $1/2$ over either field. For fixed quotient $q$, the largest exponent valid uniformly over frame parameters is $q/(q+1)$ over the complex numbers and also over the reals for odd $q$. For even $q$ over the reals it lies between $q/(q+1)$ and $(q+1)/(q+2)$ inclusive. For real simplex lines with $L=d+1$ and $q=2$, the minimum formula has uniform threshold in $(2/3,3/4]$. The proof gives no explicit gain above $2/3$ and does not establish a strict gain for arbitrary real frame sizes. These uniform statements do not determine the transition for each fixed dimension and list size. The ordinary frame energy transition conjecture is separate.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['RIMS PDF','arXiv','AIRR.SCIENCE'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
