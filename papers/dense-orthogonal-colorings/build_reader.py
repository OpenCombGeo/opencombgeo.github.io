"""Generate the MathML reading edition from the LaTeX source."""
from pathlib import Path
import re, subprocess, html as H, json
from lxml import html, etree

p=Path(__file__).resolve().parent
s=(p/'paper.tex').read_text()
card=json.loads((p/'card.json').read_text())
slug='dense-orthogonal-colorings'
title=card['title']
project='OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry'
url='https://opencombgeo.github.io/preprints/'+slug+'.pdf'
reftext=s.split(r'\begin{thebibliography}{99}',1)[1].split(r'\end{thebibliography}',1)[0]
refs=re.findall(r'\\bibitem\{([^}]+)\}\s*(.*?)(?=\\bibitem|\Z)',reftext,re.S)
refnos={k:i+1 for i,(k,_) in enumerate(refs)}
nums={'thm:main':'1','lem:meridian':'2','lem:compactness':'3','lem:delete':'4','lem:arc':'5','fig:arcs':'1'}

def convert(src):
    return subprocess.run(['pandoc','-f','latex','-t','html5','--mathml'],
          input=src,text=True,stdout=subprocess.PIPE,check=True).stdout

def cite(m):
    desc=m.group(1)
    keys=m.group(2).split(',')
    return '['+', '.join(r'\href{#ref-'+k.strip()+'}{'+str(refnos[k.strip()])+((', '+desc) if desc else '')+'}' for k in keys)+']'

raw=s.split(r'\end{abstract}',1)[1].split(r'\begin{thebibliography}',1)[0]
raw=raw.replace(r'\OCGAIusage',r'\section*{AI Usage}')
raw=re.sub(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}',cite,raw)
# Pandoc needs the theorem definitions in the preamble.
prefix=r'\newtheorem{theorem}{Theorem}'+'\n'+r'\newtheorem{lemma}[theorem]{Lemma}'+'\n'
abstract=convert(s.split(r'\begin{abstract}',1)[1].split(r'\end{abstract}',1)[0])
doc=html.fragment_fromstring(convert(prefix+raw),create_parent='div')
for e in doc.xpath('.//a[@data-reference-type]'):
    key=e.get('data-reference')
    e.set('href','#'+key)
    e.text=nums[key]
for e in doc.xpath('.//embed'):
    img=etree.Element('img',src='figure-1.png',
       alt='Two intersecting polar circles and short corresponding arcs of the fifth color')
    img.tail=e.tail
    e.getparent().replace(e,img)
for e in doc.xpath('.//img'):
    e.set('src','figure-1.png')
    if 'style' in e.attrib:del e.attrib['style']
for i,t in enumerate(doc.xpath('./h1')):
    t.tag='h2'
    if t.get('id')!='ai-usage':
        t.text=f'{i+1}. '+t.text
for div in doc.xpath('.//*[@id="thm:main"]'):
    div.addprevious(etree.Element('span',id='main-result'))
body=''.join(html.tostring(e,encoding='unicode',method='html') for e in doc)
reference_html='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(t)+'</li>' for k,t in refs)+'</ol>'
bib=(p/'citation.bib').read_text().strip()
css=(p/'reader.css').read_text()
page='<!doctype html>\n<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-25"><title>'+H.escape(title)+'</title><style>'+css+'</style></head><body><header><nav><a href="../../results/">All results</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main result</a><a href="#citation">How to cite</a></nav><h1 class="title">'+H.escape(title)+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">25 December 2026</p><div class="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><main class="article-reader-body">'+body+reference_html+'<section id="citation" class="cite-panel"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(title)+'</em>. '+project+', <time datetime="2026-12-25">25 December 2026</time>. <a href="'+url+'">'+url+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+H.escape(bib)+'</pre></details><h3>Project citation</h3><a href="../../about/#citation">Citation information</a></section></main></body></html>'
out=p.parent.parent/'reading'/slug/'index.html'
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text(page)
