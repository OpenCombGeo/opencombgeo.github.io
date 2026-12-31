#!/usr/bin/env python3
"""Build static collection pages from explicitly selected, staged article cards.
Usage: python tools/build_shell.py ROOT [--changed-notes=slug1,slug2] papers/<slug>/card.json [...]
Always pass the full allowlist of public cards. The optional switch rebuilds only
the named result pages and any missing result pages, plus the six collection indexes.
Integral published PDF, TeX, figures, archives and manuscript readers are never rebuilt.
This script does not read other cards, change article readers, or deploy.
"""
from pathlib import Path
from datetime import date
from html import escape
from urllib.parse import urlsplit, quote
from collections import defaultdict
import hashlib, json, re, sys

ROOT=Path(sys.argv[1]).resolve()
# Version the generated catalogue's interactive script to avoid stale caches.
SHELL_VERSION=hashlib.sha256((ROOT/'assets/shell.js').read_bytes()).hexdigest()[:16]
CATALOG_SEARCH_VERSION=hashlib.sha256((ROOT/'assets/catalog-search.js').read_bytes()).hexdigest()[:16]
CATALOG_SEARCH_CSS_VERSION=hashlib.sha256((ROOT/'assets/catalog-search.css').read_bytes()).hexdigest()[:16]
PROJECT='OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry'
BASE='https://opencombgeo.github.io'
PAGES={'':'Home','results':'Results','preprints':'Preprints','library':'Library','verify':'Verification','about':'About'}
# The explicit registry owns display labels and cross-topic memberships. Stable
# primary areas and old ?area= links are retained; each manuscript has one slug.
TOPIC_REGISTRY=json.loads((ROOT/'tools/topic_registry.json').read_text(encoding='utf-8'))
TOPIC_ROWS=TOPIC_REGISTRY['topics']
AREAS=[row['id'] for row in TOPIC_ROWS]
PRIMARY_AREAS=AREAS
if TOPIC_REGISTRY.get('schema')!=2 or len(AREAS)!=len(set(AREAS)) or any(row.get('kind')!='area' for row in TOPIC_ROWS) or any(not isinstance(x,str) or not x.strip() for x in AREAS):raise ValueError('Invalid topic registry')
PRIMARY_OVERRIDES=TOPIC_REGISTRY.get('primary_overrides',{})
ADDITIONAL_MEMBERSHIPS=TOPIC_REGISTRY.get('additional_memberships',{})
QUERY_ALIASES=TOPIC_REGISTRY.get('query_aliases',{})
# Current significance is an editorial assessment, not part of the immutable manuscript.
# Explicitly reviewed overrides supersede the historical score in a published card.
SIGNIFICANCE_REGISTRY=json.loads((ROOT/'tools/significance_registry.json').read_text(encoding='utf-8'))
SIGNIFICANCE_OVERRIDES=SIGNIFICANCE_REGISTRY.get('ratings',{})
if SIGNIFICANCE_REGISTRY.get('schema')!=1 or not isinstance(SIGNIFICANCE_OVERRIDES,dict) or any(not re.fullmatch(r'[a-z0-9-]+',k) or type(v) is not int or not 1<=v<=5 for k,v in SIGNIFICANCE_OVERRIDES.items()):raise ValueError('Invalid reviewed significance registry')

if any(not isinstance(v,dict) for v in (PRIMARY_OVERRIDES,ADDITIONAL_MEMBERSHIPS,QUERY_ALIASES)) or any(ar not in PRIMARY_AREAS for ar in PRIMARY_OVERRIDES.values()) or any(ar not in AREAS for ar in QUERY_ALIASES.values()):raise ValueError('Invalid topic registry overrides or aliases')
def e(value):return escape(str(value),quote=True)
def within(p):
    p=p.resolve()
    if not p.is_relative_to(ROOT):raise ValueError('Path leaves staging directory')
    return p
def artifact(value):
    if not isinstance(value,str) or not re.fullmatch(r'/[A-Za-z0-9._/-]+',value):raise ValueError('Invalid artifact path')
    parts=value.strip('/').split('/')
    if any(p in ('','.','..') for p in parts):raise ValueError('Invalid path component')
    p=within(ROOT.joinpath(*parts))
    if value.endswith('/'):p=within(p/'index.html')
    if not p.is_file():raise ValueError('Missing staged artifact: '+value)
    return value
def external(url):
    p=urlsplit(url)
    if p.scheme!='https' or not p.hostname or p.username or p.password:raise ValueError('Expected reviewed HTTPS bibliography URL')
    return url
args=sys.argv[2:]
changed_notes=None
if args and args[0].startswith('--changed-notes='):
    raw=args.pop(0).split('=',1)[1]
    changed_notes=set(raw.split(',')) if raw else set()
    if any(not re.fullmatch(r'[a-z0-9-]+',s) for s in changed_notes):raise ValueError('Invalid changed slug')
cards=[];seen=set()
for arg in args:
    m=re.fullmatch(r'papers/([a-z0-9-]+)/card\.json',arg)
    if not m or m[1] in seen:raise ValueError('Expected distinct exact approved card paths')
    slug=m[1];seen.add(slug)
    c=json.loads(within(ROOT/arg).read_text(encoding='utf-8'));c['slug']=slug;c['day']=date.fromisoformat(c['date'])
    for key in ('title','author','area','question','answer'):
        if not isinstance(c[key],str) or not c[key].strip():raise ValueError('Missing card field '+key)
    # Editorial reclassification is separate from the immutable manuscript card.
    c['area']=PRIMARY_OVERRIDES.get(slug,c['area'])
    if c['area'] not in PRIMARY_AREAS:raise ValueError('New card requires a reviewed primary topic: '+c['area'])
    extras=c.get('topics',[])
    curated=ADDITIONAL_MEMBERSHIPS.get(slug,[])
    if any(not isinstance(v,list) or any(not isinstance(a,str) or a not in AREAS for a in v) for v in (extras,curated)):raise ValueError('Unknown additional topic for '+slug)
    c['all_topics']=list(dict.fromkeys([c['area'],*extras,*curated]))
    for key in ('pdf','reader','figure'):artifact(c[key])
    if c['author']!='Alexander Tolmachev':raise ValueError('Unreviewed author')
    for h in c.get('prior_work',[]):
        if not isinstance(h['year'],int) or not isinstance(h['description'],str):raise ValueError('Invalid history')
        external(h['url'])
    if 'significance' in c and (type(c['significance']) is not int or not 1<=c['significance']<=5):raise ValueError('Invalid significance')
    if slug in SIGNIFICANCE_OVERRIDES:c['significance']=SIGNIFICANCE_OVERRIDES[slug]
    # Sources remain in GitHub; only a verified reproducibility archive is linked on-site.
    c['archive_link']=artifact(c['archive']) if c.get('archive') else ''
    cards.append(c)
# Validate all selected editions before grouping; historical editions never count
# as independent results. Their exact artifact links remain in the primary history.
by_slug={c['slug']:c for c in cards}
if not set(SIGNIFICANCE_OVERRIDES)<=set(by_slug):raise ValueError('Significance registry contains an unselected slug')
for c in cards:
    if 'historical_of' not in c:continue
    target=c['historical_of']
    if not isinstance(target,str) or target not in by_slug:
        raise ValueError('Historical edition requires selected canonical card')
    primary=by_slug[target]
    if target==c['slug'] or 'historical_of' in primary or c['area']!=primary['area'] or c['author']!=primary['author'] or c['day']<primary['day']:
        raise ValueError('Invalid historical edition relation')
    desc=c.get('history_description','Alternative version: '+c['title'])
    if not isinstance(desc,str) or not desc.strip():raise ValueError('Invalid historical edition description')
    c['historical_label']=desc.strip().rstrip('.')
    primary.setdefault('historical_editions',[]).append(c)
all_editions=cards[:]
cards=[c for c in cards if 'historical_of' not in c]
if not cards:raise ValueError('Supply at least one approved card')
if not (set(ADDITIONAL_MEMBERSHIPS)|set(PRIMARY_OVERRIDES)).issubset(seen):raise ValueError('Topic membership references an unselected slug')
if changed_notes is not None and not changed_notes.issubset(seen):raise ValueError('Changed slug outside selection')
# Keep the scholarly date separate from the order in which the public catalogue
# received a manuscript. A batch has one rank, stable across subsequent edits.
# New slugs must be explicitly named in the current release's changed-notes
# set; they all receive the next rank. Atomic replacement also protects a
# hard-linked previous staging snapshot.
publication_path=ROOT/'tools/publication_order.json'
publication=json.loads(publication_path.read_text(encoding='utf-8'))
ranks=publication.get('batch_by_slug',{})
if publication.get('schema')!=1 or not isinstance(ranks,dict) or any(not re.fullmatch(r'[a-z0-9-]+',k) or type(v) is not int or v<1 for k,v in ranks.items()):
    raise ValueError('Invalid publication order registry')
# Original publication ranks stay immutable. Revision releases have their own
# ranks, indexed by edition citation ID (including retained historical IDs).
edition_ranks=publication.setdefault('batch_by_edition',{})
valid_revisions={ed.get('citation_id') for ed in all_editions if ed.get('edition_number',1)>1}
if (not isinstance(edition_ranks,dict) or not set(edition_ranks)<=valid_revisions
        or any(not isinstance(k,str) or not re.fullmatch(r'[a-z0-9-]+',k)
               or type(v) is not int or v<1 for k,v in edition_ranks.items())):
    raise ValueError('Invalid revision publication order registry')
missing={c['slug'] for c in cards}-set(ranks)
missing_revisions={c['slug']:c['citation_id'] for c in cards
                   if c.get('edition_number',1)>1 and c.get('citation_id') not in edition_ranks}
if missing or missing_revisions:
    if changed_notes is None or not (missing|set(missing_revisions)).issubset(changed_notes):
        raise ValueError('New publication ranks require an explicit release batch')
    batch=max([0,*ranks.values(),*edition_ranks.values()])+1
    ranks.update({slug:batch for slug in sorted(missing)})
    edition_ranks.update({eid:batch for eid in sorted(missing_revisions.values())})
    pending=publication_path.with_suffix('.json.tmp')
    pending.write_text(json.dumps(publication,ensure_ascii=False,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    pending.replace(publication_path)
for ed in all_editions:
    ed['publication_batch']=ranks[ed.get('historical_of',ed['slug'])]
    ed['catalogue_day']=date.fromisoformat(ed.get('edition_date',ed['date']))
    ed['catalogue_batch']=edition_ranks.get(ed.get('citation_id'),ed['publication_batch'])
def original_key(c):return (-c['day'].toordinal(),-c['publication_batch'],c['title'].casefold(),c['slug'])
def newest_key(c):return (-c['catalogue_day'].toordinal(),-c['catalogue_batch'],c['title'].casefold(),c['slug'])
cards.sort(key=newest_key)
# Keep citation and verification list order exactly as it was.
all_editions.sort(key=original_key)
citation_ids=[ed.get('citation_id',ed['slug']) for ed in all_editions]
if any(not isinstance(s,str) or not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*',s) for s in citation_ids):raise ValueError('Unsafe edition citation identity')
ids=[sid+suffix for sid in citation_ids for suffix in ('','-title','-work')]
if len(ids)!=len(set(ids)) or set(ids)&{'content','main','top','about','citation'}:raise ValueError('Duplicate or reserved edition citation identity')
for c in cards:
    eds=c.get('historical_editions',[])
    if not eds and 'edition_number' not in c:continue
    v=c.get('edition_number')
    if type(v) is not int or v<2 or len(eds)!=v-1:raise ValueError('Nonsequential revision lineage')
    if not isinstance(c.get('revision_summary'),str) or not c['revision_summary'].strip():raise ValueError('Revision changes required')
    if c.get('citation_id')!=c['slug']+'-v'+str(v):raise ValueError('Invalid current revision citation ID')
    current_id=c['citation_id']
    if c['pdf']!='/preprints/'+current_id+'.pdf' or c['reader']!='/reading/'+current_id+'/' or c['source']!='/papers/'+current_id+'/':raise ValueError('Invalid version-specific current paths')
    by_number={e.get('edition_number'):e for e in eds}
    if set(by_number)!=set(range(1,v)):raise ValueError('Missing or duplicate historical edition numbers')
    previous=c['day']
    for number in range(1,v):
        ed=by_number[number]
        eid=c['slug'] if number==1 else c['slug']+'-v'+str(number)
        if ed['slug']!=c['slug']+'-v'+str(number)+'-history' or ed.get('citation_id')!=eid or ed['day']!=c['day']:raise ValueError('Invalid historical identifier or first date')
        d=date.fromisoformat(ed.get('edition_date',ed['date']))
        if d<previous or d>date.fromisoformat(c['edition_date']):raise ValueError('Edition dates go backwards')
        previous=d
for ed in all_editions:
    if ed.get('edition_date') and (date.fromisoformat(ed['edition_date'])<ed['day'] or ed.get('revised')!=ed['edition_date']):raise ValueError('Inconsistent edition date')
    if 'historical_of' in ed and not re.fullmatch(r'Earlier edition \(v[1-9][0-9]*\)',ed['historical_label']):raise ValueError('Unvalidated historical edition descriptor')

# The presentation is shared by the public catalogue and result overviews.
# Manuscript HTML, PDFs, TeX, figures and reproducibility archives are never rewritten.
from html.parser import HTMLParser
from collections import Counter

AREALABEL={row['id']:row['label'] for row in TOPIC_ROWS}
DESCRIPTIONS={row['id']:row['description'] for row in TOPIC_ROWS}
METHODS=(('Find a question','Start from a published problem or a gap between known bounds. Keep the prior work and history visible.'),('Develop an argument','Seek a proof, a counterexample, or a method that applies beyond one numerical case.'),('Check the evidence','Separate correctness from novelty. When a proof uses a computation, provide an exact replay where available.'))
LEAD1='We use AI to investigate open problems in combinatorial geometry, including diameter partitions, distance graphs, colorings, packings and coverings.'
LEAD2='Our research also explores connections with metric geometry, coding theory and related fields.'
ORIGIN='https://github.com/OpenCombGeo/opencombgeo.github.io'
COUNT=len(cards)
# Primary groups retain a unique paper listing. Memberships drive search and
# topic counts; summing topic counts can exceed the number of distinct papers.
groups=defaultdict(list);members=defaultdict(list)
for c in cards:
    groups[c['area']].append(c)
    for ar in c['all_topics']:members[ar].append(c)
import hashlib
from math_markup import approved_render,candidates
MATH_SPANS=json.loads(within(ROOT/'tools/card_math_spans.json').read_text())['reviewed_spans']
NOTE_EXCERPTS=json.loads(within(ROOT/'tools/note_public_excerpts.json').read_text())['entries']
def rich(value):
    key=hashlib.sha256(value.encode()).hexdigest()
    reviewed=MATH_SPANS.get(key)
    if reviewed is None:
        if list(candidates(value)):
            raise ValueError('New mathematical text requires reviewed current formula spans before catalogue generation')
        return e(value)
    return approved_render(value,reviewed)
def note_extra(c):
    entry=NOTE_EXCERPTS.get(c['slug'])
    if entry is None:return {}
    actual=within(ROOT/c['reader'].strip('/')/'index.html')
    if hashlib.sha256(actual.read_bytes()).hexdigest()!=entry['reader_sha256']:
        raise ValueError('Reviewed result-overview excerpts are from a different manuscript edition: '+c['slug'])
    return entry
for c in cards:c['note_extra']=note_extra(c)
def raw_a(href,markup,cls=''):
    return '<a '+(f'class="{e(cls)}" ' if cls else '')+f'href="{e(href)}">'+markup+'</a>'
def math_a(href,label,cls=''):return raw_a(href,rich(label),cls)
def area_label(a):return AREALABEL.get(a,a)
def nice(c):return c['day'].strftime('%d %B %Y').lstrip('0')
def a(href,label,cls=''):
    return '<a '+(f'class="{e(cls)}" ' if cls else '')+f'href="{e(href)}">{e(label)}</a>'
def time(c):return f'<time datetime="{e(c["date"])}">{nice(c)}</time>'
def edition_date(c): return c.get('edition_date',c['date'])
def edition_nice(c): return date.fromisoformat(edition_date(c)).strftime('%d %B %Y').lstrip('0')
def edition_time(c): return f'<time datetime="{e(edition_date(c))}">{edition_nice(c)}</time>'
def version_label(c): return ('Version '+str(c['edition_number'])+', ') if c.get('edition_number') else ''
def revision_badge(c): return (' · v'+str(c['edition_number'])+(' (first published '+nice(c)+')' if edition_date(c)!=c['date'] else '')) if c.get('edition_number',1)>1 else ''
def location(prefix,c,k):return prefix+c[k].lstrip('/')
def note(prefix,c):return prefix+'notes/'+c['slug']+'/'
def area_url(pre,ar):return pre+'results/?area='+quote(ar,safe='')
def action(h,label,primary=False):return a(h,label,'pill primary' if primary else 'pill')
def bib(c):
    return '@misc{tolmachev-'+str(date.fromisoformat(edition_date(c)).year)+'-'+c.get('citation_id',c['slug'])+',\n  author = {Tolmachev, Alexander},\n  title = {{'+c['title']+'}},\n  year = {'+str(date.fromisoformat(edition_date(c)).year)+'},\n  date = {'+edition_date(c)+'},\n  howpublished = {{'+PROJECT+'}},\n  '+('note = {Version '+str(c['edition_number'])+'},\n  ' if c.get('edition_number') else '')+'url = {'+BASE+c['pdf']+'}\n}'
year=min(c['day'].year for c in cards)
project_bib='@misc{tolmachev-'+str(year)+'-opencombgeo,\n  author = {Tolmachev, Alexander},\n  title = {{'+PROJECT+'}},\n  year = {'+str(year)+'},\n  url = {'+BASE+'/}\n}'
def bib_box(label,value):
    return f'<details class="cite-disclosure"><summary>{e(label)}</summary><div class="cite-code"><pre>{e(value)}</pre><button type="button" class="copy cite-copy">Copy BibTeX</button></div></details>'
def collection_cite():
    return f'<p class="cite-entry">Alexander Tolmachev. <em>{e(PROJECT)}</em>, {year}. {a(BASE+"/",BASE+"/")}</p>{bib_box("Collection BibTeX",project_bib)}'
def standalone_cite(c,prefix):
    return f'<p class="cite-entry cite-standalone-entry">{e(c["author"])}. <em>{rich(c["title"])}</em>. {e(PROJECT)}, {version_label(c)}{edition_nice(c)}. {a(location(prefix,c,"pdf"),BASE+c["pdf"])}</p>{bib_box("Standalone BibTeX",bib(c))}'
def history(c,prefix):
    rows=[]
    for h in sorted(c.get('prior_work',[]),key=lambda h:h['year']):
        label=c['note_extra'].get('history_labels',{}).get(h['url'])
        rows.append((str(h['year']),rich(h['description'].rstrip('.'))+' '+(raw_a(h['url'],label['html']) if label else a(h['url'],'Source'))))
    for ed in sorted(c.get('historical_editions',[]),key=lambda x:(x.get('edition_number',1),date.fromisoformat(edition_date(x)),x['title'])):
        ed_day=date.fromisoformat(edition_date(ed))
        txt=e(ed_day.strftime('%d %B').lstrip('0'))+' · '+e(ed['historical_label'])+' '+a(location(prefix,ed,'reader'),'HTML')+' '+a(location(prefix,ed,'pdf'),'PDF')+' '+a(note(prefix,ed),'Overview')+' '+a(prefix+'citations/#'+ed.get('citation_id',ed['slug']),'Citation')
        if ed['archive_link']:txt+=' '+a(location(prefix,ed,'archive_link'),'Verification package')
        rows.append((str(ed_day.year),txt))
    return '<ol class="result-history">'+''.join(f'<li class="ocg-history-entry"><span class="history-date"><time datetime="{yr}">{yr}</time></span> <div class="history-row-prose">{copy}</div></li>'for yr,copy in rows)+'</ol>' if rows else ''
def status(c):
    return 'Significance: '+(str(c['significance'])+'/5' if 'significance'in c else 'Unscored')
def dat(c):
    terms=' '.join(c[k]for k in ('title','question','answer','area'))
    extra=''
    if len(c['all_topics'])>1:
        terms+=' '+' '.join(area_label(ar) for ar in c['all_topics'][1:])
        extra=' data-topics="'+e(json.dumps(c['all_topics'],ensure_ascii=False,separators=(',',':')))+'"'
    return f'data-entry data-title="{e(c["title"])}" data-area="{e(c["area"])}" data-date="{e(edition_date(c))}" data-publication-batch="{c["catalogue_batch"]}" data-significance="{c.get("significance","")}" data-package="{int(bool(c["archive_link"]))}" data-search="{e(terms)}"'+extra
def layout(route,title,content,slug=None):
    prefix='../../' if slug else ('../' if route else './')
    path='notes/'+slug+'/' if slug else route+('/'if route else '')
    active=('results' if slug else 'about' if route=='citations' else route)
    links=''.join(f'<a href="{prefix}{k+"/" if k else ""}"'+(' aria-current="page"' if k==active else '')+f'>{v}</a>'for k,v in PAGES.items())
    sheets=['style','presentation']
    if not route and not slug:sheets+=['home-edition']
    if route in {'library','preprints','verify'}:sheets+=['library-verification']
    if route in {'results','library','preprints'} or slug:sheets+=['result-edition']
    if route in {'results','about','library','preprints','citations'} or slug:sheets+=['citation-edition']
    sheets+=['responsive-edition','math-typography','shell']
    css=''.join(f'<link rel="stylesheet" href="{prefix}assets/{s}.css">'for s in sheets)
    catalog_search=not slug and route in {'results','library','preprints'}
    if catalog_search:css+=f'<link rel="stylesheet" href="{prefix}assets/catalog-search.css?v={CATALOG_SEARCH_CSS_VERSION}">'
    script=f'{prefix}assets/catalog-search.js?v={CATALOG_SEARCH_VERSION}' if catalog_search else f'{prefix}assets/shell.js?v={SHELL_VERSION}'
    cls='wrap page note result-page' if slug else {'':'wrap research-folio ocg-home','results':'wrap','preprints':'wrap page library','library':'wrap page library','verify':'wrap page verify-page','about':'wrap page about-page','citations':'wrap page about-page'}[route]
    return f'''<!doctype html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>{e(title)} | OpenCombGeo</title><link rel="canonical" href="{BASE}/{e(path)}">{css}</head><body>
<a class="skip" href="#content">Skip to content</a><header class="top"><div class="wrap top-inner">{a(prefix,'OpenCombGeo','brand')}<nav aria-label="Main navigation">{links}</nav></div></header>
<main id="content" class="{cls}">{content}</main><footer><div class="wrap foot"><span>OpenCombGeo</span>{a(prefix+'about/','About the project')}</div></footer><script defer src="{script}"></script>'''+(f'<script defer src="{prefix}assets/math-reading.js"></script>' if slug or '<math ' in content else '')+'</body></html>\n'
def badges(c,prefix):
    buttons=''.join(f'<button type="button" class="topic-badge" data-card-area="{e(ar)}">{e(area_label(ar))}</button>' for ar in c['all_topics'])
    return f'<div class="card-kicker">{buttons}<span class="card-date">{"Result date: " if c.get('edition_number',1)==1 else ""}{edition_time(c)}{revision_badge(c)}</span></div>'
def result_card(c):
    pre='../';slug=c['slug'];n=note(pre,c); hist=history(c,pre)
    qa=''.join(f'<div class="fact{(" card-answer"if label=="Answer" else "")}"><dt>{label}</dt><dd class="prose">{rich(c[key])}</dd></div>'for key,label in [('question','Question'),('answer','Answer')])
    archive=a(location(pre,c,'archive_link'),'Verification package') if c['archive_link'] else ''
    return f'''<article class="card" id="{slug}" data-note data-date-kind="result" data-importance="{c.get('significance','')}" {dat(c)}>{badges(c,pre)}<div class="card-head"><h3>{math_a(n,c['title'])}</h3><div class="meta"><span class="chip proof">Manuscript</span><span class="chip importance">{status(c)}</span></div></div><div class="card-with-figure"><div class="card-text"><dl class="card-qa">{qa}</dl></div><figure class="card-figure"><a href="{n}#figure"><picture><img src="{e(location(pre,c,'figure'))}" alt="Illustration for {e(c['title'])}" loading="lazy" decoding="async"></picture></a></figure></div><div class="card-footer"><div class="card-preprint-row">{a(n+'#main-result','Main result')} {a(location(pre,c,'reader'),'Preprint (HTML)','card-preprint')} {a(location(pre,c,'pdf'),'PDF')} {a(n+'#verification','Verification')} {a(n+'#citation','How to cite','cite-index-link')}</div></div>{('<details class="card-history"><summary>History</summary>'+hist+'</details>'if hist else '')}</article>'''
def paper(c):
    pre='../';n=note(pre,c)
    return f'''<article class="library-paper" id="{c['slug']}" {dat(c)}><p class="eyebrow">Research manuscript</p><h3>{math_a(n,c['title'])}</h3><p class="byline">{e(c['author'])} · {edition_time(c)}{revision_badge(c)}</p><p>{rich(c['answer'])}</p><div class="link-buttons">{action(location(pre,c,'pdf'),'PDF',True)} {action(location(pre,c,'reader'),'Read HTML')} {action(n+('#history' if c.get('prior_work') or c.get('historical_editions') else '#main-result'),'Problem history' if c.get('prior_work') or c.get('historical_editions') else 'Main result')} {a(n+'#citation','How to cite','cite-index-link')}</div></article>'''
def section_heading(id,label,more,url):
    return f'<div class="home-section-head"><h2 id="{id}">{e(label)}</h2>{a(url,more)}</div>'
def home():
    prefix='./'
    topic_links=''.join(f'<a class="folio-topic" href="{e(area_url(prefix,area))}"><h3>{e(area_label(area))}</h3><p>{e(DESCRIPTIONS.get(area,area))}</p><span>View results</span></a>'for area in PRIMARY_AREAS if area in members)
    rank=sorted((c for c in cards if 'significance'in c),key=lambda c:(-c['significance'],*newest_key(c)))[:5]
    ranked=''.join(f'<li data-result-id="{c["slug"]}" data-significance="{c["significance"]}"><div><span class="home-topic">{e(area_label(c["area"]))}</span><h3>{math_a(note(prefix,c)+"#main-result",c["title"])}</h3></div><span class="home-significance">Significance <strong>{c["significance"]}/5</strong></span></li>'for c in rank)
    fresh=''.join(f'<li data-article-date="{edition_date(c)}"><div><p class="home-paper-meta"><span class="home-topic">{e(area_label(c["area"]))}</span>{edition_time(c)}{revision_badge(c)}</p><h3>{math_a(location(prefix,c,"reader"),c["title"])}</h3></div><a class="pill" href="{e(location(prefix,c,"pdf"))}" aria-label="PDF: {e(c['title'])}">PDF</a></li>'for c in cards[:5])
    return f'''<section class="home-thesis" aria-labelledby="home-title"><h1 id="home-title"><span class="home-brand">OpenCombGeo:</span> AI-Assisted Mathematical<br class="home-break"> Research in Combinatorial Geometry</h1><p class="home-byline">Directed and curated by {a('./about/#author-title','Alexander Tolmachev')} · <span data-result-count>{COUNT} research results</span></p><p class="home-lead">{LEAD1}<br class="home-lead-break"> {LEAD2}</p><div class="link-buttons">{action('./results/','Browse results',True)} {action('./preprints/','Read preprints')}</div></section>
<section class="folio-topics" aria-labelledby="topics"><h2 id="topics">Research areas</h2><div class="folio-topics-grid">{topic_links}</div></section>
<section class="home-method" aria-labelledby="method">{section_heading('method','How it works','Research methodology','./about/#workflow')}<div class="home-method-grid">{''.join(f'<article><h3>{e(head)}</h3><p>{e(desc)}</p></article>'for head,desc in METHODS)}</div><div class="link-buttons">{action('./verify/','Verification and replay',True)} {action('./about/#citation','Cite OpenCombGeo')}</div></section>
<section class="home-rank" aria-labelledby="home-significance">{section_heading('home-significance','Most significant results','See all by significance','./results/?sort=significance')}<p class="home-section-note">Ranked by the catalogue’s {a('./about/#significance','editorial significance')}; most recent first when scores match.</p><ol class="home-paper-list home-ranked-list">{ranked}</ol></section>
<section class="home-library" aria-labelledby="home-papers">{section_heading('home-papers','Recent articles','All preprints','./preprints/')}<ul class="home-paper-list">{fresh}</ul></section>'''
def controls(topic_buttons=False,route='results'):
    opt=''.join(f'<option value="{e(ar)}">{e(area_label(ar))}</option>'for ar in AREAS if ar in members)
    def topic_button(ar):return f'<button type="button" data-topic="{e(ar)}" aria-pressed="{str(not ar).lower()}">{e(area_label(ar) if ar else "All topics")}</button>'
    tabs=('<div class="tabs" aria-label="Filter by topic">'+''.join(topic_button(ar) for ar in ['']+[ar for ar in PRIMARY_AREAS if ar in members])+'</div>') if topic_buttons else ''
    query='<div class="catalog-search-field" role="search"><label for="query">Search the collection</label><div class="catalog-search-input"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" aria-hidden="true"><circle cx="10.8" cy="10.8" r="6.4"/><path d="m15.6 15.6 4.5 4.5" stroke-linecap="round"/></svg><input id="query" type="search" placeholder="Titles, topics, questions…" autocomplete="off" spellcheck="false" aria-describedby="search-help"><button id="clear-search" class="catalog-search-clear" type="button" aria-label="Clear search" title="Clear search" hidden>×</button></div><div class="catalog-search-help"><span id="search-help">All words, exact phrases in quotes; typos supported.</span><button id="reset-all-filters" type="button" class="filter-reset" hidden>Reset all filters</button></div><p id="search-status" class="catalog-search-status" role="status" aria-live="polite" hidden></p></div>'
    area=f'<div{" hidden" if route=="results" else ""}><label for="area">Topic</label><select id="area" data-aliases="{e(json.dumps(QUERY_ALIASES,ensure_ascii=False,separators=(chr(44),chr(58))))}"><option value="">All topics</option>{opt}</select></div>'
    if route=='results':
        formats='<div><label for="format">Evidence</label><select id="format"><option value="">All manuscripts</option><option value="archive">With verification package</option></select></div>'
        order='<div id="catalog-sort-field"><label for="sort">Order</label><select id="sort"><option value="newest">Newest first</option><option value="relevance" hidden disabled>Most relevant</option><option value="oldest">Oldest first</option><option value="significance">Highest significance</option></select></div>'
        return '<div class="controls result-tools catalog-search-controls">'+query+area+formats+order+'</div>'+tabs
    formats=f'<div{" hidden" if route=="preprints" else ""}><label for="format">Format</label><select id="format"><option value="">All formats</option><option value="pdf">PDF manuscripts</option><option value="html">Reading notes and result links</option></select></div>'
    order='<div id="catalog-sort-field" data-always-hidden="true" hidden><label for="sort">Order within topics</label><select id="sort"><option value="newest">Newest first</option><option value="relevance" hidden disabled>Most relevant</option><option value="oldest">Oldest first</option><option value="significance">Significance</option></select></div>'
    css='library-tools' if route=='library' else 'library-tools preprint-tools'
    return f'<div class="{css} catalog-search-controls">'+query+area+formats+order+'</div>'
def empty():
    return '<p id="no-results" class="results-empty" hidden>No matching results. <button id="clear-filters" type="button" class="filter-reset">Clear filters</button></p>'
def count():
    return f'<p id="visible-count" class="quiet" aria-live="polite">{COUNT} research results</p>'
def results():
    return f'''<section class="hero"><p class="eyebrow">OpenCombGeo</p><h1>Research results</h1><p class="lead">Questions from the literature, precise answers, and evidence you can check. The focus is partitions into parts of smaller diameter, diameter graphs, Borsuk’s problem, and closely related questions.</p><div class="hero-links">{a('#catalog','Browse results')} {a('../preprints/','Browse preprints')}</div></section><section id="catalog" class="catalog" aria-labelledby="catalog-title"><div class="section-top"><div><p class="eyebrow">Research index</p><h2 id="catalog-title">Research results</h2></div>{count()}</div><div id="catalogue-tools">{controls(True)}</div><p class="quiet">{a('../about/#significance','How significance is rated')}</p><div id="results" class="card-list">{''.join(result_card(c) for c in cards)}</div>{empty()}<noscript><p>All entries are shown by result date and, within each date, by publication batch. Enable JavaScript to search, filter, or change the order.</p></noscript></section><p class="return-row" id="about"><a href="../about/">About the project and how to read the catalogue</a></p>'''
def themed_catalog(is_library):
    h='Reading library' if is_library else 'Preprints'
    default='Research manuscripts, grouped by subject. Each topic keeps PDF manuscripts and HTML proof notes together. Manuscript sources stay in the GitHub repository.' if is_library else 'Research manuscripts. Search by title, subject, or keyword. For proof notes and supporting materials, browse the separate reading library.'
    nav=''.join(f'<li><a href="?area={quote(ar,safe="")}#all-materials" data-topic-link="{e(ar)}">{e(area_label(ar))} <small>{len(members[ar])}</small></a></li>'for ar in AREAS if ar in members)
    chunks=[]
    for ar in AREAS:
        if ar not in groups:continue
        listing='<div class="paper-grid card-list">'+''.join(paper(c)for c in groups[ar])+'</div>'
        if is_library:listing='<div class="library-topic-subsection"><h3>PDF manuscripts</h3>'+listing+'</div>'
        chunks.append(f'<section class="library-topic-group topic-group" id="topic-{AREAS.index(ar)}"><div class="library-topic-title"><h2>{e(area_label(ar))}</h2></div>{listing}</section>')
    actions=(action('../preprints/','Browse preprints',True)+' '+action('../verify/','Verification & replay')+' '+action(ORIGIN,'GitHub')) if is_library else (action('../citations/','Manuscript citations',True)+' '+action('../library/','Reading library')+' '+action('../verify/','Verification & replay'))
    form=controls(route='library' if is_library else 'preprints')
    editorial_note='' if is_library else '<p class="quiet">Browse the main manuscripts. Previous editions and related proofs are linked from each project’s History.</p>'
    return f'<section class="library-hero"><p class="eyebrow">{"Reading edition" if is_library else "Manuscripts"}</p><h1 class="page-title">{h}</h1><p class="page-intro">{default}</p><div class="link-buttons">{actions}</div><nav aria-label="Topics"><ul class="topic-index">{nav}</ul></nav><p class="quiet">A manuscript may belong to more than one topic; each is listed only once.</p></section>{form}{editorial_note}{count()}{empty()}<div id="all-materials">{"".join(chunks)}</div>'
# Copy only the abstract and AI-disclosure paragraphs of the selected public
# manuscript. Keep literal MathML and TeX annotations; no executable markup, IDs
# or URLs are copied from any reader. Unknown markup leaves the pointer to the
# original article in place rather than guessing at scientific text.
class SafeExcerpt(HTMLParser):
    tags={'p','strong','em','sub','sup','b','i','math','semantics','annotation','mrow','mi','mo','mn','mtext','mspace','msup','msub','msubsup','msqrt','mroot','mfrac','mtable','mtr','mtd','mfenced','mstyle','munder','mover','munderover','mpadded','menclose','mmultiscripts','mprescripts','none'}
    attrs={'math':{'xmlns','display'},'annotation':{'encoding'},'mo':{'form','minsize','maxsize','stretchy','fence','separator','largeop','movablelimits','accent','lspace','rspace'},'mi':{'mathvariant'},'mspace':{'width','height','depth'},'mfrac':{'linethickness','displaystyle'}}
    def __init__(self):super().__init__(convert_charrefs=True);self.out=[];self.safe=True
    def handle_starttag(self,k,attrs):
        if k not in self.tags:self.safe=False;return
        allowed=self.attrs.get(k,set())
        if any(n not in allowed for n,v in attrs):self.safe=False;return
        self.out.append('<'+k+''.join(f' {n}="{e(v)}"' for n,v in attrs)+'>')
    def handle_endtag(self,k):
        if k not in self.tags:self.safe=False;return
        self.out.append('</'+k+'>')
    def handle_data(self,d):self.out.append(e(d))
    def handle_comment(self,d):pass
def excerpt(text,pattern):
    m=re.search(pattern,text,re.S|re.I)
    if not m:return ''
    p=SafeExcerpt();p.feed(m[1]);p.close()
    return ''.join(p.out) if p.safe else ''
def public_excerpts(c):
    text=within(ROOT/c['reader'].strip('/')/'index.html').read_text(encoding='utf-8')
    abstract=excerpt(text,r'<div\b[^>]*\bclass="abstract"[^>]*>\s*<(?:div|p)\b[^>]*\bclass="abstract-title"[^>]*>.*?</(?:div|p)>\s*(<p>.*?</p>)')
    ai=excerpt(text,r'<h2\b[^>]*\bid="ai-usage"[^>]*>.*?</h2>\s*(<p>.*?</p>)')
    return abstract,ai
def result_note(c):
    pre='../../';hi=history(c,pre);abs_,ai=public_excerpts(c);r=location(pre,c,'reader');p=location(pre,c,'pdf')
    verify=a(location(pre,c,'archive_link'),'Verification package','pill') if c['archive_link'] else ''
    significance=f'<p class="meta"><span class="chip importance">{status(c)}</span></p>'
    extra=c['note_extra']
    def section(id,title,markup):
        return f'<section class="note-block" id="{id}"><h2>{title}</h2>{markup}</section>' if markup else ''
    improvement=section('difference','What improved',extra.get('what_improved',''))
    scope=section('scope','Scope',extra.get('scope',''))
    outline='<ul class="proof-outline">'+''.join('<li>'+raw_a(r+'#'+x['id'],x['html'])+'</li>'for x in extra.get('proof_outline',[]))+'</ul>' if extra.get('proof_outline') else ''
    method=section('method','How the proof works',extra.get('method','')+outline)
    return f'''<header class="result-hero"><p class="eyebrow">{' · '.join(a(area_url(pre,ar),area_label(ar)) for ar in c['all_topics'])}</p><h1 class="page-title">{rich(c["title"])}</h1><p class="reading-subtitle">{e(c["author"])} · {edition_time(c)}{revision_badge(c)}</p><div class="link-buttons">{action(r,"Read the proof",True)} {action(p,"PDF")} {action("#verification","Verification")} {(action("#history","History") if hi else "")} {action("#citation","How to cite")}</div></header>
<section class="note-block" id="question"><h2>The question</h2><p>{rich(c["question"])}</p></section>
<section class="note-block" id="main-result"><h2>Main result</h2><p>{rich(c["answer"])}</p></section>
{improvement}
<figure id="figure" class="article-figure"><img src="{e(location(pre,c,"figure"))}" alt="Illustration for {e(c['title'])}" loading="lazy" decoding="async"></figure>
{('<section class="note-block" id="abstract"><h2>Abstract</h2>'+abs_+'</section>' if abs_ else '')}
{method}
{scope}
{section('revision','Revision details','<p>'+e(c['revision_summary'])+'</p>') if c.get('edition_number',1)>1 else ''}
<section class="note-block" id="significance"><h2>Significance</h2>{significance}<p>{a('../../about/#significance','How significance is rated')}</p></section>
{('<section class="note-block" id="history"><h2>History</h2>'+hi+'</section>' if hi else '')}
<section class="note-block" id="verification"><h2>Verification</h2><div class="link-buttons">{action(ORIGIN+'/tree/main/'+c['source'].strip('/') if c.get('edition_date') else ORIGIN+'/tree/main/papers/'+c['slug'],'Article sources')} {verify}</div></section>
{('<section class="note-block" id="ai-usage"><h2>AI Usage</h2>'+ai+'</section>' if ai else '')}
<section class="cite-panel" id="citation"><h2>How to cite</h2>{standalone_cite(c,pre)}<div class="cite-project"><h3>Project citation</h3>{collection_cite()}</div></section><p class="return-row">{a(pre+'results/#'+c['slug'],'Back to research results')}</p>'''
OLD_EDITORIAL_VERIFY_INTRO='Read the mathematical claim, see exactly what was checked, and replay the supplied computations without relying on search code.'
OLD_EDITORIAL_EVIDENCE='<section class="note-block"><h2>Three kinds of evidence</h2><p>OpenAI Dot runs the research workflow. These labels describe what was checked; they do not imply peer review. A formal proof claim requires a linked proof-kernel artifact and a statement of any external hypotheses.</p><p><strong>Proof audit:</strong> an independent reading checks the argument and its scope. <strong>Exact replay:</strong> a finite script checks the stated certificate; the reduction to that certificate is separate. <strong>Formal proof:</strong> a proof kernel checks a precisely stated theorem. Nothing is marked formal here unless that proof and its build are linked.</p><p>Exploratory computations and unchecked working notes are not certificates. An older item without an attached audit is not marked independently checked by default.</p></section>'
OLD_EDITORIAL_RESEARCH_METHOD='<section id="research-method" class="note-block verify-method"><h2>Research method</h2><ol><li><strong>Source the question.</strong> Start with a published question or a gap between explicitly cited bounds. Record the exact statement, strongest known result with version or date, and what would change if we succeeded. Check the primary literature and neighboring catalogues before presenting something as new; a scoped search is not proof of priority.</li><li><strong>Prefer structural progress.</strong> Keep at most two primary lines active per research pass. Prefer a resolution of a named question, a construction that breaks an established barrier, or a method that treats a whole family. A special case belongs in the main catalogue only if it resolves a recognized case, establishes a sharp obstruction or counterexample, or yields a mechanism with a named general application. Otherwise keep it in working notes. A proof can be rigorous and still have narrow significance.</li><li><strong>Rotate when a line stalls.</strong> For each active line, name a milestone that discriminates between approaches and a stopping condition. If two materially different attempts reach the same obstacle without reusable evidence, park the line with a short handoff and rotate. Reopen it only with a new idea, a useful external result or a concrete counterexample. Keep exploratory attempts and small supporting examples in the working record until they contribute to a sourced question.</li><li><strong>Audit before promotion.</strong> Before promoting a claim, keep novelty and correctness audits separate. Cite the comparison source and version, state what the claim changes and what stays open, and distinguish an independent proof reading from an exact finite replay and from a proof-kernel check. A numerical experiment is never a certificate. An exact computation needs pinned inputs, a runnable checker, expected output and a written reduction explaining why those finite checks prove the stated claim. An older item without an attached audit is not marked independently checked by default. Keep corrections visible in the result history.</li></ol></section>'
def verify_page():
    packaged=[c for c in all_editions if c['archive_link']]
    def row(c,archive=False):
        pre='../'; n=note(pre,c)
        if archive:
            return f'<article class="verify-record"><p class="eyebrow">Verification package</p><h3>{math_a(n,c["title"])}</h3><div class="link-buttons">{action(location(pre,c,"archive_link"),"Download package",True)} {action(location(pre,c,"reader"),"Read HTML")}</div></article>'
        return f'<li>{math_a(n,c["title"])} <span class="verify-links">{a(location(pre,c,"reader"),"HTML proof")}</span></li>'
    return f'''<p class="eyebrow">OpenCombGeo · Research standards</p><h1 class="page-title">Verification</h1><p class="page-intro">{OLD_EDITORIAL_VERIFY_INTRO}</p><nav class="verify-switch" aria-label="Verification sections">{a('#replay','Replay register')} {a('#research-method','Research method')} {a('../library/','Reading library')}</nav>{OLD_EDITORIAL_EVIDENCE}<section id="replay" class="note-block"><h2>Replay and proof audit register</h2><div class="verify-tools"><label for="verify-filter">Show <select id="verify-filter"><option value="all">All evidence</option><option value="packages">Verification packages · {len(packaged)}</option><option value="manuscripts">Manuscripts and proofs · {len(all_editions)}</option></select></label></div></section><section id="packages" class="note-block" data-evidence="packages"><h2>Verification packages</h2><div class="verify-list">{''.join(row(c,True) for c in packaged)}</div></section><section id="manuscripts" class="note-block" data-evidence="manuscripts"><h2>Manuscripts and proofs</h2><ul class="proof-index">{''.join(row(c)for c in all_editions)}</ul></section>{OLD_EDITORIAL_RESEARCH_METHOD}'''
def about_page():
    return '\n<p class="eyebrow">The project</p>\n<h1 class="page-title">About OpenCombGeo</h1>\n<p class="lead">OpenCombGeo is a research project in combinatorial geometry, directed and curated by Alexander Tolmachev. Research runs through OpenAI Dot: it identifies published questions, develops candidate proofs, constructions and reductions, checks arguments, and drafts notes. We use AI to investigate open problems in combinatorial geometry, including diameter partitions, distance graphs, colorings, packings and coverings. Our research also explores connections with metric geometry, coding theory and related fields.</p>\n<div class="link-buttons"><a class="pill primary" href="../results/#catalog">Browse questions</a><a class="pill" href="../library/">Reading library</a></div>\n<section class="note-block"><h2>What belongs here</h2><p>The core topics are diameter partitions in Euclidean and quotient spaces, diameter graphs, and related extremal geometry. Entries distinguish literature questions, extensions of known results, and internal comparisons. They are working research notes, not a peer-reviewed journal.</p></section>\n<section class="note-block"><h2>How to read an entry</h2><ol class="about-guide"><li><strong>Question and motivation.</strong> What is being asked, why it is natural, and where to find the source or closest precedent.</li><li><strong>Answer and scope.</strong> What is proved, whether the statement is exact or partial, and which questions remain open.</li><li><strong>History.</strong> Dated milestones where sources support a date. A manuscript or preprint year is not necessarily the year of discovery; catalogue dates are marked separately.</li><li><strong>Evidence.</strong> On-site proof or technical note, a LaTeX PDF, and code or an exact certificate where available. A checked certificate is not the same as a formal proof or peer review.</li></ol></section>\n<section class="note-block" id="significance"><h2>How significance is rated</h2><p>Significance is a conservative editorial assessment of the scientific importance of a mathematical advance, in the context of the strongest relevant literature. It emphasizes the centrality of the problem, the breadth of the theorem, and the potential of its method to advance other important questions. It is not a measure of proof difficulty, novelty alone, confidence, or verification status.</p><ol><li><strong>Observation.</strong> A modest observation, refinement, or supporting result.</li><li><strong>Specific advance.</strong> A substantive but limited theorem, construction, or improvement for a particular case or family.</li><li><strong>Strong result.</strong> A nontrivial theorem of meaningful scope, substantial progress, or resolution of a specific open problem. Solving a published question does not by itself warrant a higher score.</li><li><strong>Major advance.</strong> A major new method with demonstrated applications beyond its original setting, or a substantial breakthrough on a central, longstanding mathematical problem.</li><li><strong>Exceptional breakthrough.</strong> A rare result that changes the state of a whole research direction, such as resolving a major longstanding conjecture or establishing a genuinely transformative method with broad consequences.</li></ol><p>All levels require independent checks of mathematical correctness and novelty. The current rating can be reassessed as the literature develops; it does not change the manuscript, its date, or its proof. Unresolved questions without a result are unrated.</p></section>\n<section class="note-block" id="ai-usage"><h2>AI usage</h2><p>Each note records how OpenAI Dot contributed. That disclosure describes the research process; it does not imply journal peer review, independent human validation, or formal verification.</p></section>\n<section class="note-block" id="workflow"><p class="eyebrow">From question to proof</p><h2>Research workflow</h2><ol class="workflow-list">\n<li><strong>Find the source.</strong> Pin the statement, comparison and remaining gap. Before claiming novelty, check the primary literature and relevant research indexes. Record the scope and date of that check.</li>\n<li><strong>Develop an argument.</strong> Use computation to explore, then distinguish a theoretical reduction from a finite check.</li>\n<li><strong>Check correctness and novelty separately.</strong> Reconstruct the argument or replay the exact certificate. Compare against the literature independently, including prior claims in a broader or narrower scope. Record the hypotheses, evidence, and what remains open.</li>\n<li><strong>Write and version.</strong> Keep a LaTeX article, a dated result history, and the inputs or proof needed to reproduce the claim. Update the existing problem record rather than giving each refinement a new entry.</li>\n</ol></section><p class="return-row"><a href="../verify/#research-method">Research method and verification records</a></p><section id="citation" class="note-block"><h2>How to cite OpenCombGeo</h2><p class="cite-entry">Alexander Tolmachev. <cite>OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry</cite>. 2026.</p><p>Cite the catalogue when referring to the project. For a mathematical claim, cite the individual note using its own byline, revision date, and theorem or section. Use a commit-pinned source when the exact edition matters. Cite the original problem and any theorem on which the argument depends separately. Prefer a public paper if it supersedes an earlier note.</p><h3>Cite the catalogue</h3><pre class="verify-command"><code id="catalogue-bibtex">@misc{tolmachev-opencombgeo,\n  author = {Tolmachev, Alexander},\n  title  = {{OpenCombGeo}: {AI}-Assisted Mathematical Research in Combinatorial Geometry},\n  year   = {2026},\n  url    = {https://opencombgeo.github.io/}\n}</code></pre><p><a class="pill" href="../citation.bib" download>Download BibTeX</a> <button type="button" class="pill" data-copy-bibtex="catalogue-bibtex" hidden>Copy BibTeX</button></p><p><a href="../citations/">Find the citation for a manuscript</a>.</p><h3>Cite a particular result: example</h3><p>Alexander Tolmachev. <em><a href="../reading/torus-area/">Area at fixed diameter on the square flat torus</a></em>. OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry, <time datetime="2026-12-17">17 December 2026</time>. <a href="https://opencombgeo.github.io/preprints/torus-area.pdf">https://<wbr>opencombgeo.github.io/<wbr>preprints/<wbr>torus-area.pdf</wbr></wbr></wbr></a>.</p><pre class="verify-command"><code id="paper-bibtex">@misc{tolmachev-2026-area-at-fixed-diameter-on-the-square-flat-torus,\n  author = {Tolmachev, Alexander},\n  title  = {{Area at fixed diameter on the square flat torus}},\n  year   = {2026},\n  date   = {2026-12-17},\n  howpublished = {{OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry}},\n  url    = {https://opencombgeo.github.io/preprints/torus-area.pdf}\n}</code></pre><p><a class="pill" href="../citation-paper-example.bib" download>Download BibTeX</a> <button type="button" class="pill" data-copy-bibtex="paper-bibtex" hidden>Copy BibTeX</button></p></section><section id="author" class="note-block" aria-labelledby="author-title">\n<h2 id="author-title">Author</h2>\n<p><strong>Alexander Tolmachev</strong> directs OpenCombGeo and curates its results.</p>\n<p><a href="mailto:opencombgeo@gmail.com">opencombgeo@gmail.com</a></p>\n</section>\n'
PUBLIC_CITATIONS_INTRO='<p class="page-intro">References by manuscript and edition. Cite the specific work for a theorem or construction. For the project itself, use the <a href="../about/#citation">collection citation</a>.</p>'
def citations_page():
    pre='../'
    rows=[]
    for c in all_editions:
        sid=c.get('citation_id',c['slug']);title=c['title'];stamp=edition_time(c);code_id=sid+'-work'
        rows.append(f'<section class="cite-panel" id="{sid}" aria-labelledby="{sid}-title"><h2 id="{sid}-title">{rich(title)}</h2><p class="cite-entry">{e(c["author"])}. <em>{rich(title)}</em>. {e(PROJECT)}, {version_label(c)}{stamp}. {a(BASE+c["pdf"],BASE+c["pdf"] if c.get("edition_date") or "historical_of" in c else "Article PDF")}</p><details class="cite-disclosure cite-work-bib" data-citation-kind="article"><summary>BibTeX</summary><div class="cite-code"><button type="button" class="cite-copy" data-copy-bibtex="{code_id}" hidden>Copy BibTeX</button><pre><code id="{code_id}">{e(bib(c))}</code></pre></div></details><p class="cite-context">{a(note(pre,c)+"#main-result","Result and prior work")}</p></section>')
    return '<p class="eyebrow">References</p><h1 class="page-title">Manuscript citations</h1>'+PUBLIC_CITATIONS_INTRO+'<p>'+a('../preprints/','Browse preprints','pill')+'</p>'+''.join(rows)
for fname,content in {'citation.bib': '@misc{tolmachev-opencombgeo,\n  author = {Tolmachev, Alexander},\n  title  = {{OpenCombGeo}: {AI}-Assisted Mathematical Research in Combinatorial Geometry},\n  year   = {2026},\n  url    = {https://opencombgeo.github.io/}\n}\n', 'citation-paper-example.bib': '@misc{tolmachev-2026-area-at-fixed-diameter-on-the-square-flat-torus,\n  author = {Tolmachev, Alexander},\n  title  = {{Area at fixed diameter on the square flat torus}},\n  year   = {2026},\n  date   = {2026-12-17},\n  howpublished = {{OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry}},\n  url    = {https://opencombgeo.github.io/preprints/torus-area.pdf}\n}\n'}.items():
    within(ROOT/fname).write_text(content,encoding='utf-8')
for route,body in {'':home(),'results':results(),'preprints':themed_catalog(False),'library':themed_catalog(True),'verify':verify_page(),'about':about_page()}.items():
    target=within(ROOT/route/'index.html'); target.parent.mkdir(parents=True,exist_ok=True);target.write_text(layout(route,PAGES[route],body),encoding='utf-8')
for c in cards:
    target=within(ROOT/'notes'/c['slug']/'index.html')
    if changed_notes is not None and c['slug'] not in changed_notes and target.is_file():continue
    target.parent.mkdir(parents=True,exist_ok=True);target.write_text(layout('results',c['title'],result_note(c),c['slug']),encoding='utf-8')
target=within(ROOT/'citations'/'index.html')
target.parent.mkdir(parents=True,exist_ok=True)
target.write_text(layout('citations','Manuscript citations',citations_page()),encoding='utf-8')
within(ROOT/'about.html').write_text('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><link rel="canonical" href="https://opencombgeo.github.io/about/"><meta http-equiv="refresh" content="0;url=./about/#citation"><title>About | OpenCombGeo</title></head><body><p id="citation"><a href="./about/#citation">Citation information</a></p></body></html>',encoding='utf-8')
print(f'Generated six catalogues and {COUNT} result overviews; original manuscript readers were not modified.')
