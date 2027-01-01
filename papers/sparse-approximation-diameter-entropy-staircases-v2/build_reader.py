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
# Edition-specific metadata: the live project card can change on later revisions.
slug = "sparse-approximation-diameter-entropy-staircases"
edition = slug + "-v2"
title = "Sparse approximation thresholds for diameter partitions and entropy numbers"
author = "Alexander Tolmachev"
date = "2027-01-01"
project = "OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry"
assert chr(92)+"title{"+title+"}" in source.replace("~"," ") and chr(92)+"author{"+author+"}" in source

preamble = source[source.index(r"\newtheorem"):source.index(r"\title")]
abstract_source = source.split(r"\begin{abstract}", 1)[1].split(r"\end{abstract}", 1)[0]
body_source = source.split(r"\end{abstract}", 1)[1].split(r"\begin{thebibliography}", 1)[0].replace(r"\OCGAIusage", r"\section*{AI Usage}").replace(r"\clearpage", "")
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
    fragment = fragment.replace(r"\notag", "")
    fragment = re.sub(r"\\cite(?:\[([^]]+)\])?\{([^}]+)\}", replace_citation, fragment)
    return subprocess.run(
        ["pandoc", "-f", "latex", "-t", "html5", "--mathml"],
        input=preamble + fragment, text=True, encoding="utf-8",
        stdout=subprocess.PIPE, check=True
    ).stdout.replace("⌀","∅")  # Pandoc maps varnothing to a diameter sign.

def split_alignment(fragment):
    return re.sub(r"\{\\rm ([^{}]+)\}", lambda m:r"\mathrm{"+m.group(1)+"}", fragment)
body_source=split_alignment(body_source)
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
counter=0
for block in doc.xpath(".//div"):
    key = block.get("id")
    head = block.xpath("./p[1]/strong[1]")
    if head and kinds.intersection(block.get("class", "").split()):
        counter+=1
        if key in numbers: assert numbers[key]==str(counter)
        old = head[0].text or ""
        head[0].text = re.sub(r"\d+(?:\.\d+)*(?=\.?\s*$)", str(counter), old)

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
        if element.get("id") not in {"ai-usage","reproducibility"}:
            section += 1
            subsection = 0
            section_label = numbers.get(element.get("id"), str(section))
            element.text = f"{section_label}. " + (element.text or "")
    elif element.tag == "h2":
        element.tag = "h3"
        subsection += 1
        element.text = f"{section_label}.{subsection}. " + (element.text or "")
        subsubsection = 0
    elif element.tag == "h3":
        element.tag = "h4"
        subsubsection += 1
        element.text = f"{section_label}.{subsection}.{subsubsection}. " + (element.text or "")

for cell in doc.xpath(".//mtd[@columnalign][@style]"):
    if cell.get("style").strip("; ") == "text-align: " + cell.get("columnalign"):
        del cell.attrib["style"]

# Fail on missing or duplicate mathematical anchors rather than serving an
# approximate reader. Some Pandoc releases may require a local converter
# adaptation; that is an explicit build-time validation, not a proof change.
for label in source_labels:
    nodes = doc.xpath(".//*[@id=$label]", label=label)
    assert len(nodes) == 1, (label, len(nodes))

main = doc.xpath('.//*[@id="th:intermediate"]')[0]
main.addprevious(etree.Element("span", id="main-theorem-anchor"))
# Preserve the manuscript caption and its MathML; serve the matching raster.
art, = doc.xpath(".//figure")
pic, = art.xpath('./embed[@src="figure-1.pdf"]|./img[@src="figure-1.pdf"]')
pic.tag="img"
pic.set("src","figure-1.png")
pic.set("alt",'Exact normalized Euclidean simplex diameter levels and the limiting entropy-number staircase.')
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
pdf_url = "https://opencombgeo.github.io/preprints/" + edition + ".pdf"
citation = (
    '<h2 id="citation">How to cite</h2><p>' + H.escape(author) + ', '
    + H.escape(title) + ', <a href="https://opencombgeo.github.io/">'
    + H.escape(project) + '</a>, January 1, 2027 · v2. '
    + '<a href="' + H.escape(pdf_url) + '">' + H.escape(pdf_url) + '</a>.</p>'
    + '<details><summary>BibTeX</summary><pre>' + H.escape(bib) + '</pre></details>'
)
page = ('<!doctype html>\n<html lang="en"><head><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width, initial-scale=1">'
        '<meta name="author" content="' + H.escape(author) + '">'
        '<meta name="dcterms.date" content="' + H.escape(date) + '">'
        '<title>' + H.escape(title) + '</title><style>' + css + '</style>'
        '<link rel="stylesheet" href="../../assets/math-typography.css">'
        '<script src="../../assets/math-reading.js" defer></script>'
        '</head><body class="article-reader"><main id="content">'
        '<header id="reading"><nav aria-label="Article sections">'
        '<a href="../../notes/' + slug + '/">Result overview</a>'
        '<a href="../../preprints/' + edition + '.pdf">PDF</a>'
        '<a href="#main-theorem-anchor">Main result</a><a href="#citation">How to cite</a>'
        '</nav><h1 class="title">' + H.escape(title) + '</h1>'
        '<p class="author">' + H.escape(author) + '</p>'
        '<p class="project">Part of <a href="https://opencombgeo.github.io/">' + H.escape(project) + '</a></p>'
        '<p class="date">1 January 2027 · v2 (first published 28 December 2026)</p>'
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
# The source uses a typeset middle dot between the date and edition.
assert r"\date{1 January 2027 $\cdot$ v2 (first published 28 December 2026)}" in source
original = re.findall(r"\$(.*?)\$|\\\[(.*?)\\\]|\\begin\{equation\}(.*?)\\end\{equation\}|(\\begin\{align\*\}.*?\\end\{align\*\})|(\\begin\{multline\*\}.*?\\end\{multline\*\})", split_alignment(source).split(r"\begin{document}", 1)[1], re.S)
normalized = lambda x: ' '.join(x.split())
a1=[normalized(''.join(f)) for f in original]; a2=[normalized(a) for a in rendered.xpath('//math//annotation/text()')]
def expand(x):
    x=x.replace('{align*}','{aligned}').replace('{multline*}','{gathered}')
    x=re.sub(r"\\R(?![a-zA-Z])",lambda m:r"\mathbb R",x)
    x=re.sub(r"\\abs\{((?:[^{}]|\{[^{}]*\})*)\}",lambda m:r"\left|"+m.group(1)+r"\right|",x)
    x=re.sub(r"\\norm\{((?:[^{}]|\{[^{}]*\})*)\}",lambda m:r"\left\|"+m.group(1)+r"\right\|",x)
    return x
diff=[(i,x,y) for i,(x,y) in enumerate(zip(map(expand,a1),a2,strict=True)) if x!=y]
assert not diff,diff[:30]
statements=re.findall(r"\\begin\{(definition|theorem|lemma|proposition|corollary)\}",source)
from collections import Counter
counts=Counter()
expected=[]
for k in statements:
    group='theorem'
    counts[group]+=1
    expected.append(k.title()+" "+str(counts[group]))
actual=[a.text_content() for a in rendered.xpath('//div/p[1]/strong[1]') if a.text_content().split()[0].lower() in kinds]
assert actual==expected,(actual,expected)
assert [a.text_content() for a in rendered.xpath('//*[@class="equation-tag"]')]==[f"({i})" for i in range(1,1+split_alignment(source).count(r"\begin{equation}"))]
assert not rendered.xpath('//merror')
plain="".join(rendered.xpath("//body//text()[not(ancestor::annotation) and not(ancestor::pre)]"))
# Backslash is also the MathML set difference operator.
nonmath="".join(rendered.xpath("//body//text()[not(ancestor::math) and not(ancestor::pre)]"))
assert not re.search(r"\\[A-Za-z]|\$|\?\?",nonmath)
assert not rendered.xpath("//math//mtext[contains(.,'\\')]")
assert (root / "figure-1.png").is_file()
(root / "index.html").write_text(page, encoding="utf-8")
