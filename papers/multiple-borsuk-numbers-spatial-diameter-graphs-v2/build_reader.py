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
slug, title, author, date = ('multiple-borsuk-numbers-spatial-diameter-graphs', 'Multiple Borsuk Numbers and Dihedral Symmetry in Three Dimensions', 'Alexander Tolmachev', '2027-01-01')
edition=slug+'-v2'
project = "OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry"
assert title in source and "31 December 2026" in source and "1 January 2027" in source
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
    fragment = fragment.replace(r"\notag", "")
    for term in ('odd','tail','head','finite'):
        fragment=fragment.replace(r'{\rm '+term+'}', r'\mathrm{'+term+'}')
    fragment = re.sub(r"\\cite(?:\[([^]]+)\])?\{([^}]+)\}", replace_citation, fragment)
    return subprocess.run(
        ["pandoc", "-f", "latex", "-t", "html5", "--mathml"],
        input=preamble + fragment, text=True, encoding="utf-8",
        stdout=subprocess.PIPE, check=True
    ).stdout

doc = html.fragment_fromstring(convert(body_source), create_parent="div")

# LaTeX labels are the single source of truth for equation, statement, and
# figure numbers. Retain the MathML subtree and place its number beside it.
for math in doc.xpath('.//*[local-name()="math"][@display="block"]'):
    annotations = math.xpath('.//*[local-name()="annotation"]')
    if not annotations:
        continue
    labels = re.findall(r"\\label\{([^}]+)\}", annotations[0].text or "")
    starred = r"\tag{*}" in (annotations[0].text or "")
    if not labels and not starred:
        continue
    if starred:
        assert not labels
        label = "eq:pressure-bound"
        number = "*"
    else:
        label = labels[0]
        assert label in numbers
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

alt = 'A wheel with a five-vertex rim and the subdivision of one quadrangular face into a five-by-five grid.'
for figure in doc.xpath(".//figure"):
    if figure.get("id") == "fig:grid":
        media = figure.xpath('.//embed[@src] | .//img[@src]')
        assert len(media) == 1
        old = media[0]
        assert old.get("src").endswith("figure-1.pdf")
        image = etree.Element("img", src="figure-1.png", alt=alt)
        image.tail = old.tail
        old.getparent().replace(old, image)
        caption = figure.find("figcaption")
        if caption is not None:
            caption.text = "Figure " + numbers["fig:grid"] + ". " + (caption.text or "")

for tbl in doc.xpath(".//div[@id]/table"):
    key=tbl.getparent().get("id")
    if key in numbers:
        caption=tbl.find("caption")
        if caption is not None:
            caption.text = "Table " + numbers[key] + ". " + (caption.text or "")

for cell in doc.xpath(".//mtd[@columnalign][@style]"):
    if cell.get("style").strip("; ") == "text-align: " + cell.get("columnalign"):
        del cell.attrib["style"]

# Fail on missing or duplicate mathematical anchors rather than serving an
# approximate reader. Some Pandoc releases may require a local converter
# adaptation; that is an explicit build-time validation, not a proof change.
for label in source_labels:
    nodes = doc.xpath(".//*[@id=$label]", label=label)
    assert len(nodes) == 1, (label, len(nodes))

main = doc.xpath('.//*[@id="main"]')[0]
main.addprevious(etree.Element("span", id="main-theorem-anchor"))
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
        '<a href="../../verification/multiple-borsuk-numbers-spatial-diameter-graphs-v2.zip">Verification package</a><a href="#main-theorem-anchor">Main results</a><a href="#citation">How to cite</a>'
        '</nav><h1 class="title">' + H.escape(title) + '</h1>'
        '<p class="author">' + H.escape(author) + '</p>'
        '<p class="project">Part of <a href="https://opencombgeo.github.io/">' + H.escape(project) + '</a></p>'
        '<p class="date">1 January 2027 · v2 (first published 31 December 2026)</p>'
        '<div class="abstract"><p class="abstract-title">Abstract</p>' + abstract + '</div></header>'
        '<div class="article-reader-body reading-body">' + body + reference_html + citation + '</div></main></body></html>\n')

rendered = html.fromstring(page)
ids = rendered.xpath("//*[@id]/@id")
assert len(ids) == len(set(ids)), "Duplicate anchors."
assert rendered.xpath('//*[local-name()="math"]'), "Expected native MathML."
assert not rendered.xpath('//span[contains(concat(" ",normalize-space(@class)," ")," math ")]'), "Unconverted math."
for link in rendered.xpath("//a[starts-with(@href,'#')]/@href"):
    assert link[1:] in ids, link
# Reader completeness: match ordered source formulae, statements and references.
main_source=source.split(r"\begin{document}",1)[1]
formulas=re.findall(r"\$(.*?)\$|\\\[(.*?)\\\]|\\begin\{equation\}(.*?)\\end\{equation\}|(\\begin\{align\*\}.*?\\end\{align\*\})", main_source, re.S)
def normalize(s):
    for term in ('odd','tail','head','finite'):
        s=s.replace(r'{\rm '+term+'}', r'\mathrm{'+term+'}')
    return ' '.join(s.replace(r'\notag','').replace('{align*}','{aligned}').split())
original=[normalize(''.join(f)) for f in formulas]
converted=[' '.join(t.split()) for t in rendered.xpath('//math//annotation/text()')]
diff=[(i,x,y) for i,(x,y) in enumerate(zip(original,converted)) if x!=y]
assert len(original)==len(converted) and not diff,(len(original),len(converted),diff[:5])
statements=re.findall(r"\\begin\{(definition|theorem|lemma|proposition|corollary)\}",source)
expected=[k.title()+" "+str(i) for i,k in enumerate(statements,1)]
actual=[a.text_content() for a in rendered.xpath('//div/p[1]/strong[1]') if a.text_content().split()[0].lower() in kinds]
assert actual==expected,(actual,expected)
assert not rendered.xpath('//merror')
nonmath="".join(rendered.xpath("//body//text()[not(ancestor::math) and not(ancestor::pre)]"))
assert not re.search(r"\\[A-Za-z]|\$|\?\?",nonmath)
assert not rendered.xpath("//math//mtext[contains(.,'\\')]")
assert len(reference_numbers)==source.count(r"\bibitem{")
assert len(rendered.xpath("//img[@src='figure-1.png']"))==1
assert pdf_url in bib and "2027" in bib and title in bib
print('MathML',len(original),'statements',len(statements),'references',len(references),'anchors',len(ids))
assert (root / "figure-1.png").is_file()
(root / "index.html").write_text(page, encoding="utf-8")
