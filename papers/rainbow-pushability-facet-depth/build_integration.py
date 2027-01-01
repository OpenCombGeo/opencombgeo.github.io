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
    e['what_improved']=paragraph(r'Let $P$ contain $0$ in its interior, $a_F=-\min_P h_F$ for a normalized facet functional, $\theta_F=a_F/(1+a_F)$, and $B_r=\sum_F\theta_F^r$. In dimension at least two, $\pi_r(P)=B_r$ exactly when $P=-P$ and there are $r$ vertices simultaneously saturated for every facet whose words $(h_F(v_1),\ldots,h_F(v_r))$ are distinct. With $\theta=\max_F\theta_F$ and $\mathcal D$ the deepest facets, $\pi_r(P)/B_r$ tends to one precisely when a centered law on vertices saturated for all deepest facets separates them; in this case convergence is exponential. More generally $\pi_r(P)/\theta^r$ has a limit equal to the maximum over compatible subfamilies $J$ of deepest facets of $\sup_s\pi_s(J)/\theta^s$. For $P=\prod_j B_1^{d_j}$ the exact value is $\min(1,2^{-r}\sum_j2^{d_j})$. For a simplex on $n$ vertices centered at their barycenter, the minimum chance of having at least $t$ samples outside every facet is $n^{-r}\sum_{|\alpha|=r,\alpha_j\ge t}r!/\alpha!$, attained uniquely by uniform vertex laws if $r\ge nt$. In particular $\pi_r=1-n!S(r,n)/n^r$.')
    e['method']=paragraph('Equality and asymptotic estimates follow from the support inequality, independence, pairwise overlap bounds and compactness of the centered-law polytope. The product construction packs complementary sign words into dyadic prefix cylinders. The simplex calculation applies the Gurvits--Leake coefficient inequality to a Lorentzian generating polynomial, then uses a Hessian comparison to establish uniqueness of the row distributions.')
    e['scope']=paragraph(r'The equality criterion is for the untruncated sum $B_r$, including the transition $B_r=1$, not all cases where $\pi_r=1$ above it. The general asymptotic limit need not have an effective convergence rate from this argument. The simplex formula assumes the barycentric center and does not assert uniform-law uniqueness for arbitrary point distributions. The paper addresses the second open direction in Mart\'inez-Sandoval and Olvera-Sampieri, Section 7, not the three-color orthogonal-star transversal question. The simplex result is an application of an existing coefficient theorem.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['arXiv:1902.03719','arXiv:2609.21083','arXiv:2610.17157'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
