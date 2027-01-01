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
    e['what_improved']=paragraph(r'For a typical norm on $\mathbb R^d$, for every $d\ge2$ the ordinary and fractional chromatic numbers of the positive odd-distance graph both equal $2^d$. This attains the Alon--Buci\'c--Sauermann upper bound. The typical unit-distance upper bound is only $2d$; thus for $d\ge3$ the odd-distance chromatic number is strictly larger. The clique number equals $2d$, and an explicit graph on 56 vertices has fractional chromatic number $19/3$. The finite induced subgraphs are characterized by a lattice rank criterion.')
    e['method']=paragraph('The proof realizes prescribed systems of sparse lattice directions by small changes to a norm ball. A congruence for overlapping cliques gives a finite obstruction. A countable graph supplies translation-invariant occupation laws; sampling arithmetic slopes together and separating finitely many vertical Fourier modes permits a descent through the Host--Kra factors, ultimately giving the exact occupation bound.')
    e['scope']=paragraph(r'The results concern typical norms in the sense of Baire category, not all norms. A finite graph requires $2^d$ ordinary colors in every dimension, but the occupation argument does not give a finite graph attaining fractional equality. The paper does not settle the Euclidean unit-distance problem.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['Author PDF','DOI','arXiv:1203.3778','arXiv:2101.02811','arXiv:2112.02056v2','DOI','arXiv:2302.09058','arXiv:2609.36220','OpenCombGeo'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
