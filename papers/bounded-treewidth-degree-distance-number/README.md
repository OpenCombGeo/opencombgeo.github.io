# A finite algebraic distance palette for graphs of bounded treewidth and degree

## Public checkout and reproduction

- [Compiled PDF](../../preprints/bounded-treewidth-degree-distance-number.pdf) and [native MathML reader](../../reading/bounded-treewidth-degree-distance-number/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026  
OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry

This note resolves the ordinary distance-number conjecture of Bakhajian and Feldheim (Section 6, Conjecture 1 of arXiv:1907.13104v2, published in Computational Geometry in 2023). For graphs of treewidth at most k and maximum degree at most Δ, with k, Δ positive integers, a common palette has at most binom(W,2)+(4Δ−1)W² lengths, where W=(k+1)(8Δ−3). The construction draws the whole countable rooted tree of cliques with explicit algebraic role coordinates, and excludes collinearity of every vertex with the endpoints of every nonincident edge. The drawing allows crossings. The new statement is a uniform finite distance palette, not a result on planarity, slopes, faithful nonedge realizations, rational lengths, or optimal palette size. Earlier polynomial drawing and regular-polygon replacement methods and the tree-partition theorem are explicitly credited.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: the complete LaTeX source.
- `paper.pdf`: the compiled article.
- `make_figure.py`: generates both figure files. The first panel is schematic; the second plots the actual first three bags of the construction with D=w=2.
- `verify_example.py`, `example-output.txt`: optional finite, exact-arithmetic sanity check. The analytic proofs of the theorems do not depend on this computation.
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: source-derived article reader with native MathML and standalone citation.
- `card.json`, `integration/note_public_excerpts.json`, `integration/card_math_spans.json`: result card and source-derived Notes integration files.
- `release-manifest.json` and `SHA256SUMS.txt`: exact manuscript and integration inventory and checksums.

Run the optional example using Python 3 alone:

```sh
python3 verify_example.py
```

It works in the power basis of the real number field Q(beta), beta^81=2, with fractions. The finite prefix of the host has 62 vertices and 151 edges; the script checks 9060 edge/third-vertex determinants and counts 9 squared edge lengths. It makes no claim that finite testing proves the infinite theorem.

To reproduce the figures, use Python 3 with Matplotlib:

```sh
SOURCE_DATE_EPOCH=1798416000 python3 make_figure.py
```

With a standard LaTeX installation supporting the packages in the local journal style, compile twice:

```sh
export SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -halt-on-error -interaction=nonstopmode paper.tex
```

Then run `python3 build_reader.py` (requires Pandoc and Python lxml). The integration generator uses the established public OpenCombGeo source-derived MathML and Notes tools:

```sh
python3 build_integration.py /path/to/OpenCombGeo/site/tools
sha256sum -c SHA256SUMS.txt
```

Differences in LaTeX, fonts, or renderer versions may change regenerated file bytes; the checksums identify the distributed version.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
