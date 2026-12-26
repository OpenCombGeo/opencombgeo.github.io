from pathlib import Path
import re, subprocess, html as H, json
from lxml import html, etree
p = Path(__file__).resolve().parent
s = (p/'paper.tex').read_text()
card=json.loads((p/'card.json').read_text())
slug='vector-trifferent-exponential-gap'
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
nums={k:v for k,v in re.findall(r'\\newlabel\{([^}]+)\}\{\{([^}]+)\}',(p/'paper.aux').read_text())}
for m in doc.xpath('.//*[local-name()="math"][@display="block"]'):
 ann=m.xpath('.//*[local-name()="annotation"]')
 labels=re.findall(r'\\label\{([^}]+)\}',ann[0].text or '') if ann else []
 if labels:
  mark=labels[0]; old=m.getparent(); holder=etree.Element('span',id=mark,attrib={'class':'numbered'}); tail=m.tail;m.tail=None;old.replace(m,holder);holder.append(m);holder.tail=tail;tag=etree.SubElement(holder,'span',attrib={'class':'equation-tag'});tag.text='('+nums[mark]+')'

# Narrow MathML alternatives for displays exceeding the conservative
# 180pt static width target, with all equation numbers and prose tails intact.
narrow_displays={
 'pair-weights': r'\begin{aligned}W_{xy,J}&=\prod_{i\in J}w(x_i,y_i),\\W_{xy}&=W_{xy,[n]},\\r_{xy}&=\sum_{i=1}^n r(x_i,y_i).\end{aligned}',
 'omitted-rank': r'\begin{gathered}\sum_{\substack{x\ne y:\ d_i(x,y)=0\text{ on }U}}\prod_{i\notin U}2^{-d_i(x,y)}\\{}\leq 2B^{n-|U|}.\end{gathered}',
 'local-notation': r'\begin{gathered}a=\langle x,y\rangle,\quad b=\langle x,z\rangle,\\u=Q_xy,\quad v=Q_xz,\\c=\langle u,v\rangle,\\A=\|u\|^2=1-a^2,\\D=\|v\|^2=1-b^2.\end{gathered}',
 'eq:kernels': r'\begin{gathered}K_0(x;y,z)=\frac{(1+a^2)(1+b^2)+abc}{4},\\L_0(x;y,z)=\frac{c^2-AD/2}{2}+\frac{abc}{4},\\K_s(x;y,z)=K_0(x;y,z)+sL_0(x;y,z).\end{gathered}',
 'eq:k-diagonal': r'\begin{gathered}K_s(x;y,y)=\frac{1+3a^2+s(1-a^2)}4\\=w(x,y)\bigl(1+(s-1)r(x,y)/2\bigr).\end{gathered}',
 'eq:polynomial': r'\begin{gathered}P(s)=\frac1M\sum_{x\in C}\sum_{y,z\in C\setminus\{x\}}\\e^{t(r_{xy}+r_{xz}-n)}\prod_{i=1}^n K_s(x_i;y_i,z_i),\end{gathered}',
 'diagonal-form': r'\begin{gathered}D(e^v)=\frac1M\sum_{x\ne y}W_{xy}e^{2t(r_{xy}-n/2)}\\\times\prod_i\left(1+\frac{e^v-1}{2}r(x_i,y_i)\right).\end{gathered}',
 'eq:diag-upper': r'\begin{gathered}e^{-nv/4}D(e^v)\\{}\leq2\exp\left(\frac{n(v^2+(2t+v/2)^2)}{8}\right),\\0\leq 2t+v/2\leq\log 2.\end{gathered}',
 'eq:offdiag-bound': r'\begin{gathered}|P(1+2p)-D(1+2p)|\\{}\leq\frac{10}{M}e^{93nt}\mathbb E[B^{n-k}\lambda^k]\\=10\mu^{-1}e^{93nt}\bigl(1+p(\lambda/B-1)\bigr)^n.\end{gathered}',
 'taylor': r'\begin{gathered}\log(1+A_0(e^u-1))-u/4\\{}\leq-u/150+u^2/8\leq-u/160\end{gathered}',
 'filter-symmetry': r'\begin{gathered}1-Q(z)\\=z^R\sum_{i=0}^{R-1}\binom{R+i-1}{i}(1-z)^i.\end{gathered}',
 'filter-tail': r'\begin{gathered}z^{-4R}Q(z)\leq[4z^{-2}(1-1/z)]^R\\{}\leq(16/27)^R,\end{gathered}',
 'offdiag-filter': r'\begin{gathered}|\mathcal F(P-D)|\\{}\leq10\exp\bigl(\delta n+(93+\log 8-L/160)R\bigr).\end{gathered}'
}
seen=set()
for m in doc.xpath('.//*[local-name()="math"][@display="block"]'):
 ann=m.xpath('.//*[local-name()="annotation"]'); latex=ann[0].text.strip() if ann else ''
 key=m.getparent().get('id')
 if r'W_{xy,J}&=\prod_{i\in J}' in latex:key='pair-weights'
 if latex.startswith(r'\sum_{\substack{x\ne y:\ d_i(x,y)=0\text{ on }U}}'):key='omitted-rank'
 if r'a=\langle x,y\rangle,\quad b=\langle x,z\rangle,' in latex:key='local-notation'
 if r'D(e^v)=\frac1M\sum_{x\ne y}' in latex:key='diagonal-form'
 if r'\log(1+A_0(e^u-1))-u/4' in latex:key='taylor'
 if latex.startswith(r'1-Q(z)=z^R\sum_{i=0}^{R-1}'):key='filter-symmetry'
 if latex.startswith(r'z^{-4R}Q(z)\leq'):key='filter-tail'
 if r'|\mathcal F(P-D)|' in latex and r'93+\log 8-L/160' in latex:key='offdiag-filter'
 if key not in narrow_displays:continue
 assert key not in seen;seen.add(key)
 alt=html.fragment_fromstring(convert(r'\['+narrow_displays[key]+r'\]'),create_parent='div')
 narrow,=alt.xpath('.//*[local-name()="math"][@display="block"]')
 m.set('class','eq-wide');narrow.set('class','eq-narrow');narrow.tail=m.tail;m.tail=None;m.addnext(narrow)
assert seen==set(narrow_displays)

for a in doc.xpath('.//a[@data-reference-type]'):
 key=a.get('data-reference'); n=nums[key];a.text='('+n+')' if a.get('data-reference-type')=='eqref' else n
for e in doc.xpath('.//embed'):
 img=etree.Element('img',src='figure-1.png',alt='An orthogonal witness and its projection and quaternion representations');img.tail=e.tail;e.getparent().replace(e,img)
for e in doc.xpath('.//img'):
 e.set('src','figure-1.png'); e.set('alt','An orthogonal witness and its projection and quaternion representations')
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
 if not doc.xpath('.//*[@id="fig:witness"]'):f.set('id','fig:witness')
body=''.join(html.tostring(e,encoding='unicode',method='html') for e in doc)
reference_html='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(t)+'</li>' for k,t in refs)+'</ol>'
bib='@misc{tolmachev-2026-'+slug+',\n  author = {Tolmachev, Alexander},\n  title = {{'+title+'}},\n  year = {2026},\n  date = {2026-12-25},\n  howpublished = {{'+project+'}},\n  url = {'+url+'}\n}'
collect='@misc{opencombgeo,\n  title = {{'+project+'}},\n  editor = {Tolmachev, Alexander},\n  year = {2026},\n  url = {https://opencombgeo.github.io/}\n}'
css=(p/'reader.css').read_text()
page='<!doctype html>\n<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-25"><title>'+H.escape(title)+'</title><style>'+css+'</style></head><body><header><nav><a href="../../results/">All results</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main result</a><a href="#citation">How to cite</a></nav><h1 class="title">'+H.escape(title)+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">25 December 2026</p><div class="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><main class="article-reader-body">'+body+reference_html+'<section id="citation" class="cite-panel"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(title)+'</em>. '+project+', 25 December 2026. <a href="'+url+'">'+url+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+H.escape(bib)+'</pre></details><h3>Project citation</h3><p class="cite-entry">Alexander Tolmachev, ed. <em>'+project+'</em>. <a href="https://opencombgeo.github.io/">https://opencombgeo.github.io/</a></p><details class="cite-disclosure"><summary>Collection BibTeX</summary><pre>'+H.escape(collect)+'</pre></details></section></main></body></html>'
(p/'index.html').write_text(page)
