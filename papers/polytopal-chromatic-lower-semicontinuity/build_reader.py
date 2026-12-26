from pathlib import Path
import re, subprocess, html as H, json
from lxml import html, etree
p = Path(__file__).resolve().parent
s = (p/'paper.tex').read_text()
card=json.loads((p/'card.json').read_text())
slug='polytopal-chromatic-lower-semicontinuity'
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
nums={'thm:main': '1', 'eq:liminf': '1', 'thm:quant': '2', 'eq:quant': '2', 'eq:indicator': '3', 'eq:zero': '4', 'lem:projection': '1', 'eq:facet': '5', 'eq:facetavg': '6', 'lem:fourier': '2', 'eq:normal': '7', 'eq:projection-density': '8', 'eq:average': '9', 'prop:transfer': '1', 'lem:rate': '3', 'eq:lowfreq': '10', 'fig:chains': '1'}
for m in doc.xpath('.//*[local-name()="math"][@display="block"]'):
 ann=m.xpath('.//*[local-name()="annotation"]')
 labels=re.findall(r'\\label\{([^}]+)\}',ann[0].text or '') if ann else []
 if labels:
  mark=labels[0]; old=m.getparent(); holder=etree.Element('span',id=mark,attrib={'class':'numbered'}); tail=m.tail;m.tail=None;old.replace(m,holder);holder.append(m);holder.tail=tail;tag=etree.SubElement(holder,'span',attrib={'class':'equation-tag'});tag.text='('+nums[mark]+')'

# At narrow phone widths, reflow genuinely long display formulae at relation
# signs. Each variant is mathematically identical to its wide original.
narrow = {
 3: r"f_i\geq0,\qquad \sum_i f_i=1,\\ \sum_i\|f_i\|_2^2=1.",
 5: r"\|w_\delta-w_0\|^2\\ \leq\|w_0\|^2-\|w_\delta\|^2\longrightarrow0.",
 8: r"Q_jQ_l=Q_c\quad(j\ne l),\\Q_jQ_c=Q_c.",
 10: r"0=\langle f_i,U_zQ_j f_i\rangle\\=\langle Q_j f_i,U_zQ_j f_i\rangle.",
 11: r"\langle F_i,U_z F_i\rangle\\=-\langle g_{ij},U_zg_{ij}\rangle\\\leq\|g_{ij}\|^2.",
 14: r"\int_{\partial P}\sum_i\rho_i(z)\,d\mu_P(z)\\\leq\sum_{i,j}a_j\|g_{ij}\|^2\leq a(P).",
 15: r"a(P)\longrightarrow0,\\\|\widehat\mu_P-\widehat\sigma_d\|_\infty\longrightarrow0.",
 16: r"\|x-n\|^2\leq4\varepsilon+\varepsilon^2,\\\|x-n\|\leq3\sqrt{\varepsilon}.",
 18: r"R_-(t)=\sqrt{(1-\varepsilon)^2-t^2},\\R_+(t)=\sqrt{(1+\varepsilon)^2-t^2}.",
 19: r"s_{d-2} R_-(t)^{d-2}\\\leq\mathcal H^{d-2}(\partial P_{e,t})\\\leq s_{d-2}R_+(t)^{d-2}.",
 22: r"\sup_{\|e\|=1}\|\pi_{e*}\mu_P-\pi_{e*}\sigma_d\|_{\mathrm{TV}}\\\longrightarrow0.",
 23: r"\int_{S^{d-1}}\sum_i\rho_i(z)\,d\sigma_d(z)\\\leq a(P)+\|\widehat\mu_P-\widehat\sigma_d\|_\infty.",
 25: r"\sum_i\langle U_{Rx_v}F_i,U_{Rx_w}F_i\rangle\\=\sum_i\rho_i(R(x_w-x_v)).",
 26: r"\|\widehat\mu_P-\widehat\sigma_2\|_\infty\leq22\varepsilon^{1/3},\\a(P)\leq3\sqrt{\varepsilon}.",
 27: r"1-\varepsilon\leq q(\theta)\\\leq\frac{(1+\varepsilon)^2}{1-\varepsilon}\leq1+4\varepsilon.",
 29: r"\left|\sum_j\frac{e^{\mathrm i\phi(s_j)}-e^{\mathrm i\phi(s_{j-1})}}{\mathrm i b_j}\right|\\\leq\frac{2}{b\eta}+\operatorname{TV}(1/b_j)\\\leq\frac{4}{b\eta}.",
 30: r"|\widehat\mu_P(\xi)|\\\leq6\sqrt{\varepsilon}+4\eta+\frac{4}{b\eta}.",
 31: r"|\widehat\mu_P(\xi)-\widehat\sigma_2(\xi)|\\\leq6\sqrt{\varepsilon}+16b^{-1/2}."
}
displays=doc.xpath('.//*[local-name()="math"][@display="block"]')
assert len(displays)==32
for j,expr in narrow.items():
 old=displays[j]
 variant=html.fragment_fromstring(convert(r"\[\begin{gathered}"+expr+r"\end{gathered}\]"),create_parent='div').xpath('.//*[local-name()="math"]')[0]
 assert variant.xpath('.//*[local-name()="mtable"]')
 old.set('class','eq-wide')
 variant.set('class','eq-narrow')
 tail=old.tail;old.tail=None;old.addnext(variant);variant.tail=tail

for a in doc.xpath('.//a[@data-reference-type]'):
 key=a.get('data-reference'); n=nums[key];a.text='('+n+')' if a.get('data-reference-type')=='eqref' else n
for e in doc.xpath('.//embed'):
 img=etree.Element('img',src='figure-1.png',alt='Facet-normal localization and two nearly stationary edge chains near opposite unit normals');img.tail=e.tail;e.getparent().replace(e,img)
for e in doc.xpath('.//img'):
 e.set('src','figure-1.png'); e.set('alt','Facet-normal localization and two nearly stationary edge chains near opposite unit normals')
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
 if not doc.xpath('.//*[@id="fig:chains"]'):f.set('id','fig:chains')
body=''.join(html.tostring(e,encoding='unicode',method='html') for e in doc)
reference_html='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(t)+'</li>' for k,t in refs)+'</ol>'
bib='@misc{tolmachev-2026-'+slug+',\n  author = {Tolmachev, Alexander},\n  title = {{'+title+'}},\n  year = {2026},\n  date = {2026-12-25},\n  howpublished = {{'+project+'}},\n  url = {'+url+'}\n}'
css=(p/'reader.css').read_text()
page='<!doctype html>\n<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-25"><title>'+H.escape(title)+'</title><style>'+css+'</style></head><body><header><nav><a href="../../results/">All results</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main result</a><a href="#citation">How to cite</a></nav><h1 class="title">'+H.escape(title)+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">25 December 2026</p><div class="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><main class="article-reader-body">'+body+reference_html+'<section id="citation" class="cite-panel"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(title)+'</em>. '+project+', 25 December 2026. <a href="'+url+'">'+url+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+H.escape(bib)+'</pre></details><h3>Project citation</h3><a href="../../about/#citation">Citation information</a></section></main></body></html>'
(p/'index.html').write_text(page)
