"""Build the native-MathML reading edition, using the same TeX as the PDF."""
from pathlib import Path
import html as esc, json,re,subprocess
from lxml import html,etree
p=Path(__file__).resolve().parent
s=(p/'paper.tex').read_text()
card=json.loads((p/'card.json').read_text())
slug=p.name; project='OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry'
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
num={'thm:main':'1','lem:distribution':'1','cor:projection':'1','fig:model':'1','eq:metric':'1','eq:sharp':'2','eq:pair':'3','eq:distribution':'4','eq:moments':'5','eq:urysohn':'6','eq:equal-integrals':'7','eq:cycle':'8','eq:directional':'9','eq:constant':'10'}
raw=re.sub(r'\\eqref\{([^}]+)\}',lambda m:r'\href{#'+m[1]+'}{('+num[m[1]]+')}',raw)
raw=re.sub(r'\\ref\{([^}]+)\}',lambda m:r'\href{#'+m[1]+'}{'+num[m[1]]+'}',raw)
def mark_eq(m):
    key,tx=m.group(1),m.group(2).strip()
    return r'\['+tx+r'\tag{'+num[key]+r'}\]'
raw=re.sub(r'\\begin\{equation\}\\label\{([^}]+)\}(.*?)\\end\{equation\}',mark_eq,raw,flags=re.S)
raw=raw.replace(r'\begin{split}',r'\begin{aligned}').replace(r'\end{split}',r'\end{aligned}')
frag=h(convert(r'\newtheorem{theorem}{Theorem}'+'\n'+r'\newtheorem{lemma}{Lemma}'+'\n'+r'\newtheorem{corollary}{Corollary}'+'\n'+raw))
# Wrap long displays at explicit separators, preserving the original math and tail prose.
for math in list(frag.xpath('.//math[@display="block"]')):
    tex=math.xpath('string(.//annotation[@encoding="application/x-tex"])')
    tag_match=re.search(r'\\tag\{(\d+)\}',tex)
    if tag_match:
        n=tag_match.group(1)
        key=next(k for k,v in num.items() if k.startswith('eq:') and v==n)
        block=etree.Element('span',{'class':'numbered','id':key})
        block.tail=math.tail
        tex_without=re.sub(r'\\tag\{\d+\}','',tex)
        new_math=h(convert('$$'+tex_without+'$$')).xpath('.//math')[0]
        math.getparent().replace(math,block)
        block.append(new_math)
        tag=etree.SubElement(block,'span',{'class':'equation-tag'})
        tag.text='('+n+')'
    elif (r'\qquad' in tex or r'\quad' in tex) and (
            r'\begin{' not in tex or
            (tex.startswith('A_t=') and r'\end{pmatrix},\qquad' in tex)):
        # Separators in these displays are top-level, including the separator
        # following the first matrix. Preserve punctuation and prose tails.
        pieces=re.split(r'\\(?:qquad|quad)\b',tex)
        block=etree.Element('span',{'class':'math-pieces'})
        block.tail=math.tail
        parent=math.getparent()
        for piece in pieces:
            mm=h(convert(chr(36)*2+piece.strip()+chr(36)*2)).xpath('.//math')[0]
            block.append(mm)
        parent.replace(math,block)



# Equivalent narrow reflows for displays that exceed the mobile text width.
# Retain the wide formula, exact numeric equation anchor, and the prose tail.
for mm in list(frag.xpath('.//math[@display="block"]')):
    tx=mm.xpath('string(.//annotation[@encoding="application/x-tex"])')
    narrow=None
    if tx.startswith(r'd_a((x,t),(y,s))='):
        narrow=r'\begin{gathered}d_a((x,t),(y,s))=\\ \max\{|x-y|,\sqrt{a|s-t-2\Omega(x,y)|}\}.\end{gathered}'
    elif tx.startswith(r'M=\{(x,t): |x|'):
        narrow=r'\begin{gathered}M=\{(x,t): |x|\leq1/2,\\ |t|\leq L/2-|x|^2\}.\end{gathered}'
    elif tx.startswith(r'\begin{aligned}') and r'|s-t-2\Omega(x,y)|' in tx:
        narrow=r'\begin{aligned}&|s-t-2\Omega(x,y)|\\&\quad\leq L-|x|^2-|y|^2+2|x||y|\\&\quad\leq L.\end{aligned}'
    if narrow is not None:
        alt=h(convert('$$'+narrow+'$$')).xpath('.//math')[0]
        alt.set('class','eq-narrow'); mm.set('class','eq-wide')
        alt.tail=mm.tail; mm.tail=None; mm.addnext(alt)

for i,el in enumerate(frag.xpath('./h1')):
    el.tag='h2'
    if el.get('id')!='ai-usage':
        el.text=f'{i+1}. '+el.text
for el in frag.xpath('.//embed|.//img'):
    a=etree.Element('img',src='figure-1.png',alt='A meridional section of the extremizer compared with a box ball, and the symplectic four-point cycle.');a.tail=el.tail
    el.getparent().replace(el,a)
for caption in frag.xpath('.//figure/figcaption'):
    caption.text='Figure 1. '+(caption.text or '')
main=frag.xpath('.//*[@id="thm:main"]')[0]
main.addprevious(etree.Element('span',id='main-result'))
refshtml='<h2 id="references">References</h2><ol>'+''.join('<li id="ref-'+k+'">'+convert(st)+'</li>' for k,st in refs)+'</ol>'
clean=esc.escape; E=lambda x:clean(x,quote=True)
collect='@misc{opencombgeo,\n  title = {{'+project+'}},\n  editor = {Tolmachev, Alexander},\n  year = {2026},\n  url = {https://opencombgeo.github.io/}\n}'
how='<section class="cite-panel" id="citation"><h2>How to cite</h2><p class="cite-entry">Alexander Tolmachev. <em>'+E(card['title'])+'</em>. '+project+', <time datetime="2026-12-25">25 December 2026</time>. <a href="'+pdf+'">'+pdf+'</a></p><details class="cite-disclosure"><summary>Standalone BibTeX</summary><pre>'+E((p/'citation.bib').read_text().strip())+'</pre></details><h3>Project citation</h3><p class="cite-entry">Alexander Tolmachev, ed. <em>'+project+'</em>. <a href="https://opencombgeo.github.io/">https://opencombgeo.github.io/</a></p><details class="cite-disclosure"><summary>Collection BibTeX</summary><pre>'+E(collect)+'</pre></details></section>'
full='<!doctype html>\n<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="author" content="Alexander Tolmachev"><meta name="dcterms.date" content="2026-12-25"><title>'+E(card['title'])+'</title><style>'+(p/'reader.css').read_text()+'</style></head><body><header><nav><a href="../../results/">All results</a><a href="../../preprints/'+slug+'.pdf">PDF</a><a href="#main-result">Main result</a><a href="#citation">How to cite</a></nav><h1 class="title">'+E(card['title'])+'</h1><p class="author">Alexander Tolmachev</p><p class="project">Part of <a href="https://opencombgeo.github.io/">'+project+'</a></p><p class="date">25 December 2026</p><div class="abstract"><p class="abstract-title">Abstract</p>'+abstract+'</div></header><main class="article-reader-body">'+flat(frag)+refshtml+how+'</main></body></html>'
out=p.parent.parent/'reading'/slug;out.mkdir(parents=True,exist_ok=True)
(out/'index.html').write_text(full)
(out/'figure-1.png').write_bytes((p/'figure-1.png').read_bytes())

