from pathlib import Path
import re, subprocess, html as H, json
from lxml import html, etree
p = Path(__file__).resolve().parent
s = (p/'paper.tex').read_text()
card=json.loads((p/'card.json').read_text())
slug=card['slug']
title=card['title']
project='OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry'
url='https://opencombgeo.github.io/preprints/'+slug+'.pdf'
reftext=s.split(r'\begin{thebibliography}{9}',1)[1].split(r'\end{thebibliography}',1)[0]
refs=re.findall(r'\\bibitem\{([^}]+)\}\s*(.*?)(?=\\bibitem|\Z)',reftext,re.S)
refnos={k:i+1 for i,(k,_) in enumerate(refs)}
def convert(src):
 return subprocess.run(['pandoc','-f','latex','-t','html5','--mathml'],input=src,text=True,stdout=subprocess.PIPE,check=True).stdout
def cite(m):
 desc=m.group(1); keys=m.group(2).split(',')
 return '['+', '.join(r'\href{#ref-'+k.strip()+'}{'+str(refnos[k.strip()])+((', '+desc) if desc else '')+'}' for k in keys)+']'
raw=s.split(r'\end{abstract}',1)[1].split(r'\begin{thebibliography}',1)[0].replace(r'\OCGAIusage',r'\section*{AI Usage}')
raw=raw.replace(r'\newpage','').replace(r'\hfill$\square$',r'$\square$')

# Wrap long displays as equivalent gathered rows for narrow readers.
def wrap_display(m):
 content=m.group(1).strip()
 if r"\qquad" in content:
  content=content.replace(r"\qquad",r"\\")
 elif content.startswith(r'-\frac{t+T}'):
  content=content.replace(' =',r'\\ =',1)
 elif content.startswith('z_x='):
  content=content.replace(' =',r"\\ =",1)
 elif content.startswith(r"\{z_i"):
  content=content.replace(r",\quad",r",\\")
 else:
  return m.group(0)
 return r"\[\begin{gathered}"+content+r"\end{gathered}\]"
raw=re.sub(r'\\\[(.*?)\\\]',wrap_display,raw,flags=re.S)

# Preserve numbered environments while placing the two long formulas on
# separate rows, as permitted by the reader's narrower measure.
def wrap_numbered(m):
 label=m.group(1)
 body=m.group(2).strip()
 if label=='eq:labels':
  body=body.replace(r'\qquad',r'\\')
 elif label=='eq:main':
  body=body.replace(r'\le f_',r'\\\le f_',1)
 elif label=='eq:expansion':
  # Keep the ordered pair in one row (it fits at the reader's math size).
  return m.group(0)
 else:
  return m.group(0)
 return r'\begin{equation}\label{'+label+r'}\begin{gathered}'+body+r'\end{gathered}\end{equation}'
raw=re.sub(r'\\begin\{equation\}\\label\{([^}]+)\}(.*?)\\end\{equation\}',wrap_numbered,raw,flags=re.S)

raw=re.sub(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}',cite,raw)
defs=s[s.index(r'\newtheorem'):s.index(r'\title')]
abstract=convert(defs+s.split(r'\begin{abstract}',1)[1].split(r'\end{abstract}',1)[0])
doc=html.fragment_fromstring(convert(defs+raw),create_parent='div')
nums={k:v for k,v in re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}',(p/'paper.aux').read_text())}
for m in doc.xpath('.//*[local-name()="math"][@display="block"]'):
 ann=m.xpath('.//*[local-name()="annotation"]')
 labels=re.findall(r'\\label\{([^}]+)\}',ann[0].text or '') if ann else []
 if labels:
  mark=labels[0]; old=m.getparent(); holder=etree.Element('span',id=mark,attrib={'class':'numbered'}); tail=m.tail;m.tail=None;old.replace(m,holder);holder.append(m);holder.tail=tail;tag=etree.SubElement(holder,'span',attrib={'class':'equation-tag'});tag.text='('+nums[mark]+')'

for a in doc.xpath('.//a[@data-reference-type]'):
 key=a.get('data-reference'); n=nums[key];a.text='('+n+')' if a.get('data-reference-type')=='eqref' else n
for e in doc.xpath('.//embed'):
 img=etree.Element('img',src='figure-1.png',alt='Strict concave model chain of seven labels and nineteen constructive bipartite unit edges');img.tail=e.tail;e.getparent().replace(e,img)
for e in doc.xpath('.//img'):
 e.set('src','figure-1.png'); e.set('alt','Strict concave model chain of seven labels and nineteen constructive bipartite unit edges')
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
 if not doc.xpath('.//*[@id="fig:step"]'):f.set('id','fig:step')
 for cap in f.xpath('./figcaption'):
  cap.text='Figure 1. '+(cap.text or '')
body=''.join(html.tostring(e,encoding='unicode',method='html') for e in doc)
reference_html='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(defs+t)+'</li>' for k,t in refs)+'</ol>'
bib='@misc{tolmachev-2026-'+slug+',\n  author = {Tolmachev, Alexander},\n  title = {{'+title+'}},\n  year = {2026},\n  date = {2026-12-27},\n  howpublished = {{'+project+'}},\n  url = {'+url+'}\n}'
collect='@misc{opencombgeo,\n  title = {{'+project+'}},\n  editor = {Tolmachev, Alexander},\n  year = {2026},\n  url = {https://opencombgeo.github.io/}\n}'
css=(p/'reader.css').read_text()
page='<!doctype html>\n<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-27"><title>'+H.escape(title)+'</title><style>'+css+'</style><link rel="stylesheet" href="../../assets/math-typography.css"><script src="../../assets/math-reading.js" defer></script></head><body class="article-reader"><main id="content"><header id="reading"><nav aria-label="Article sections"><a href="../../notes/'+slug+'/">Result overview</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main result</a><a href="#citation">How to cite</a></nav><h1 class="title">'+H.escape(title)+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">27 December 2026</p><div class="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><div class="article-reader-body reading-body">'+body+reference_html+'<section id="citation" class="cite-panel"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(title)+'</em>. '+project+', 27 December 2026. <a href="'+url+'">'+url+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+H.escape(bib)+'</pre></details><h3>Project citation</h3><p class="cite-entry">Alexander Tolmachev, ed. <em>'+project+'</em>. <a href="https://opencombgeo.github.io/">https://opencombgeo.github.io/</a></p><details class="cite-disclosure"><summary>Collection BibTeX</summary><pre>'+H.escape(collect)+'</pre></details></section></div></main></body></html>'
(p/'index.html').write_text(page)

(p/'citation.bib').write_text(bib+'\n')
