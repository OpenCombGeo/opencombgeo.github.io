"""Build the native-MathML reading edition using the canonical TeX source."""
from pathlib import Path
import html as esc, json, re, subprocess
from lxml import html, etree
p=Path(__file__).resolve().parent
s=(p/'paper.tex').read_text()
card=json.loads((p/'card.json').read_text())
slug=p.name
project='OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry'
pdf='https://opencombgeo.github.io'+card['pdf']
def convert(s):
    return subprocess.run(['pandoc','-f','latex','-t','html5','--mathml'],input=s,text=True,capture_output=True,check=True).stdout
h=lambda s:html.fragment_fromstring(s,create_parent='div')
def flat(e):return ''.join(html.tostring(i,encoding='unicode',method='html') for i in e)
abstract=convert(s.split(r'\begin{abstract}',1)[1].split(r'\end{abstract}',1)[0])
raw=s.split(r'\end{abstract}',1)[1].split(r'\begin{thebibliography}',1)[0].replace(r'\OCGAIusage',r'\section*{AI Usage}')
refs=re.findall(r'\\bibitem\{([^}]+)\}\s*(.*?)(?=\\bibitem|\\end\{thebibliography\})',s.split(r'\begin{thebibliography}{99}')[1],re.S)
idx={key:i+1 for i,(key,t) in enumerate(refs)}
def cite(m):
    keys=m[2].split(','); add=(', '+m[1]) if m[1] else ''
    return '['+', '.join(r'\href{#ref-'+key+'}{'+str(idx[key])+(add if j==0 else '')+'}' for j,key in enumerate(keys))+']'
raw=re.sub(r'\\Needspace\{[^}]*\}', '', raw)
raw=re.sub(r'\\cite(?:\[([^\]]*)\])?\{([^}]+)\}',cite,raw)
num={'thm:rates':'1','lem:continuity':'1','lem:volume':'2','lem:unique':'3','thm:param':'2','thm:binary':'3','fig:rates':'1','thm:gap':'4'}
raw=re.sub(r'\\ref\{([^}]+)\}',lambda m:r'\href{#'+m[1]+'}{'+num[m[1]]+'}',raw)
frag=h(convert(r'\newtheorem{theorem}{Theorem}'+'\n'+r'\newtheorem{lemma}{Lemma}'+'\n'+raw))

# Keep short formulae inline and use equivalent line breaks only for displays
# whose measured TeX widths exceed the narrow reading column.
reflows=[
 (r"b'_i=T_i(b')\le",r"\begin{aligned}b'_i&=T_i(b')\le T_i(b+\Delta\mathbf1)\\&<T_i(b)+\Delta=b_i+\Delta=b'_i,\end{aligned}"),
 (r"c=2\Phi(-2\sqrt",r"\begin{gathered}c=2\Phi(-2\sqrt{2q/d}),\\\delta=\min\{1/(8q^2),c^2/(4q)\}.\end{gathered}"),
 (r"I_A(d)=0\ \Longleftrightarrow",r"\begin{gathered}I_A(d)=0\ \Longleftrightarrow\ d\ge e_A,\\I_q(d)=0\ \Longleftrightarrow\ d\ge e_q.\end{gathered}"),
 (r"I_A(d)=h(\gamma)",r"\begin{gathered}I_A(d)=h(\gamma)-H_A(d),\\I_q(d)=h(\gamma)-H_q(d).\end{gathered}"),
 (r"\frac{d}{dw}\mathbb E Y_w",r"\begin{aligned}&\frac{1}{\lambda'(w)}\frac{d}{dw}\mathbb E Y_w\\&=\operatorname{Var}(Y_w)-\frac{\operatorname{Cov}(Y_w,Y_w^2)^2}{\operatorname{Var}(Y_w^2)}>0\end{aligned}"),
 (r"I_2(d)=I_{\{-1,1\}}",r"\begin{aligned}I_2(d)&=I_{\{-1,1\}}(d)\\&=\tfrac12\log L+\tfrac12wr-\log(2\Phi(w)).\end{aligned}"),
 (r"\begin{aligned}"+"\n "+r"h(\nu)&\le\log Z_",r"\begin{aligned}h(\nu)&\le\log Z_{\alpha',\beta'}(B')+\alpha'\\&\quad+\beta'D_{B'}(\nu)\\&\le\log Z_{\alpha',\beta'}(B_q(k)/\sqrt{m(k)})\\&\quad+\alpha'+\beta'd(k).\end{aligned}"),
 (r"\begin{aligned}"+"\n "+r"Z_{1,k}(\lambda B_q(k))",r"\begin{aligned}&Z_{1,k}(\lambda B_q(k))\\&=\lambda\int_{\mathbb R}e^{-\lambda^2[x^2+k\operatorname{dist}(x,B_q(k))^2]}\,dx .\end{aligned}"),
 (r"g_B(x)=x^2-",r"\begin{aligned}g_B(x)&=x^2-\operatorname{dist}(x,B)^2\\&=\max_{b\in B}(2bx-b^2).\end{aligned}"),
 (r"e_A=\inf_",r"\begin{gathered}e_A=\inf_{\lambda>0}D_{\lambda A}(\gamma),\\e_q=\inf_{1\le|B|\le q}D_B(\gamma).\end{gathered}"),
 (r"\begin{aligned}"+"\n "+r"h(G\mid F_B)",r"\begin{aligned}h(G\mid F_B)&=\tfrac n2\log(2\pi)+\tfrac{nm}2\\&\quad+\log\mathbb P(F_B)\\&\le\sum_i h(G_i\mid F_B)\\&\le n h(\nu)\\&\le n\bigl(H(d_\epsilon)+\tfrac12\log m\bigr),\end{aligned}"),
 (r"\begin{aligned}"+"\n "+r"\Delta&=\log q",r"\begin{aligned}\Delta&=\log q+\tfrac12\log(2\pi ed)-h(X)\\&=D_{\mathrm{KL}}(p\|\mathrm{unif}_q)\\&\quad+\sum_jp_jD_{\mathrm{KL}}(\nu_j\|G_j)\\&\quad+\tfrac12(1-D/d).\end{aligned}"),
 (r"c\le\|\nu_i-G_i\|_",r"\begin{aligned}c&\le\|\nu_i-G_i\|_{\mathrm{TV}}\\&\quad+\|\nu_j-G_j\|_{\mathrm{TV}}\\&\le2\sqrt{q\Delta}\end{aligned}"),
 (r"b_i=T_i(b):=",r"\begin{aligned}b_i=T_i(b)&:=\\&\mathbb E[N(\ell b_i,\sigma^2)\mid L_i<X<U_i],\end{aligned}"),
]
for mm in list(frag.xpath('.//math[@display="block"]')):
    tx=mm.xpath('string(.//annotation[@encoding="application/x-tex"])')
    for prefix,narrow in reflows:
        if tx.startswith(prefix):
            alt=h(convert(chr(36)*2+narrow+chr(36)*2)).xpath('.//math')[0]
            alt.set('class','eq-narrow'); mm.set('class','eq-wide')
            alt.tail=mm.tail; mm.tail=None; mm.addnext(alt)
            break

for i,el in enumerate(frag.xpath('./h1')):
    el.tag='h2'
    if el.get('id')!='ai-usage':
        el.text=f'{i+1}. '+el.text
for el in frag.xpath('.//embed|.//img'):
    a=etree.Element('img',src='figure-1.png',alt='The exact binary covering rate and nominal word-and-frame exponent compared with unrestricted spherical covering; the zero-rate boundary is marked.');a.tail=el.tail
    el.getparent().replace(el,a)
for caption in frag.xpath('.//figure/figcaption'):
    caption.text='Figure 1. '+(caption.text or '')
main=frag.xpath('.//*[@id="thm:rates"]')[0]
main.addprevious(etree.Element('span',id='main-result'))
refshtml='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(st)+'</li>' for k,st in refs)+'</ol>'
clean=esc.escape; E=lambda x:clean(x,quote=True)
collect='@misc{opencombgeo,\n  title = {{'+project+'}},\n  editor = {Tolmachev, Alexander},\n  year = {2026},\n  url = {https://opencombgeo.github.io/}\n}'
how='<section class="cite-panel" id="citation"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+E(card['title'])+'</em>. '+project+', <time datetime="2026-12-25">25 December 2026</time>. <a href="'+pdf+'">'+pdf+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+E((p/'citation.bib').read_text().strip())+'</pre></details><h3>Project citation</h3><p class="cite-entry">Alexander Tolmachev, ed. <em>'+project+'</em>. <a href="https://opencombgeo.github.io/">https://opencombgeo.github.io/</a></p><details class="cite-disclosure"><summary>Collection BibTeX</summary><pre>'+E(collect)+'</pre></details></section>'
full='<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-25"><title>'+E(card['title'])+'</title><style>'+(p/'reader.css').read_text()+'</style></head><body><header><nav><a href="../../results/">All results</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main result</a><a href="#citation">How to cite</a></nav><h1 class="title">'+E(card['title'])+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">25 December 2026</p><div class="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><main class="article-reader-body">'+flat(frag)+refshtml+how+'</main></body></html>'
out=p.parent.parent/'reading'/slug;out.mkdir(parents=True,exist_ok=True)
(out/'index.html').write_text(full)
(out/'figure-1.png').write_bytes((p/'figure-1.png').read_bytes())

