from pathlib import Path
import re, subprocess, html as H, json
from lxml import html, etree
p = Path(__file__).resolve().parent
s = (p/'paper.tex').read_text()
card=json.loads((p/'card.json').read_text())
slug='rational-orthogonality-six'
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
nums={'thm:main':'1','lem:double':'1','lem:weight':'2','fig:centers':'1','eq:lower':'1','eq:pair':'2','eq:center':'3','tab:colors':'1'}
for m in doc.xpath('.//*[local-name()="math"][@display="block"]'):
 ann=m.xpath('.//*[local-name()="annotation"]')
 labels=re.findall(r'\\label\{([^}]+)\}',ann[0].text or '') if ann else []
 if labels:
  mark=labels[0]; old=m.getparent(); holder=etree.Element('span',id=mark,attrib={'class':'numbered'}); tail=m.tail;m.tail=None;old.replace(m,holder);holder.append(m);holder.tail=tail;tag=etree.SubElement(holder,'span',attrib={'class':'equation-tag'});tag.text='('+nums[mark]+')'
for a in doc.xpath('.//a[@data-reference-type]'):
 key=a.get('data-reference'); n=nums[key];a.text='('+n+')' if a.get('data-reference-type')=='eqref' else n
for e in doc.xpath('.//embed'):
 img=etree.Element('img',src='figure-1.png',alt='Two equality patterns for double omitted pairs: a pair of centers meeting nine pairs without an axis, or seven pairs with one axis');img.tail=e.tail;e.getparent().replace(e,img)
for e in doc.xpath('.//img'):
 e.set('src','figure-1.png'); e.set('alt','Two equality patterns for double omitted pairs: a pair of centers meeting nine pairs without an axis, or seven pairs with one axis')
 e.attrib.pop('style',None)
sec=0
sub=0
for t in list(doc):
 if t.tag=='h1':
  t.tag='h2'
  if t.get('id')!='ai-usage':
   sec+=1;sub=0;t.text=f'{sec}. '+(t.text or '')
 elif t.tag=='h2':
  t.tag='h3';sub+=1;t.text=f'{sec}.{sub}. '+(t.text or '')
for el in doc.xpath('.//*[@id="thm:main"]'):
 marker=etree.Element('span',id='main-result');el.addprevious(marker)
for f in doc.xpath('.//figure'):
 if not doc.xpath('.//*[@id="fig:centers"]'):f.set('id','fig:centers')
for c in doc.xpath('.//figure/figcaption'):
 c.text='Figure 1. '+(c.text or '')
for c in doc.xpath('.//*[@id="tab:colors"]//caption'):
 c.text='Table 1. '+(c.text or '')
for cell in doc.xpath('.//*[@id="tab:colors"]//thead/tr/th[position()>1]'):
 m=cell.xpath('.//*[local-name()="math"]')[0]
 ann=m.xpath('.//*[local-name()="annotation"]')[0].text
 assert len(ann)==3 and set(ann)<=set('+-')
 cell.remove(m)
 cell.text=ann.replace('-','−')
body=''.join(html.tostring(e,encoding='unicode',method='html') for e in doc)
reference_html='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(t)+'</li>' for k,t in refs)+'</ol>'
bib='@misc{tolmachev-2026-'+slug+',\n  author = {Tolmachev, Alexander},\n  title = {{'+title+'}},\n  year = {2026},\n  date = {2026-12-25},\n  howpublished = {{'+project+'}},\n  url = {'+url+'}\n}'
css=(p/'reader.css').read_text()
page='<!doctype html>\n<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-25"><title>'+H.escape(title)+'</title><style>'+css+'</style></head><body><header><nav><a href="../../results/">All results</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main result</a><a href="#citation">How to cite</a></nav><h1 class="title">'+H.escape(title)+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">25 December 2026</p><div class="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><main class="article-reader-body">'+body+reference_html+'<section id="citation" class="cite-panel"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(title)+'</em>. '+project+', 25 December 2026. <a href="'+url+'">'+url+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+H.escape(bib)+'</pre></details><h3>Project citation</h3><a href="../../about/#citation">Citation information</a></section></main></body></html>'
(p/'index.html').write_text(page)
