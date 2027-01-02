"""Generate the native-MathML reader from the reviewed manuscript.

Run from the normal author source directory after successful LaTeX compilation.
This is source code only; the rendered HTML must be checked before release.
"""
from pathlib import Path
import html as H
import json
import re
import shutil
import subprocess
from lxml import etree, html

root = Path(__file__).resolve().parent
source = (root / "paper.tex").read_text(encoding="utf-8")
slug = 'two-distance-borsuk-integral-ratios-dimensions-five-eight'
title = "Borsuk's conjecture for two-distance sets: the ratio 1:√2 and dimensions up to thirteen"
author = 'Alexander Tolmachev'
date = '2027-01-02'
project = "OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry"
assert date == "2027-01-02"
assert title

preamble = source[source.index(r"\newtheorem"):source.index(r"\title")]
abstract_source = source.split(r"\begin{abstract}", 1)[1].split(r"\end{abstract}", 1)[0]
body_source = source.split(r"\end{abstract}", 1)[1].split(r"\begin{thebibliography}", 1)[0].replace(r"\OCGAIusage", r"\section*{AI Usage}")
bib_source = re.split(r"\\begin\{thebibliography\}\{\d+\}", source, maxsplit=1)[1].split(r"\end{thebibliography}", 1)[0]
references = re.findall(r"\\bibitem\{([^}]+)\}\s*(.*?)(?=\\bibitem|\Z)", bib_source, re.S)
reference_numbers = {key: i for i, (key, _) in enumerate(references, 1)}
aux = (root / "paper.aux").read_text(encoding="utf-8")
numbers = dict(re.findall(r"\\newlabel\{([^}]+)\}\{\{([^}]+)\}", aux))
numbers = {key: value.lstrip("{") for key, value in numbers.items()}
source_labels = re.findall(r"\\label\{([^}]+)\}", source)
assert len(source_labels) == len(set(source_labels))
assert set(source_labels) <= set(numbers), "Compile the manuscript again."

def replace_citation(match):
    locator, keys = match.groups()
    links = []
    for key in keys.split(","):
        key = key.strip()
        number = str(reference_numbers[key])
        content = number + (", " + locator if locator else "")
        links.append(r"\href{#ref-" + key + "}{" + content + "}")
    return "[" + "; ".join(links) + "]"

def convert(fragment):
    fragment = fragment.replace(r"\qedhere", "")
    fragment = re.sub(r"\\cite(?:\[([^]]+)\])?\{([^}]+)\}", replace_citation, fragment)
    result = subprocess.run(
        ["pandoc", "-f", "latex", "-t", "html5", "--mathml"],
        input=preamble + fragment, text=True, encoding="utf-8",
        stdout=subprocess.PIPE, check=True
    ).stdout.replace("⌀","∅")  # Pandoc maps varnothing to a diameter sign.

    return result

# Give each row of the single numbered alignment its own accessible target.
def rows(m):
    return "\n".join(r"\begin{equation}"+row.replace("&","")+r"\end{equation}" for row in m[1].split(r"\\"))
body_source = re.sub(r"\\begin\{align\}(.*?)\\end\{align\}",rows,body_source,flags=re.S)
body_source = body_source.replace(r"\begin{equation*}\tag{H}",r"\begin{equation}").replace(r"\end{equation*}",r"\end{equation}")
doc = html.fragment_fromstring(convert(body_source), create_parent="div")


# LaTeX labels are the single source of truth for equation, statement, and
# figure numbers. Retain the MathML subtree and place its number beside it.
for math in doc.xpath('.//*[local-name()="math"][@display="block"]'):
    annotations = math.xpath('.//*[local-name()="annotation"]')
    if not annotations:
        continue
    labels = re.findall(r"\\label\{([^}]+)\}", annotations[0].text or "")
    if not labels:
        continue
    label, = labels
    number = numbers[label]
    parent = math.getparent()
    holder = etree.Element("span", id=label, attrib={"class": "numbered"})
    trailing = math.tail
    math.tail = None
    parent.replace(math, holder)
    holder.append(math)
    holder.tail = trailing
    tag = etree.SubElement(holder, "span", attrib={"class": "equation-tag"})
    tag.text = "(" + number + ")"

kinds = {"definition", "theorem", "lemma", "corollary", "proposition"}
for block in doc.xpath(".//div[@id]"):
    key = block.get("id")
    head = block.xpath("./p[1]/strong[1]")
    if key in numbers and head and kinds.intersection(block.get("class", "").split()):
        old = head[0].text or ""
        head[0].text = re.sub(r"\d+(?:\.\d+)*(?=\.?\s*$)", numbers[key], old)

# All numbered statements share one counter.
blocks = [q for q in doc.xpath(".//div[@class]") if kinds.intersection(q.get("class").split())]
assert len(blocks)==9
for i,block in enumerate(blocks,1):
    if block.get("id") in numbers: assert numbers[block.get("id")]==str(i)
    head,=block.xpath("./p[1]/strong[1]")
    head.text=block.get("class").split()[0].capitalize()+" "+str(i)
for anchor in doc.xpath(".//a[@data-reference-type]"):
    key = anchor.get("data-reference")
    number = numbers[key]
    anchor.text = "(" + number + ")" if anchor.get("data-reference-type") == "eqref" else number
    anchor.set("href", "#" + key)

# No numbering for the disclosure. For ordinary headings, preserve any
# embedded links or math children while adding the section prefix.
section = subsection = 0
section_label = "0"
for element in list(doc):
    if element.tag == "h1":
        element.tag = "h2"
        if element.get("id") not in {"ai-usage","reproducibility","further-questions"}:
            section += 1
            subsection = 0
            section_label = numbers.get(element.get("id"), str(section))
            element.text = f"{section_label}. " + (element.text or "")
    elif element.tag == "h2":
        element.tag = "h3"
        subsection += 1
        element.text = f"{section}.{subsection}. " + (element.text or "")
    elif element.tag == "h4":
        element.tag = "h3"

table,=doc.xpath('.//table')
cap,=table.xpath('./caption')
cap.text='Table 1. '+(cap.text or '')
rows=table.xpath('.//tr')
assert len(rows)==10
for tr in rows[:2]:
    for c in tr: c.tag='th'
assert [c.text_content().strip() for c in rows[0]]==['','','','Ordinary','Spherical']
for c in rows[0][-2:]: c.set('colspan','2')
for i,tr in enumerate(rows[2:],1):
    assert [int(c.text_content()) for c in tr]==[int(x) for x in next(l for l in source.splitlines() if l.startswith(str(i)+' & ')).rstrip(chr(92)).split('&')]
for cell in doc.xpath(".//mtd[@columnalign][@style]"):
    if cell.get("style").strip("; ") == "text-align: " + cell.get("columnalign"):
        del cell.attrib["style"]

# Fail on missing or duplicate mathematical anchors rather than serving an
# approximate reader. Some Pandoc releases may require a local converter
# adaptation; that is an explicit build-time validation, not a proof change.
for label in source_labels:
    nodes = doc.xpath(".//*[@id=$label]", label=label)
    assert len(nodes) == 1, (label, len(nodes))

main = doc.xpath('.//*[@id="th:fixed"]')[0]
main.addprevious(etree.Element("span", id="main-theorem-anchor"))
# Preserve the manuscript caption and its MathML; serve the matching raster.
art, = doc.xpath(".//figure")
pic, = art.xpath('./embed[@src="figure-1.pdf"]|./img[@src="figure-1.png"]')
pic.tag="img"
pic.set("src","figure-1.png")
pic.set("alt","Four complementary pairs of four-bit patterns, with filled circles denoting ones.")
cap, = art.xpath("./figcaption")
cap.text="Figure 1. "+(cap.text or "")
body = "".join(html.tostring(child, encoding="unicode", method="html") for child in doc)
abstract = convert(abstract_source)
reference_html = '<h2 id="references">References</h2><ol>' + "".join(
    '<li id="ref-' + H.escape(key) + '">' + convert(fragment) + "</li>"
    for key, fragment in references
) + "</ol>"
css = (root / "reader.css").read_text(encoding="utf-8")
bib = (root / "citation.bib").read_text(encoding="utf-8")
pdf_url = "https://opencombgeo.github.io/preprints/" + slug + "-v2.pdf"
collection = '@misc{tolmachev-2026-opencombgeo,\n  title = {{'+project+'}},\n  editor = {Tolmachev, Alexander},\n  year = {2026},\n  url = {https://opencombgeo.github.io/}\n}'
citation = (
    '<h2 id="citation">How to cite</h2><p>' + H.escape(author) + ', '
    + H.escape(title) + ', <a href="https://opencombgeo.github.io/">'
    + H.escape(project) + '</a>, v2, 2 January 2027. '
    + '<a href="' + H.escape(pdf_url) + '">' + H.escape(pdf_url) + '</a>.</p>'
    + '<details><summary>Standalone BibTeX</summary><pre>' + H.escape(bib) + '</pre></details>'
    + '<details><summary>Collection BibTeX</summary><pre>' + H.escape(collection) + '</pre></details>'
)
page = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<meta name="author" content="' + H.escape(author) + '">'
        '<meta name="dcterms.date" content="' + H.escape(date) + '">'
        '<title>' + H.escape(title) + '</title><style>' + css + '</style>'
        '<link rel="canonical" href="https://opencombgeo.github.io/reading/' + slug + '-v2/"><link rel="stylesheet" href="../../assets/math-typography.css">'
        '<script src="../../assets/math-reading.js" defer></script>'
        '</head><body class="article-reader"><main id="content">'
        '<header id="reading"><nav aria-label="Article sections">'
        '<a href="../../notes/' + slug + '/">Result overview</a>'
        '<a href="../../preprints/' + slug + '-v2.pdf">PDF</a>'
        '<a href="#main-theorem-anchor">Main results</a><a href="#sec:finite">Finite verification</a><a href="../../verification/' + slug + '-v2.zip">Verification</a><a href="#citation">How to cite</a>'
        '</nav><h1 class="title">' + H.escape(title) + '</h1>'
        '<p class="author">' + H.escape(author) + '</p>'
        '<p class="project">Part of <a href="https://opencombgeo.github.io/">' + H.escape(project) + '</a></p>'
        '<p class="date">2 January 2027 · v2 (first published 28 December 2026)</p>'
        '<div class="abstract"><p class="abstract-title">Abstract</p>' + abstract + '</div></header>'
        '<div class="article-reader-body reading-body">' + body + reference_html + citation + '</div></main></body></html>\n')

rendered = html.fromstring(page)
ids = rendered.xpath("//*[@id]/@id")
assert len(ids) == len(set(ids)), "Duplicate anchors."
assert rendered.xpath('//*[local-name()="math"]'), "Expected native MathML."
assert not rendered.xpath('//span[contains(concat(" ",normalize-space(@class)," ")," math ")]'), "Unconverted math."
for link in rendered.xpath("//a[starts-with(@href,'#')]/@href"):
    assert link[1:] in ids, link
# Every source formula, in order, must have a matching annotation.
original = re.findall(r"\$(.*?)\$|\\\[(.*?)\\\]|(\\begin\{align\*\}.*?\\end\{align\*\})|\\begin\{equation\}(.*?)\\end\{equation\}", abstract_source+body_source+bib_source, re.S)
def normalized(x):
    for key,value in re.findall(r"\\newcommand\{(\\\w+)\}\{(.*)\}",preamble):
        x=re.sub(re.escape(key)+r'(?![A-Za-z])',lambda _:value,x)
    return "".join(x.replace("{align*}","{aligned}").replace(r'\qedhere','').split())
aa=[normalized(''.join(f)) for f in original]
bb=[normalized(a) for a in rendered.xpath('//math//annotation/text()')]
assert aa==bb,(len(aa),len(bb),[(i,x,y) for i,(x,y) in enumerate(zip(aa,bb)) if x!=y][:3])
nonmath="".join(rendered.xpath("//body//text()[not(ancestor::math) and not(ancestor::pre)]"))
assert not re.search(r"\\[A-Za-z]|\$|\?\?",nonmath)
assert rendered.xpath("//a[@data-reference]/@data-reference")==re.findall(r"\\(?:eqref|ref)\{([^}]+)\}",source)
assert rendered.xpath("//li[@id]/@id")==["ref-"+key for key in reference_numbers]
assert rendered.xpath("//li[@id]//a/@href")==[x.replace(r"\#","#") for x in re.findall(r"\\(?:href|url)\{([^}]+)\}",bib_source)]
assert rendered.xpath("//a[starts-with(@href,'#ref-')]/@href")==["#ref-"+k.strip() for group in re.findall(r"\\cite(?:\[[^]]+\])?\{([^}]+)\}",source) for k in group.split(",")]
assert rendered.xpath("//*[@id='th:fixed']/p[1]/strong[1]/text()")==["Theorem 1"]
print("MathML",len(aa),"formulas",len(source_labels),"labels")
assert not rendered.xpath('//merror')
assert (root / "figure-1.png").is_file()
(root / "index.html").write_text(page, encoding="utf-8")
