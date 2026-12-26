"""Generate the MathML reading edition from the LaTeX source."""
from pathlib import Path
import re, subprocess, html as H, json
from lxml import html, etree
p=Path(__file__).resolve().parent
s=(p/'paper.tex').read_text()
c=json.loads((p/'card.json').read_text())
slug='tree-exact-distance-list-coloring'
title=c['title']
project='OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry'
url='https://opencombgeo.github.io/preprints/'+slug+'.pdf'
reftext=s.split(r'\begin{thebibliography}{99}',1)[1].split(r'\end{thebibliography}',1)[0]
refs=re.findall(r'\\bibitem\{([^}]+)\}\s*(.*?)(?=\\bibitem|\Z)',reftext,re.S)
refnos={k:i+1 for i,(k,_) in enumerate(refs)}
def convert(src):
    src=re.sub(r'\\diam\b',r'\\operatorname{diam}',src)
    src=re.sub(r'\\Needspace\{[^}]+\}', '', src)
    result=subprocess.run(['pandoc','-f','latex','-t','html5','--mathml'],input=src,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
    if 'Could not convert TeX math' in result.stderr: raise RuntimeError(result.stderr)
    return result.stdout
def cite(m):
    desc=m.group(1); keys=m.group(2).split(',')
    return '['+', '.join(r'\href{#ref-'+k.strip()+'}{'+str(refnos[k.strip()])+((', '+desc) if desc else '')+'}' for k in keys)+']'
raw=s.split(r'\end{abstract}',1)[1].split(r'\begin{thebibliography}',1)[0].replace(r'\OCGAIusage',r'\section*{AI Usage}')
raw=re.sub(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}',cite,raw)
abstract=convert(s.split(r'\begin{abstract}',1)[1].split(r'\end{abstract}',1)[0])
doc=html.fragment_fromstring(convert(raw),create_parent='div')
nums={'thm:main':'1','lem:local':'2','lem:blowup':'3','lem:weight':'4','fig:marks':'1','fig:twins':'2','eq:even':'1','eq:clique':'2','eq:kappa':'3','eq:second':'4'}
for a in doc.xpath('.//a[@data-reference-type]'):
    n=nums[a.get('data-reference')]
    a.text=('('+n+')') if a.get('data-reference','').startswith('eq:') else n
for e in doc.xpath('.//div[@class="theorem" or @class="lemma" or @class="corollary"]'):
    marker=e.xpath('.//span[@id]')[0]
    name=e.get('class').capitalize()+' '+nums[marker.get('id')]+'.'
    bold=etree.Element('strong'); bold.text=name+' '
    marker.addnext(bold);bold.tail=marker.tail;marker.tail=None
    if marker.get('id')=='thm:main':
        e.addprevious(etree.Element('span',id='main-result'))
for m in doc.xpath('.//math[@display="block"]'):
    a=m.xpath('.//annotation[@encoding="application/x-tex"]')
    if not a: continue
    match=re.search(r'\\label\{(eq:[^}]+)\}',a[0].text or '')
    if match:
        ident=match.group(1)
        m.set('id',ident)
        a[0].text=(a[0].text or '').replace(match.group(0),'').strip()
        tag=etree.Element('span',{'class':'formula-number'})
        tag.text='('+nums[ident]+')'
        tag.tail=m.tail;m.tail=None;m.addnext(tag)
for e in doc.xpath('.//embed'):
    profile=e.get('src')=='figure-1.pdf'
    img=etree.Element('img',src='figure-1.png' if profile else 'figure-2.png',
                      alt='Two vertices whose rays toward an end meet before their nearest mark' if profile else 'Subdivided tree, parent-edge midpoints and two private branches with replacement vertices' )
    img.tail=e.tail;e.getparent().replace(e,img)
for fig in doc.xpath('.//figure'):
    cap=fig.find('figcaption')
    cap.text='Figure '+nums[fig.get('id')]+'. '+(cap.text or '')
sec=0;sub=0
for h in doc.xpath('./h1|./h2'):
    if h.tag=='h1':
        h.tag='h2'
        if h.get('id')!='ai-usage':
            sec+=1;sub=0;h.text=f'{sec}. '+h.text
    else:
        sub+=1;h.tag='h3';h.text=f'{sec}.{sub}. '+h.text
body=''.join(html.tostring(e,encoding='unicode',method='html') for e in doc)
reference_html='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(t)+'</li>' for k,t in refs)+'</ol>'
history='<details id="history" class="history"><summary>History</summary>'+''.join('<div class="history-row"><strong>'+str(h['year'])+'</strong><div>'+H.escape(h['description'].rstrip('.'))+' <a href="'+H.escape(h['url'])+'">Source</a></div></div>' for h in sorted(c['prior_work'],key=lambda x:x['year']))+'</details>'
bib='@misc{tolmachev-2026-'+slug+',\n  author = {Tolmachev, Alexander},\n  title = {{'+title+'}},\n  year = {2026},\n  date = {2026-12-25},\n  howpublished = {{'+project+'}},\n  url = {'+url+'}\n}'
collection='@misc{tolmachev-2026-opencombgeo,\n  author = {Tolmachev, Alexander},\n  title = {{'+project+'}},\n  year = {2026},\n  url = {https://opencombgeo.github.io/}\n}'
css=(p/'reader.css').read_text()
page='<!doctype html>\n<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-25"><title>'+H.escape(title)+'</title><style>'+css+'</style></head><body><header><nav><a href="../../results/">All results</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main result</a><a href="#history">History</a><a href="#citation">How to cite</a></nav><h1 class="title">'+H.escape(title)+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">25 December 2026</p><div class="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><main class="article-reader-body">'+history+body+reference_html+'<section id="citation" class="cite-panel"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(title)+'</em>. '+project+', 25 December 2026. <a href="'+url+'">'+url+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+H.escape(bib)+'</pre></details><h3>Project citation</h3><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(project)+'</em>, 2026. <a href="https://opencombgeo.github.io/">https://opencombgeo.github.io/</a></p><details class="cite-disclosure"><summary>Collection BibTeX</summary><pre>'+H.escape(collection)+'</pre></details></section></main></body></html>'
(p/'index.html').write_text(page)
