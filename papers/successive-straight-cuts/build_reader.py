from pathlib import Path
import re, subprocess, html as H, json
from lxml import html, etree
p=Path(__file__).resolve().parent
s=(p/'paper.tex').read_text()
slug='successive-straight-cuts'
card=json.loads((p/'card.json').read_text())
title=card['title']
project='OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry'
url='https://opencombgeo.github.io/preprints/'+slug+'.pdf'
reftext=s.split(r'\begin{thebibliography}{99}',1)[1].split(r'\end{thebibliography}',1)[0]
refs=re.findall(r'\\bibitem\{([^}]+)\}\s*(.*?)(?=\\bibitem|\Z)',reftext,re.S)
refnos={k:i+1 for i,(k,_) in enumerate(refs)}
nums={'thm:diam':1,'thm:radius':2,'lem:count':3,'lem:area':4,'thm:strict':5,'fig:cuts':1,**{f'eq:{k}':i+1 for i,k in enumerate(['c','corners','bad','area','tan','mixed','g','square','limit','window','norm'])}}
macros=s[s.index(r'\newtheorem'):s.index(r'\title')]
def convert(src):
    out=subprocess.run(['pandoc','-f','latex','-t','html5','--mathml'],input=macros+'\n'+src,text=True,stdout=subprocess.PIPE,stderr=subprocess.PIPE,check=True)
    if 'Could not convert TeX math' in out.stderr: raise ValueError(out.stderr)
    return out.stdout
def cite(m):
    desc=m.group(1); keys=m.group(2).split(',')
    return '['+', '.join(r'\href{#ref-'+k.strip()+'}{'+str(refnos[k.strip()])+((', '+desc) if desc else '')+'}' for k in keys)+']'
raw=s.split(r'\end{abstract}',1)[1].split(r'\begin{thebibliography}',1)[0].replace(r'\OCGAIusage',r'\section*{AI Usage}').replace(r'\notag','')
raw=re.sub(r'\\cite(?:\[([^]]+)\])?\{([^}]+)\}',cite,raw)
abstract=convert(s.split(r'\begin{abstract}',1)[1].split(r'\end{abstract}',1)[0])
doc=html.fragment_fromstring(convert(raw),create_parent='div')
for a in doc.xpath('.//a[@data-reference-type]'):
    key=a.get('data-reference')
    n=str(nums[key]); a.text='('+n+')' if a.get('data-reference-type')=='eqref' else n
for math in doc.xpath('.//*[local-name()="math"]'):
    ant=math.xpath('.//*[local-name()="annotation"]'); tex=ant[0].text or '' if ant else ''
    label=re.search(r'\\label\{([^}]+)\}',tex)
    if label:
        key=label.group(1); math.set('id',key); ant[0].text=re.sub(r'\\label\{[^}]+\}\s*','',tex)
        marker=etree.Element('span',{'class':'formula-number'});marker.text='('+str(nums[key])+')';math.addnext(marker)
for e in doc.xpath('.//embed'):
    img=etree.Element('img',src='figure-1.png',alt='Two straight cuts: ordinary endpoints create supplementary angles; a cut through an old corner divides its angle.');img.tail=e.tail;e.getparent().replace(e,img)
for i,t in enumerate(doc.xpath('./h1')):
    t.tag='h2'
    if t.get('id')!='ai-usage':t.text=f'{i+1}. '+t.text
# Mobile formulas preserve every term and break at displayed natural boundaries.
mobile = {
 'eq:c': r'\begin{aligned}a_3&=\frac{\sqrt3}{4},\\a_5&=\frac{5\sin(2\pi/5)}{8\cos^2(\pi/10)},\\c&=\frac{a_3+a_5}{2},\\s&=\frac{a_5-a_3}{2}.\end{aligned}',
 'eq:limit': r'\begin{aligned}\gamma&=\lim_{R\to\infty}\frac{h(R)}{R^2}\\&=\inf_{t>0}\frac{h(t)}{t^2},\\\lim_{R\to\infty}\frac{g(RK)}{R^2|K|}&=\gamma.\end{aligned}',
 'eq:tan': r'\begin{aligned}\sum_i\tan x_i&\geq kT+bg,\\ g&=\tan(u-d)-T+d(1+T^2).\end{aligned}',
 'eq:g': r'\begin{aligned}g\geq {} &(1+T^2)T d^2\\&-\frac{(1+T^2)(1+3T^2)}{3}d^3.\end{aligned}',
}
extra = [
 (r'\lim_{n\to\infty}\frac{\sqrt n',r'\begin{aligned}\lim_{n\to\infty}\frac{\sqrt n\,D_n(K)}{\sqrt{|K|}}&=\sqrt\gamma,\\\frac{1}{c-3/2000}&\leq\gamma\leq 2.\end{aligned}'),
 (r'U=(55.5',r'\begin{aligned}U={}&(55.5^\circ,64.5^\circ)\\&\cup(100.5^\circ,115.5^\circ),\\\varepsilon={}&3/4000.\end{aligned}'),
 (r'\frac{L(k)-\pi/4}{k}',r'\begin{aligned}\frac{L(k)-\pi/4}{k}&=s+\frac{c-4s-\pi/4}{k}\\&\geq\frac{L(7)-\pi/4}{7}>0.013.\end{aligned}'),
 (r'|P|\leq a_k',r'\begin{aligned}|P|&\leq a_k\frac{kT}{kT+bg},\\a_k-|P|&\geq b\frac{a_kg}{k(T+g)}.\end{aligned}'),
 (r'\begin{array}',r'\begin{array}{c|cc}k&3&5\\\hline T_-&1.732&.7265\\T_+&1.733&.7266\\d_-&.03926&.06544\\d_+&.03928&.06546\\A_-&.4330&.6571\end{array}'),
 (r'G=(1+T_-^2)',r'\begin{aligned}G={}&(1+T_-^2)T_-d_-^2\\&-(1+T_+^2)(1+3T_+^2)d_+^3/3.\end{aligned}'),
 (r'g(RK)(1+1/t)^2',r'\begin{aligned}g(RK)(1+1/t)^2\geq {}& h(t)\bigl(R^2|K|/t^2\\&-O_{K,t}(R)\bigr).\end{aligned}'),
 (r'A=(1+t',r'\begin{aligned}A&=(1+t,0),& B&=(0,1),\\C&=(-1+t,0),&E&=(0,-1).\end{aligned}'),
 (r'F_3(C_t)+F_5(C_t)',r'\begin{aligned}F_3(C_t)+F_5(C_t)&\leq(1+t)^2\bigl(3\sqrt3/4\\&\quad+(5/2)\sin(2\pi/5)\bigr)<4.\end{aligned}'),
 (r'2n-R^2\geq',r'\begin{aligned}2n-R^2\geq{} &aV+\delta\sum_i|k_i-4|\\&+\sum_i(F_{k_i}(C_t)-|P_i|).\end{aligned}'),
]
for math in list(doc.xpath('.//*[local-name()="math"][@display="block"]')):
    ant=math.xpath('.//*[local-name()="annotation"]');tex=ant[0].text.strip() or '' if ant else ''
    alt=mobile.get(math.get('id'))
    if alt is None:
        alt=next((v for k,v in extra if tex.startswith(k)),None)
    if not alt:continue
    tmp=html.fragment_fromstring(convert(r'\['+alt+r'\]'),create_parent='div')
    ms=tmp.xpath('.//*[local-name()="math"]')
    if len(ms)!=1 or ms[0].xpath('.//*[local-name()="merror"]'):raise ValueError(alt)
    if math.get('id'):
        anchor=etree.Element('span',id=math.get('id'));anchor.set('style','display:block;height:0;scroll-margin-top:.45rem');math.addprevious(anchor);del math.attrib['id']
    math.set('class','eq-wide');ms[0].set('class','eq-narrow');math.addnext(ms[0])
for div in doc.xpath('.//*[@id="thm:diam"]'):
    div.addprevious(etree.Element('span',id='main-result'))
body=''.join(html.tostring(e,encoding='unicode',method='html') for e in doc)
reference_html='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(t)+'</li>' for k,t in refs)+'</ol>'
bib='@misc{tolmachev-2026-'+slug+',\n  author = {Tolmachev, Alexander},\n  title = {{'+title+'}},\n  year = {2026},\n  date = {2026-12-25},\n  howpublished = {{'+project+'}},\n  url = {'+url+'}\n}'
css=(p/'reader.css').read_text()
# Inline stylesheet appended locally; no external JavaScript or math engine.
css+='\n@media (max-width:620px){math[display=block]{font-size:.92em}}\n'
page='<!doctype html>\n<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-25"><title>'+H.escape(title)+'</title><style>'+css+'</style></head><body><header><nav><a href="../../results/">All results</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main result</a><a href="#citation">How to cite</a></nav><h1 class="title">'+H.escape(title)+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">25 December 2026</p><div class="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><main class="article-reader-body">'+body+reference_html+'<section id="citation" class="cite-panel"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+H.escape(title)+'</em>. '+project+', 25 December 2026. <a href="'+url+'">'+url+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+H.escape(bib)+'</pre></details><h3>Project citation</h3><a href="../../about/#citation">Citation information</a></section></main></body></html>'
(p/'index.html').write_text(page)
