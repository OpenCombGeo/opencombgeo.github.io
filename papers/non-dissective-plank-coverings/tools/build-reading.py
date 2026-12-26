"""Compile the native-MathML standalone reader from exactly the article TeX and its PDF labels."""
from pathlib import Path
from lxml import html,etree
import re,subprocess,shutil,sys
from copy import deepcopy
R=Path(__file__).resolve().parents[1]; S=R; out=Path(sys.argv[1]).resolve(); pdf=Path(sys.argv[2]).resolve();out.mkdir(parents=True,exist_ok=True)
slug='non-dissective-plank-coverings';raw=(S/'paper.tex').read_text();aux=(pdf/'paper.aux').read_text()
s=raw.replace(r'\OCGtitleblock',r'\maketitle').replace(r'\OCGAIusage',r'\section*{AI Usage}')
s=s.replace(r'coverings\\of','coverings of').replace(r'\Bigl(',r'\left(').replace(r'\Bigr)',r'\right)')
figs=[('fig:sweeps','slope-sweep','slope-sweep','Panel A: three normal directions ordered left to right in their slope row. Panel B: the area between the first and last convex profiles is shaded; three vertical arrows mark the losses at successively sampled slopes.')]
s=s.replace('{slope-sweep.pdf}','{slope-sweep.svg}')
s=re.sub(r'(?m)^\\bibitem',lambda _:'\n'+r'\bibitem',s);result=subprocess.run(['pandoc','-f','latex','-t','html5','--mathml','--standalone','--wrap=none'],input=s,text=True,capture_output=True,check=True)
assert not result.stderr.strip(),result.stderr
d=html.fromstring(result.stdout.encode(),parser=html.HTMLParser(encoding='utf-8'));d.set('lang','en')
def add(p,t,txt=None,**kw):
 q=etree.SubElement(p,t,**kw);q.text=txt;return q
keys=re.findall(r'\\bibitem\{([^}]+)}',raw);nums=dict(re.findall(r'\\bibcite\{([^}]+)}\{([^}]+)}',aux));labels=dict(re.findall(r'\\newlabel\{([^}]+)}\{\{([^}]+)}',aux));assert len(keys)==8 and set(keys)==set(nums) and len(labels)==5
cits=re.findall(r'\\cite(?:\[([^\]]*)\])?\{([^}]+)}',s);spans=d.xpath('//span[@data-cites]');assert len(cits)==len(spans)
for el,(loc,ks) in zip(spans,cits):
 ordered=ks.split(','); assert el.get('data-cites').split()==ordered
 for child in list(el):el.remove(child)
 el.set('class','cite-tag');el.text='[';loc=loc.strip().replace('~','\u00a0').replace(r'\S','§').replace('--','–')
 for i,k in enumerate(ordered):
  link=add(el,'a',nums[k],href='#ref-'+k);link.tail=', ' if i+1<len(ordered) else (', '+loc+']' if loc else ']')
for q in d.xpath('//a[@data-reference-type]'):
 k=q.get('data-reference');assert k in labels and q.get('href')=='#'+k
 q.text='('+labels[k]+')' if q.get('data-reference-type')=='eqref' else labels[k]
bd=d.xpath("//div[@class='thebibliography']")[0];ps=bd.findall('p');assert len(ps)==len(keys)+1 and ps[0].text_content().strip()=='9'
head=etree.Element('h2',id='references');head.text='References';ol=etree.Element('ol')
for k,x in zip(keys,ps[1:]):row=add(ol,'li',id='ref-'+k);row.append(x)
bd.addprevious(head);bd.addprevious(ol);bd.drop_tree()
for x in d.xpath('//h2[@class="unnumbered"]|//h2[@id]'):
 if x.get('id') not in ('references',None):x.tag='h3'
for el in d.xpath("//h1[not(contains(@class,'title'))]"):el.tag='h2'
hd=d.xpath('//header')[0];h1=hd.xpath('./h1')[0];assert h1.text_content()=='Non-dissective plank coverings of a three-dimensional ball'
hd.set('id','reading')
date=hd.xpath("./p[@class='date']")[0];assert date.text=='22 December 2026' and h1.text_content()==d.xpath('//head/title')[0].text_content().strip()
proj=etree.Element('p',{'class':'project'});proj.text='Part of ';add(proj,'a','OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry',href='https://opencombgeo.github.io/');date.addprevious(proj)
ab=hd.xpath('./div[@class="abstract"]')[0];ab.set('id','abstract');nav=etree.Element('nav',{'aria-label':'Article sections'});ab.addnext(nav)
add(nav,'a','Main theorem',href='#main-result');add(nav,'a','Sweep lemma',href='#lem:sweep');add(nav,'a','Covering proof',href='#sweeping-the-directions');add(nav,'a','PDF',href=slug+'.pdf');add(nav,'a','How to cite',href='#citation')
for k,_,stem,alt in figs:
 el=d.get_element_by_id(k);im=el.find('img');assert im is not None;pic=etree.Element('picture')
 add(pic,'source',media='(max-width: 520px)',srcset='slope-sweep-mobile.svg')
 im.addprevious(pic);pic.append(im);im.attrib.clear();im.set('src',stem+'.svg');im.set('alt',alt);cap=el.find('figcaption');cap.text='Figure '+labels[k]+'. '+(cap.text or '')
for el in d.xpath("//div[@class='theorem' or @class='lemma' or @class='corollary']"):
 k=el.get('id');st=el.find('p/strong');assert st is not None and k in labels;st.text=re.sub(r'\d+',labels[k],st.text or '')
math=d.xpath('//math');ds=d.xpath('//math[@display="block"]');assert len(math)>=100 and len(ds)==8 and all(x.find('semantics/annotation') is not None for x in math) and not d.xpath('//merror|//script')
# Set native equation targets using the PDF auxiliary, and provide narrow rows
# at natural clause boundaries. The prose following a formula occurs only once.
for m in ds:
 tex=m.findtext('semantics/annotation'); mt=re.search(r'\\label\{([^}]+)\}',tex or '')
 if not mt:continue
 key=mt[1];m.set('class','eq-single')
 parent=m.getparent();tail=m.tail;m.tail=None;wrapper=etree.Element('span',id=key,attrib={'class':'numbered'});idx=parent.index(m);parent.remove(m);parent.insert(idx,wrapper);wrapper.tail=tail;wrapper.append(m)
 add(wrapper,'span','('+labels[key]+')',attrib={'class':'equation-tag'})
body=d.find('body');main=etree.Element('main',id='content');theorem=d.get_element_by_id('thm:main');theorem.addprevious(etree.Element('span',id='main-result'))
cit=html.fromstring((S/'citation.html').read_bytes(),parser=html.HTMLParser(encoding='utf-8'))
assert len(cit.xpath('.//pre/code'))==2
notice=etree.Element('p',{'class':'cite-context'});notice.text='The PDF above accompanies this reading copy. The citation links below give the intended publication addresses.';cit.xpath('./h2')[0].addnext(notice)
# The standalone reader has no sibling About page; use the canonical URL of the same route.
about=cit.xpath('.//a[@href="https://opencombgeo.github.io/about.html#citation"]');assert len(about)==1
about[0].set('href','https://opencombgeo.github.io/about.html#citation');body.append(cit)
for ch in list(body):main.append(ch)
body.append(main);head=d.find('head');style=head.xpath('./style')[0];style.text=(S/'reader.css').read_text()+'''
*{box-sizing:border-box}body{max-width:49rem}math{max-width:100%}.lemma,.theorem,.corollary{border-left:2px solid #337b71;padding-left:.8rem;margin:1.25rem 0}.ocg-numbered-equation{display:grid;grid-template-columns:minmax(0,1fr) auto;gap:.22rem;align-items:center}.ocg-equation-tag{font-size:.84em}.math-narrow{display:none!important}.proof,.proof p{min-width:0}.refs a{overflow-wrap:anywhere}#citation cite,#citation time{font-style:normal}.article-reader h3{line-height:1.25}
@media(max-width:520px){figure picture{max-width:18.75rem}}'''
style.text+='''#reading{scroll-margin-top:.3rem}.numbered{display:grid;grid-template-columns:minmax(0,1fr) max-content;gap:.22rem;align-items:center;margin:.7rem 0}.numbered math[display=block]{margin:0 auto}.numbered .equation-tag{font-size:.84em;color:#52666b}figure img{height:auto}figure picture{max-width:43rem}#citation p{hyphens:none}@media(max-width:520px){figure picture{max-width:22rem}}'''
# Keep the two nearly full-width short displays on a single line at 320 px.
# Change only their local font on small screens; their MathML and TeX annotation are untouched.
close_to_margin = [q for q in ds if q.findtext('semantics/annotation').lstrip().startswith(("f_i'(x)",'H_K(a,b)='))]
assert len(close_to_margin)==2
for q in close_to_margin:
 q.set('class',((q.get('class') or '')+' short-narrow').strip())
style.text+='@media(max-width:345px){math.short-narrow[display=block]{font-size:.92em}}'
for q in head.xpath('./meta[@name="generator"]'):q.drop_tree()
q=head.xpath('./meta[@name="viewport"]')
if q:q[0].set('content','width=device-width, initial-scale=1')
else:add(head,'meta',name='viewport',content='width=device-width, initial-scale=1')
script=add(body,'script');script.text="""(function(){function reveal(){if(!location.hash)return;const e=document.getElementById(decodeURIComponent(location.hash.slice(1)));if(e){const a=e.closest('details');if(a){a.open=true;requestAnimationFrame(()=>e.scrollIntoView())}}}window.addEventListener('hashchange',reveal);reveal();for(const b of document.querySelectorAll('[data-copy-bibtex]')){const t=document.getElementById(b.dataset.copyBibtex);if(!t||!navigator.clipboard||!navigator.clipboard.writeText)continue;b.hidden=false;b.addEventListener('click',async()=>{try{await navigator.clipboard.writeText(t.textContent);b.textContent='Copied'}catch(e){let r=document.createRange();r.selectNodeContents(t);let s=window.getSelection();s.removeAllRanges();s.addRange(r);b.textContent='Selected'}})}})();"""
body.set('class','article-reader');ids=d.xpath('//@id');assert len(ids)==len(set(ids));assert all(t[1:] in ids for t in d.xpath('//a[starts-with(@href,"#")]/@href'))
assert all(k in ids for k in labels)
for name in ['slope-sweep.svg','slope-sweep-mobile.svg']:
 shutil.copyfile(S/name,out/name)
shutil.copyfile(pdf/'paper.pdf',out/(slug+'.pdf'));(out/'index.html').write_bytes(html.tostring(d,encoding='utf-8',doctype='<!doctype html>').replace(b'</source>',b''));print(len(math),'native expressions,',len(ds),'displays,',len(ids),'anchors, sources',len(keys),'figures',len(figs))
