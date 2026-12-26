from pathlib import Path
import re, subprocess, html as H, json
from lxml import html, etree
p=Path(__file__).resolve().parent
s=(p/'paper.tex').read_text()
slug='paired-geodesic-ball-packing'
title='An exact real-arithmetic algorithm for paired geodesic ball coverings and packings'
project='OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry'
url='https://opencombgeo.github.io/preprints/'+slug+'.pdf'
reftext=s.split(r'\begin{thebibliography}{99}',1)[1].split(r'\end{thebibliography}',1)[0]
refs=re.findall(r'\\bibitem\{([^}]+)\}\s*(.*?)(?=\\bibitem|\Z)',reftext,re.S); refnos={k:i+1 for i,(k,_) in enumerate(refs)}
def convert(src):
 return subprocess.run(['pandoc','-f','latex','-t','html5','--mathml'],input=src,text=True,stdout=subprocess.PIPE,check=True).stdout

def cite(m):
 desc=m.group(1); keys=m.group(2).split(','); return '['+', '.join(r'\href{#ref-'+k.strip()+'}{'+str(refnos[k.strip()])+((', '+desc) if desc else '')+'}' for k in keys)+']'
raw=s.split(r'\end{abstract}',1)[1].split(r'\begin{thebibliography}',1)[0].replace(r'\OCGAIusage',r'\section*{AI Usage}')
raw=re.sub(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}',cite,raw)
source_abstract=s.split(r'\begin{abstract}',1)[1].split(r'\end{abstract}',1)[0]
abstract=convert(source_abstract)
doc=html.fragment_fromstring(convert(raw),create_parent='div')
nums={'thm:main':'1','lem:slice':'1','eq:strict':'1','eq:distance':'2','fig:perturbation':'1'}
for a in doc.xpath('.//a[@data-reference-type]'):
 key=a.get('data-reference'); n=nums[key];a.text='('+n+')' if a.get('data-reference-type')=='eqref' else n
for math in doc.xpath('.//*[local-name()="math"]'):
 ant=math.xpath('.//*[local-name()="annotation"]'); tex=ant[0].text or '' if ant else ''
 label=re.search(r'\\label\{([^}]+)\}',tex)
 if label:
  key=label.group(1);math.set('id',key);ant[0].text=re.sub(r'\\label\{[^}]+\}\s*','',tex)
  marker=etree.Element('span',{'class':'formula-number'});marker.text='('+nums[key]+')';math.addnext(marker)
for e in doc.xpath('.//embed'):
 img=etree.Element('img',src='figure-1.png',alt='Two closed geodesic balls at tangency and a strict separating perturbation');img.tail=e.tail;e.getparent().replace(e,img)
for i,t in enumerate(doc.xpath('./h1')):
 t.tag='h2'
 if t.get('id')!='ai-usage':t.text=f'{i+1}. '+t.text
for i,t in enumerate(doc.xpath('./h2[starts-with(@id,"distance-") or starts-with(@id,"fixed-")]')):
 t.tag='h3';t.text='3.'+str(i+1)+'. '+t.text
# Alternate mobile equations retain exact mathematics and break only at natural separations.
for math in list(doc.xpath('.//*[local-name()="math"][@display="block"]')):
 ant=math.xpath('.//*[local-name()="annotation"]');tex=ant[0].text or '' if ant else ''
 if len(tex)<45: continue
 if r'\qquad' in tex:
  alt=r'\begin{aligned}&'+tex.replace(r'\qquad',r'\\ &')+r'\end{aligned}'
 elif r'\Longrightarrow' in tex:
  alt=r'\begin{aligned}&'+tex.replace(r'\left(',r'\bigl(').replace(r'\right)',r'\bigr)').replace(r'\Longrightarrow',r'\\ &\Longrightarrow',1)+r'\end{aligned}'
 elif 'V(x,a)' in tex:
  alt=r'\begin{aligned}&'+tex.replace(r'\quad |x-a|',r'\\ &|x-a|',1)+r'\end{aligned}'
 else: continue
 tmp=html.fragment_fromstring(convert(r'\['+alt+r'\]'),create_parent='div');ms=tmp.xpath('.//*[local-name()="math"]')
 if len(ms)!=1 or ms[0].xpath('.//*[local-name()="merror"]'):continue
 
 if math.get('id'):
  anchor=etree.Element('span',id=math.get('id')); anchor.set('style','display:block;height:0;scroll-margin-top:.45rem'); math.addprevious(anchor); del math.attrib['id']
 math.set('class','eq-wide');ms[0].set('class','eq-narrow');math.addnext(ms[0])
for div in doc.xpath('.//*[@id="thm:main"]'):
 marker=etree.Element('span',id='main-result');div.addprevious(marker)
body=''.join(html.tostring(e,encoding='unicode',method='html') for e in doc)
reference_html='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(t)+'</li>' for k,t in refs)+'</ol>'
bib='@misc{tolmachev-2026-'+slug+',\n  author = {Tolmachev, Alexander},\n  title = {{'+title+'}},\n  year = {2026},\n  date = {2026-12-21},\n  howpublished = {{'+project+'}},\n  url = {'+url+'}\n}'
css=(p/'reader.css').read_text()
page='<!doctype html>\n<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-21"><title>'+H.escape(title)+'</title><style>'+css+'</style></head><body><header><nav><a href="../../results/">All results</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main result</a><a href="#citation">How to cite</a></nav><h1 class="title">'+H.escape(title)+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">21 December 2026</p><div class="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><main class="article-reader-body">'+body+reference_html+'<section id="citation" class="cite-panel"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(title)+'</em>. '+project+', 21 December 2026. <a href="'+url+'">'+url+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+H.escape(bib)+'</pre></details><h3>Project citation</h3><a href="../../about/#citation">Citation information</a></section></main></body></html>'
(p/'index.html').write_text(page)
