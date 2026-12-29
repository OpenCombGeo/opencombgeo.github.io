# Bounded Expected Degree After Deleting the Supporting Circles of a Spherical Chamber

## Public checkout and reproduction
- [Compiled PDF](../../preprints/goaoc-second-layer-arrangement-bounded-expectation.pdf) and [native MathML reader](../../reading/goaoc-second-layer-arrangement-bounded-expectation/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory to generate the illustrative two-panel figure.
- The complete article archive also contains the reader and local integration sidecars; these assembly files need not appear in the public article directory.

Alexander Tolmachev, 29 December 2026.

Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

This article answers Goaoc's Problem 8 in the 2024 Oberwolfach Report on Open Problems in Discrete Geometry. It gives the optimal constant order of the expected degree of the residual chamber after deletion of the supporting circles of a uniformly chosen chamber. A labeled planar order-type interpretation follows from Goaoc and Welzl's earlier duality. The bound is analytic; no numerical optimization, computer-search certificate, or Lean proof is used. It is not a determination of the exact optimal constant and does not concern higher dimensions, repeated deletion steps, general pseudolines, or unlabeled order types.

## Contents and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: standalone LaTeX manuscript.
- `paper.pdf`: compiled manuscript.
- `make_figure.py`: reproducible geometric schematic.
- `figure-1.png`, `reader.css`, `index.html`: native MathML reader and illustration.
- `card.json`, `citation.bib`, `build_reader.py`, `build_integration.py`, `integration/`: metadata and reader integration.
- `checks/paper.aux`, `SHA256SUMS.txt`, and `release-manifest.json`: author archive reproducibility records.

From a clean source directory with a standard TeX Live installation, Python 3, Matplotlib, Pandoc, and lxml, first generate the illustrative figure and then compile the paper:

```sh
export SOURCE_DATE_EPOCH=1798502400
export FORCE_SOURCE_DATE=1
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The reader builder requires a fresh `paper.aux` from compilation. The integration helper takes the public collection's tools directory as its argument and creates exact excerpt and literal-span sidecars from the reader. These local reproduction steps do not change or publish the collection. All mathematical results are proved analytically in the manuscript. The figure is illustrative and not a separate verification certificate.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
