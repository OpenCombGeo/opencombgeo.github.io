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
    for field,items in {'title':[('k-spanning','k')], 'question':[('k-unneighborly','k')], 'answer':[('rank r','r')]}.items():
        value=card[field]
        spans=s['reviewed_spans'].setdefault(hashlib.sha256(value.encode()).hexdigest(),[])
        for phrase,term in items:
            start=value.index(phrase)+phrase.rindex(term)
            if not any(i<=start<j for i,j,_ in spans): spans.append([start,start+len(term),term])
        spans.sort()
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
    e['what_improved']=paragraph(r'For $k=2$, the maximum in every rank is $\max\{4r,\lfloor(r+2)^2/4\rfloor\}$. The unrestricted minimum vertex count for $d\ge2$ is $\min\{\lceil4(d+1)/3\rceil,d+1+\lceil2\sqrt d\rceil\}$. These settle the two-fold questions of Marcus discussed by Wotzlaw and Ziegler. Mani’s result already gives the simplicial minimum in this case. For $k=3$ the maximum is also exact in every rank: $\max\{6r,m+(r+2-m)\binom{m}{2}\}$ with $m=\lceil2(r+2)/3\rceil$. For $k=3$ both vertex minima are exact for $d\ge4$ and coincide for $d\ge25$. For each fixed $k\ge4$ the paper gives exact maxima in sufficiently large ranks and exact minima in sufficiently large dimensions.')
    e['method']=paragraph(r'For $k=2$ the proof bounds the ranks of matrices recording which pairs of vectors have positive evaluations. For $k\ge3$, a geometric construction realizes Tuza’s blocks. Using Bai’s external extremal and weighted set-pair estimates, the maximum for $r\ge10^6 k^2 k!\,k^k$ is $m+\binom{m}{k-1}(r+k-1-m)$, where $m=\lceil(k-1)(r+k-1)/k\rceil$. For $k=3$, an additional rank argument and exact finite checks close the remaining cases. Gale duality turns the rank bounds into vertex bounds.')
    e['scope']=paragraph(r'For $r\ge4$ and $k\ge2$, the configuration maximum and the Helly numbers with tolerance $k-1$ for halfspaces and convex sets in dimension $r-1$ are all within absolute constant factors of $\binom{r+k-2}{k}$, independently of Bai’s results. For tolerance two the Helly numbers are exact in every positive dimension. Jobson, Kézdy and Lehel already obtained the planar value ten for convex sets.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['DOI','Thesis','arXiv','DOI','DOI','arXiv','Lean repository','OpenCombGeo'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
