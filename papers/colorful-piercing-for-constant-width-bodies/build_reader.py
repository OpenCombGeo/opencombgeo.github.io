from pathlib import Path
import re, subprocess, html as H, json
from lxml import html, etree
p = Path(__file__).resolve().parent
s = (p/'paper.tex').read_text()
card=json.loads((p/'card.json').read_text())
slug=card['slug']
title=card['title']
bib_title=title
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
abstract=convert(defs+s.split(r'\begin{abstract}',1)[1].split(r'\end{abstract}',1)[0])
doc=html.fragment_fromstring(convert(defs+raw),create_parent='div')
nums={k:v for k,v in re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}',(p/'paper.aux').read_text())}
for m in doc.xpath('.//*[local-name()="math"][@display="block"]'):
 ann=m.xpath('.//*[local-name()="annotation"]')
 labels=re.findall(r'\\label\{([^}]+)\}',ann[0].text or '') if ann else []
 if labels:
  mark=labels[0]; old=m.getparent(); holder=etree.Element('span',id=mark,attrib={'class':'numbered'}); tail=m.tail;m.tail=None;old.replace(m,holder);holder.append(m);holder.tail=tail;tag=etree.SubElement(holder,'span',attrib={'class':'equation-tag'});tag.text='('+nums[mark]+')'

for div in doc.xpath('.//div[@id]'):
 key=div.get('id'); bold=div.xpath('./p[1]/strong[1]')
 if key in nums and bold and any(k in div.get('class','').split() for k in ('theorem','proposition','lemma','corollary')):
  b=bold[0]; b.text=re.sub(r'\d+(?:\.\d+)*$',nums[key],b.text or '')
for a in doc.xpath('.//a[@data-reference-type]'):
 key=a.get('data-reference'); n=nums[key];a.text='('+n+')' if a.get('data-reference-type')=='eqref' else n
sec=0
sub=0
for t in list(doc):
 if t.tag=='h1':
  t.tag='h2'
  if t.get('id')!='ai-usage':
   sec+=1;sub=0;t.text=f'{sec}. '+(t.text or '')
 elif t.tag=='h2':
  t.tag='h3';sub+=1;t.text=f'{sec}.{sub}. '+(t.text or '')
for fig in doc.xpath('.//figure'):
 key=fig.get('id'); embed=fig.find('embed')
 if embed is not None and embed.get('src')=='figure-1.pdf':
  im=etree.Element('img',src='figure-1.png',alt='Three covering constructions: a hexagon split into three pentagons, a lens split into three horizontal slices, and a translated pentagon in a Reuleaux triangle.')
  fig.replace(embed,im)
 cap=fig.find('figcaption')
 if cap is not None and key in nums:
  cap.text='Figure '+nums[key]+'. '+(cap.text or '')
for t in doc.xpath('.//table'):
 cap=t.find('caption')
 key=t.getparent().get('id')
 if cap is not None and key in nums:
  cap.text='Table '+nums[key]+'. '+(cap.text or '')
# Display the two compact printed panels in one five-column, mobile-friendly
# table. Move each source header/cell and retain the original table anchor.
for tab in doc.xpath('.//div[@id="tab:windows"]/table'):
 rows=tab.xpath('./thead/tr | ./tbody/tr'); heads=list(rows[0]); data=[list(r) for r in rows[1:]]
 assert len(heads)==10 and all(len(r)==10 for r in data)
 for old in tab.xpath('./thead|./tbody|./colgroup'):tab.remove(old)
 for half in (0,5):
  ss=etree.SubElement(tab,'tbody');hh=etree.SubElement(ss,'tr')
  for h in heads[half:half+5]: hh.append(h)
  for cells in data:
   part=cells[half:half+5]
   if not (part[0].text_content() or '').strip():continue
   rr=etree.SubElement(ss,'tr')
   for v in part:rr.append(v)
if not doc.xpath('.//*[@id="main-result"]'):
 anchor=etree.Element('span',id='main-result');doc.xpath('.//*[@id="thm:main"]')[0].addprevious(anchor)
body=''.join(html.tostring(e,encoding='unicode',method='html') for e in doc)
reference_html='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(defs+t)+'</li>' for k,t in refs)+'</ol>'
bib='@misc{tolmachev-2026-'+slug+',\n  author = {Tolmachev, Alexander},\n  title = {{'+bib_title+'}},\n  year = {2026},\n  date = {2026-12-27},\n  howpublished = {{'+project+'}},\n  url = {'+url+'}\n}'
collect='@misc{opencombgeo,\n  title = {{'+project+'}},\n  editor = {Tolmachev, Alexander},\n  year = {2026},\n  url = {https://opencombgeo.github.io/}\n}'
css=(p/'reader.css').read_text()
page='<!doctype html>\n<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-27"><title>'+H.escape(title)+'</title><style>'+css+'</style><link rel="stylesheet" href="../../assets/math-typography.css"><script src="../../assets/math-reading.js" defer></script></head><body class="article-reader"><main id="content"><header id="reading"><nav aria-label="Article sections"><a href="../../notes/'+slug+'/">Result overview</a><a href="../../results/">All results</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main results</a><a href="#citation">How to cite</a></nav><h1 class="title">'+H.escape(title)+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">27 December 2026</p><div class="abstract" id="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><div class="article-reader-body reading-body">'+body+reference_html+'<section id="citation" class="cite-panel"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(title)+'</em>. '+project+', 27 December 2026. <a href="'+url+'">'+url+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+H.escape(bib)+'</pre></details><h3>Project citation</h3><p class="cite-entry">Alexander Tolmachev, ed. <em>'+project+'</em>. <a href="https://opencombgeo.github.io/">https://opencombgeo.github.io/</a></p><details class="cite-disclosure"><summary>Collection BibTeX</summary><pre>'+H.escape(collect)+'</pre></details></section></div></main></body></html>'
(p/'index.html').write_text(page)

(p/'citation.bib').write_text(bib+'\n')
