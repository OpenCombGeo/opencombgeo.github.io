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
    e['what_improved']=paragraph(r'Doležal, Hladký, Kolář, Mitsis, Pelekis and Vlasák asked for a description of the unnormalized vectors in Problem 5.2, even on the line. The paper characterizes both the vectors and their closure in each fixed dimension. It also proves that a connected unit interval graph limit determines the corresponding poset limit up to duality, as conjectured by Janson.')
    e['method']=paragraph(r'The edgeless pair recovers the volume. After normalization, the coordinates give probabilities of finite graphs by inclusion and exclusion. Upper bounds on the mass of small balls control the limiting density. Lower bounds on localized pair counts force that density, in volume units, to take only the values zero and one and prevent loss of mass at infinity.')
    e['scope']=paragraph(r'Only graph edges impose the strict distance condition $|x-y|>2$. Each stage uses finitely many coordinates, but the characterization is not a finite decision algorithm. At fixed positive volume in dimensions $d\ge2$, a dense $G_\delta$ in the closure consists of laws with unique realizations up to rigid motion and null sets.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['arXiv','arXiv'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
