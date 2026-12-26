from pathlib import Path
import re, subprocess, html as H, json
from lxml import html, etree
p = Path(__file__).resolve().parent
s = (p/'paper.tex').read_text()
card=json.loads((p/'card.json').read_text())
slug='equilateral-renormings'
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
nums={'thm:main':'1','thm:graph':'2','lem:projection':'1','lem:order':'2','fig:weights':'1'}
for a in doc.xpath('.//a[@data-reference-type]'):
 key=a.get('data-reference'); n=nums[key];a.text='('+n+')' if a.get('data-reference-type')=='eqref' else n
for e in doc.xpath('.//embed'):
 img=etree.Element('img',src='figure-1.png',alt='A graph of increasing coordinate labels and the cumulative sum of a signed three-atom measure');img.tail=e.tail;e.getparent().replace(e,img)
for e in doc.xpath('.//img'):
 e.set('src','figure-1.png'); e.set('alt','A graph of increasing coordinate labels and the cumulative sum of a signed three-atom measure')
 e.attrib.pop('style',None)
# Give the longest displays an equivalent, genuinely multiline native-MathML
# setting on narrow screens. No JavaScript, scaling, clipping, or scroll boxes.
narrow={
2:r'\begin{gathered}Q_n(x)=\sum_{\alpha\in\Gamma}t_\alpha^n|x_\alpha|^2\\=\langle D_nx,x\rangle,\quad n=0,1,\ldots,\end{gathered}',
4:r'\begin{gathered}|\langle y_m-P_Sx,z\rangle|\\\le \frac{\|z\|_2}{m+1}+2M\|P_Sz-P_{S_m}z\|_2\\\longrightarrow0.\end{gathered}',
5:r'\begin{gathered}K((r,a),(s,b))\\=\sum_{n\ge0}w_n\sqrt{a_n+b_n-2\langle D_nr,s\rangle}.\end{gathered}',
7:r'\begin{gathered}2\sqrt{d_n(x)+d_n(y)+Q_n(r_x-r_y)}\\{}-\sqrt{2d_n(x)}-\sqrt{2d_n(y)}.\end{gathered}',
9:r'\begin{gathered}w_{\alpha\beta}=(t_\alpha-t_\beta)_+,\\ z_+=\max\{z,0\}.\end{gathered}',
10:r'\begin{gathered}F(x)=\sum_{\alpha}u_\alpha(x)^2\\{}+\tau\sum_{\alpha<\beta}w_{\alpha\beta}u_\alpha(x)^2u_\beta(x)^2.\end{gathered}',
11:r'\begin{gathered}D^2P(u)[h,h]\ge-4\left(\sum_{\alpha}|u_\alpha h_\alpha|\right)^2\\ \ge-4\|u\|_2^2\|h\|_2^2.\end{gathered}',
12:r'\begin{gathered}F((x+y)/2)\\ \le H((u(x)+u(y))/2)\le1.\end{gathered}',
15:r'\begin{gathered}m_i=\sum_{r=1}^k h_{ir},\\ b_i=\sum_{\substack{\alpha<\beta\\\alpha,\beta\in A_i}}w_{\alpha\beta}u_\alpha(x_i)^2u_\beta(x_i)^2.\end{gathered}',
16:r'\begin{gathered}f(p_i,p_j)=m_i+m_j\\{}+\tau(b_i+b_j+C_{ij}),\\ C_{ij}=\sum_{r,s=1}^k h_{ir} h_{js}\big(\epsilon_{rs}(z_{ir}-z_{js})\big)_+.\end{gathered}',
18:r'\begin{gathered}2C_{ij}=L_{ij}\\{}+\sum_{r,s=1}^k\epsilon_{rs} h_{ir}h_{js}(z_{ir}-z_{js}),\\L_{ij}=\iint|s-t|\,d\mu_i(s)\,d\mu_j(t).\end{gathered}',
19:r'\begin{gathered}\sum_i c_i=0,\qquad \sum_i c_i h_{ir}=0\\ (1\le r\le k).\end{gathered}',
20:r'\begin{gathered}\iint|s-t|\,d\sigma(s)\,d\sigma(t)\\ =-2\int_0^1\sigma([0,u])^2\,du<0.\end{gathered}'
}
displays=doc.xpath('.//math[@display="block"]')
for idx,expr in narrow.items():
 el=displays[idx]
 replacement=html.fragment_fromstring(convert(r'\['+expr+r'\]'),create_parent='div').xpath('.//math')[0]
 replacement.set('class','eq-narrow'); replacement.tail=el.tail
 el.set('class','eq-wide'); el.addnext(replacement);el.tail=None
for i,t in enumerate(doc.xpath('./h1')):
 t.tag='h2'
 if t.get('id')!='ai-usage':t.text=f'{i+1}. '+t.text
for el in doc.xpath('.//*[@id="thm:main"]'):
 marker=etree.Element('span',id='main-result');el.addprevious(marker)
for f in doc.xpath('.//figure'):
 if not doc.xpath('.//*[@id="fig:weights"]'):f.set('id','fig:weights')
body=''.join(html.tostring(e,encoding='unicode',method='html') for e in doc)
reference_html='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(t)+'</li>' for k,t in refs)+'</ol>'
bib='@misc{tolmachev-2026-'+slug+',\n  author = {Tolmachev, Alexander},\n  title = {{'+title+'}},\n  year = {2026},\n  date = {2026-12-25},\n  howpublished = {{'+project+'}},\n  url = {'+url+'}\n}'
css=(p/'reader.css').read_text()
history='<section id="history" class="history"><h2>History of the problem</h2><ol>'+''.join('<li><time>'+str(h['year'])+'</time><span><a href="'+H.escape(h['url'],quote=True)+'">'+H.escape(h['description'])+'</a></span></li>' for h in card['prior_work'])+'</ol></section>'
collection='@misc{opencombgeo,\n  author = {Tolmachev, Alexander},\n  title = {{'+project+'}},\n  year = {2026},\n  url = {https://opencombgeo.github.io/}\n}'

page='<!doctype html>\n<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-25"><title>'+H.escape(title)+'</title><style>'+css+'</style></head><body><header><nav><a href="../../results/">All results</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main result</a><a href="#citation">How to cite</a></nav><h1 class="title">'+H.escape(title)+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">25 December 2026</p><div class="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><main class="article-reader-body">'+body+reference_html+history+'<section id="citation" class="cite-panel"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(title)+'</em>. '+project+', 25 December 2026. <a href="'+url+'">'+url+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+H.escape(bib)+'</pre></details><h3>Project citation</h3><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(project)+'</em>. <a href="https://opencombgeo.github.io/">OpenCombGeo</a>.</p><details class="cite-disclosure"><summary>Collection BibTeX</summary><pre>'+H.escape(collection)+'</pre></details></section></main></body></html>'
(p/'index.html').write_text(page)
