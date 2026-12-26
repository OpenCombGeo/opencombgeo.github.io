from pathlib import Path
import re, subprocess, html as H, json
from lxml import html, etree
p = Path(__file__).resolve().parent
s = (p/'paper.tex').read_text()
card=json.loads((p/'card.json').read_text())
slug='crosspolytope-entropy'
title=card['title']
project='OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry'
url='https://opencombgeo.github.io/preprints/'+slug+'.pdf'
reftext=s.split(r'\begin{thebibliography}{99}',1)[1].split(r'\end{thebibliography}',1)[0]
refs=re.findall(r'\\bibitem\{([^}]+)\}\s*(.*?)(?=\\bibitem|\Z)',reftext,re.S)
refnos={k:i+1 for i,(k,_) in enumerate(refs)}
def convert(src):
 return subprocess.run(['pandoc','-f','latex','-t','html5','--mathml'],input=src,text=True,stdout=subprocess.PIPE,check=True).stdout
def cite(m):
 desc=m.group(1); keys=m.group(2).split(',')
 return '['+', '.join(r'\href{#ref-'+k.strip()+'}{'+str(refnos[k.strip()])+((', '+desc) if desc else '')+'}' for k in keys)+']'
raw=s.split(r'\end{abstract}',1)[1].split(r'\begin{thebibliography}',1)[0].replace(r'\OCGAIusage',r'\section*{AI Usage}')
raw=re.sub(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}',cite,raw)
defs=s[s.index(r'\newtheorem'):s.index(r'\title')]
abstract=convert(s.split(r'\begin{abstract}',1)[1].split(r'\end{abstract}',1)[0])
doc=html.fragment_fromstring(convert(defs+raw),create_parent='div')
nums={'thm:main':'1','cor:radius':'1','lem:moments':'1','fig:rates':'1','eq:identity':'1','eq:core':'2','eq:tail':'3'}
for a in doc.xpath('.//a[@data-reference-type]'):
 key=a.get('data-reference'); n=nums[key];a.text='('+n+')' if a.get('data-reference-type')=='eqref' else n
# Pandoc's MathML writer retains equation labels in annotation but does not
# create HTML IDs. Attach the exact TeX label to the enclosing equation.
for eq in doc.xpath('.//math[@display="block"]'):
 ann=eq.xpath('.//annotation/text()')
 if ann:
  label=re.search(r'\\label\{([^}]+)\}',ann[0])
  if label:
   key=label.group(1)
   eq.set('id',key)
   oldtail=eq.tail;eq.tail=None
   number=etree.Element('span',attrib={'class':'equation-tag'});number.text='('+nums[key]+')'
   wrapper=etree.Element('span',attrib={'class':'numbered'})
   parent=eq.getparent();parent.replace(eq,wrapper);wrapper.append(eq);wrapper.append(number);wrapper.tail=oldtail
for e in doc.xpath('.//embed'):
 img=etree.Element('img',src='figure-1.png',alt='The exact limiting logarithmic covering rate and three successive asymptotic upper bounds on the covering radius.');img.tail=e.tail;e.getparent().replace(e,img)
for e in doc.xpath('.//img'):
 e.set('src','figure-1.png'); e.set('alt','The exact limiting logarithmic covering rate and three successive asymptotic upper bounds on the covering radius.')
 e.attrib.pop('style',None)
 e.attrib.pop('width',None)
 e.attrib.pop('height',None)
for i,t in enumerate(doc.xpath('./h1')):
 t.tag='h2'
 if t.get('id')!='ai-usage':t.text=f'{i+1}. '+t.text
for el in doc.xpath('.//*[@id="thm:main"]'):
 marker=etree.Element('span',id='main-result');el.addprevious(marker)
for f in doc.xpath('.//figure'):
 if not doc.xpath('.//*[@id="fig:rates"]'):f.set('id','fig:rates')
body=''.join(html.tostring(e,encoding='unicode',method='html') for e in doc)
reference_html='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(t)+'</li>' for k,t in refs)+'</ol>'
bib='@misc{tolmachev-2026-'+slug+',\n  author = {Tolmachev, Alexander},\n  title = {{'+title+'}},\n  year = {2026},\n  date = {2026-12-25},\n  howpublished = {{'+project+'}},\n  url = {'+url+'}\n}'
css=(p/'reader.css').read_text()
history='<section id="history" class="history"><h2>History of the problem</h2><ol>'+''.join('<li><time>'+str(h['year'])+'</time><span><a href="'+H.escape(h['url'],quote=True)+'">'+H.escape(h['description'])+'</a></span></li>' for h in card['prior_work'])+'</ol></section>'
collection='@misc{opencombgeo,\n  author = {Tolmachev, Alexander},\n  title = {{'+project+'}},\n  year = {2026},\n  url = {https://opencombgeo.github.io/}\n}'

page='<!doctype html>\n<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-25"><title>'+H.escape(title)+'</title><style>'+css+'</style></head><body><header><nav><a href="../../results/">All results</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main result</a><a href="#citation">How to cite</a></nav><h1 class="title">'+H.escape(title)+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">25 December 2026</p><div class="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><main class="article-reader-body">'+body+reference_html+history+'<section id="citation" class="cite-panel"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(title)+'</em>. '+project+', 25 December 2026. <a href="'+url+'">'+url+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+H.escape(bib)+'</pre></details><h3>Project citation</h3><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(project)+'</em>. <a href="https://opencombgeo.github.io/">OpenCombGeo</a>.</p><details class="cite-disclosure"><summary>Collection BibTeX</summary><pre>'+H.escape(collection)+'</pre></details></section></main></body></html>'
(p/'index.html').write_text(page)
(p/'citation.bib').write_text(bib+'\n')
