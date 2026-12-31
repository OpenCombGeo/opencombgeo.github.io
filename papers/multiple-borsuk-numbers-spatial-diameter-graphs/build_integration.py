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
    e['what_improved']=paragraph('For finite sets of positive diameter in three-space without a regular tetrahedron of full diameter, the sharp upper bound on the $k$-fold Borsuk number is $\\lceil 7k/2\\rceil$. For every odd $q\\ge5$, counterexamples with dihedral symmetry answer the third question of Hujter and Lángi negatively, including its critical variant.')
    e['method']=paragraph('A reduction along four-cycles in a projective-plane embedding permits a two-fold coloring with seven colors. For the symmetry result, square grids subdivide the quadrangular faces of a wheel on the projective plane. An equivariant realization theorem then gives a three-dimensional point set.')
    e['scope']=paragraph('Extremality of subsets is tested at the original diameter. The tetrahedral symmetry question was already answered by Pullagurla, whose grid and height argument are credited. No assertion is made for infinite sets.')
    e.setdefault('history_labels', {})
    for item in card['prior_work']:
        u=item['url']
        if u.startswith('https://acta.bibl.u-szeged.hu/'):
            label='Original article'
        elif u.startswith('https://laxarchive.org/'):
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
            if u.startswith('https://people.inf.ethz.ch/hoffmann/'):label='Author preprint'
            elif u.startswith('https://opencombgeo.github.io/'):label='Collection article'
            elif u.startswith('https://decomposition.ai/'):label='Original paper'
            else:raise ValueError(u)
        e['history_labels'][u]={'text':label,'html':label}
    (root/'reviewed-note-excerpts.json').write_text(json.dumps(x,ensure_ascii=False,indent=2)+'\n')
