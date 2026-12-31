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
    # These two concise editorial excerpts restate the proved results and
    # their method, without depending on the manuscript's local notation.
    e['what_improved']='<p>Oren, Pak and Pinchasi found a pair of unit squares with zero odd area using one exceptionally well approximable irrational displacement. In fact every irrational horizontal displacement greater than one works. The minimum over an odd number of copies decays at least as fast as a negative power of that number exactly for non-Liouville irrationals. For rational displacements the note determines how many copies first attain the known minimum.</p>'
    e['method']='<p>Slice the squares into pairs of intervals. Two rectangular arrays of shifts built from consecutive continued fraction convergents leave just three pairs of endpoints after cancellation. Cycles in an endpoint matching eliminate the shifts and give a lower bound equal to the reciprocal of the number of copies. Comparing nearby displacements rules out polynomial decay for Liouville numbers. At rational displacements, slicing into residue classes turns the least copy count into a polynomial coefficient count.</p>'
    e['scope']='<p>The classification concerns two unit squares related by a horizontal translation longer than one. It does not settle the sharp decay exponent for typical displacements or the odd area of a disk.</p>'
    e.setdefault('history_labels', {})
    for item in card['prior_work']:
        u=item['url']
        if u.startswith('https://laxarchive.org/'):
            label='Lax registry entry'
        elif u.startswith('https://doi.org/'):
            label='DOI: '+u.removeprefix('https://doi.org/')
        elif u.startswith('https://arxiv.org/abs/'):
            label='arXiv:'+u.removeprefix('https://arxiv.org/abs/')
        elif u.startswith('https://hexagonmath.org/'):
            label='Hexagon '+u.removeprefix('https://hexagonmath.org/')
        elif u.startswith('https://github.com/openai/math/'):
            label='OpenAI preprint'
        elif u.startswith('https://airr.science/papers/'):
            label='AIRR working paper v1'
        elif u.startswith('https://www.math.colostate.edu/'):
            label='English translation'
        elif u.startswith('https://www.cs.cmu.edu/'):
            label='Original article'
        elif u.startswith('https://www.math.ucla.edu/'):
            label='Author manuscript'
        elif u.startswith('https://opencombgeo.github.io/preprints/'):
            label='OpenCombGeo preprint'
        elif u.startswith('https://topologybyexample.com/'):
            label='Topology by Example'
        elif u.startswith('https://nistdigitalarchives.contentdm.oclc.org/'):
            label='Original scan'
        elif u.startswith('https://maciejnowicki-hyperintelligence-eve.com/'):
            label='Online compilation'
        elif u.startswith('https://www.pme-math.org/journal/issues/'):
            label='Journal issue (pp. 772–778)'
        elif u.startswith('https://www.cs.umd.edu/'):
            label='Original article'
        elif u.startswith('https://www.numdam.org/'):
            label='Original article'
        elif u.startswith('https://www.renyi.hu/'):
            label='Original scan'
        elif u=='https://mathoverflow.net/questions/8534/diameter-of-universal-cover':
            label='Original problem and discussion'
        elif u.startswith('https://github.com/'):
            label='Research repository'
        elif u.startswith('https://lefttosolve.com/'):
            label='Formal solution record'
        elif u.startswith('https://annals.math.princeton.edu/'):
            label='Journal article'
        elif u.startswith('https://link.springer.com/chapter/'):
            label='Book chapter'
        elif u=='https://patmorin.github.io/solved/k-holes.html':
            label='Workshop notes'
        elif u=='https://github.com/1Tamez1/mathematical-results':
            label='Author repository'
        else:
            raise ValueError(u)
        e['history_labels'][u]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
