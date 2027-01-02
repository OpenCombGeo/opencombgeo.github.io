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
    e['what_improved']=paragraph(r'Infinilux established a linear bound for alternating partitions. OpenAI Codex and Cinna Davis obtained $6q$ blocks for sequences with at most $q$ sign changes under every affine function, ignoring zeros. Here $3q$ successive blocks suffice: every choice of one point per block has a hull containing the same point. On a convex curve this reduces the sufficient number of marks from $6d+1$ to $3d+1$.')
    e['method']=paragraph(r'If the hulls had no common point, separation would produce affine functions whose sum is zero. Combine them using independent Cauchy coefficients, as in the earlier proofs. Instead of asking whether a block sees both signs, count every change. Merging coordinates on each edge shows that each block contributes more than $1/3$ in expectation, whereas the entire sequence contributes at most $q$.')
    e['scope']=paragraph(r'For an order-type homogeneous sequence colored cyclically with $r$ colors, the color hulls intersect after any $t$ deletions if the original length is at least $rt+3d(r-1)+1$. Earlier bounds can be stronger for small dimensions or few colors. The infimum $1/3$ is sharp for the projection estimate alone. It does not determine the optimal block count or the exact alternating Tverberg number.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['J. ACM PDF','arXiv','arXiv','GitHub','Online proof','GitHub'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
