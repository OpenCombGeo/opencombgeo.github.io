# Exponentially large strictly antipodal families and universal diameter graphs in a fixed smooth norm

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

Every acute set of r points in R^d (d≥2) lifts to a strictly antipodal family of r nontrivial compact analytic arcs in R^(d+1). Every strictly antipodal finite set admits the analogous lift in two extra dimensions. In each resulting space there is one norm with a smooth positively curved unit sphere and one compact countable set of diameter one in which every countable r-colorable graph having an edge occurs as an induced diameter graph. The copy itself need not be compact; its diameter is exactly one. Countable here includes finite. In dimension D≥3 the acute-set lower bound supplies r≥2^(D−2)+1 and the classical antipodal-set bound gives the optimal exponential base 2. This does not determine the exact maximum number of parts, the multiplicative asymptotic constant, arbitrary uncountable graph realizations, or the Euclidean Borsuk number.

The argument is analytic. The analytic arc lift and exponentially large fixed-norm universality are the contributions; finite acute sets, whole-flat antipodal constructions, smooth convex interpolation, the universal-graph extension mechanism and radial bump constructions are credited to earlier work in the manuscript. The figure illustrates the skew-symmetric lift of an equilateral triangle; the dotted pair is not asserted to be a Euclidean diameter or computational evidence for the proof.

## Contents and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled eight-page manuscript.
- `code/make_figure.py`, `figure-1.png`: reproducible illustration and preview image.
- `index.html`, `reader.css`, `build_reader.py`: full reading edition with native MathML, and its generator.
- `card.json`, `citation.bib`: collection card metadata and citation.
- `integration/`, `build_integration.py`: literal math spans, exact reader-derived Notes excerpts and adapter manifest.

First verify the distributed files with `sha256sum -c SHA256SUMS.txt`. To regenerate, run the following from the extracted directory with Python 3, NumPy, Matplotlib, lxml, Pandoc, and a standard TeX Live installation (including the Latin Modern fonts and AMS, hyperref, geometry, microtype and graphics packages):

```sh
python3 code/make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
python3 build_integration.py /path/to/compatible/OpenCombGeo/site/tools
```

The paper and illustration are self-contained; the reading edition uses shared site assets. The integration generator additionally needs the canonical collection tools from a compatible site checkout, supplied as its command-line argument. The package does not deploy the site. PDF metadata and compression can differ with the TeX distribution; the checked appearance and content are what matter.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
