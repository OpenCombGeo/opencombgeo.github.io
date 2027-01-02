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
    e['what_improved']=paragraph(r'Let $D$ count sides shared by two triangular faces. A crossing of multiplicity $m$ costs $m(m-2)$ bounded edges. Join crossings of multiplicity at least three whenever they lie on a common pseudoline, and let $c$ count the components. Then $\sum_{v:\,m_v\ge3}m_v(m_v-2)-D\ge c$. For double and triple crossings this strengthens the non-strict inequality proved by Howe, Huffman, Kohlmeyer and Kruer and explains the strictness observed by Parpalak and Utkin.')
    e['method']=paragraph(r'Count the shared sides at multiple crossings, then correct for sides with one simple endpoint. Local incidence restrictions let us cover these corrections using branches without shared sides and the extra loss at crossings of multiplicity at least four. In an affine ordering, the first multiple crossing of each component forces a surplus.')
    e['scope']=paragraph(r'The proof applies to $n\ge4$ affine pseudolines with each pair crossing exactly once. For even $n\ge6$, let $T$ count triangular faces, $U$ unused bounded edges and $b_1$ one-sided ports as in Definition 3. Then $n\le5(n(n-2)-3T)-3U+b_1$. This estimate retains the one-sided correction. The estimate does not determine the maximum number of triangular faces in the Kobon problem.')
    e['history_labels']={}
    for item,label in zip(card['prior_work'],['PDF','GitHub','arXiv','Hexagon'],strict=True):
        e['history_labels'][item['url']]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
