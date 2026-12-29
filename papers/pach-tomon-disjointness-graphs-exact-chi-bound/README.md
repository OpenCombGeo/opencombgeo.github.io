# The Exact Chromatic Bound for Disjointness Graphs of x-Monotone Curves

Alexander Tolmachev, 29 December 2026.

Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

The paper answers Pach–Tomon Problem 27. For every positive integer k the maximum chromatic number of the disjointness graph of a finite family of x-monotone curves of clique number k is k(k+1)^2(k+2)/12. The upper bound also holds for compact connected vertically convex planar sets and is exact over that broader class. The matching lower construction is due to Pach and Tomon. The proof combines the old aboveness acyclicity lemma and their old chain-length decomposition. There is no claim of a matching lower bound for fully convex sets or a sharp homogeneous-set Ramsey exponent.

## Public checkout and reproduction

- [Compiled PDF](../../preprints/pach-tomon-disjointness-graphs-exact-chi-bound.pdf) and [native MathML reader](../../reading/pach-tomon-disjointness-graphs-exact-chi-bound/index.html).
- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` are the standalone LaTeX source. `make_figure.py` reproduces the figure in PDF and PNG.
- `build_reader.py`, `reader.css`, `index.html`, `card.json`, and `citation.bib` specify the reader and metadata.
- In the complete author archive, `build_integration.py` and `integration/` contain the reproducible local Notes excerpts and card-rendering sidecars. `checks/paper.aux`, `SHA256SUMS.txt`, and `release-manifest.json` record the exact artifact assembly.

With Python 3, Matplotlib, TeX Live, Pandoc, and lxml installed, run in a clean source directory:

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

The mathematical proof is fully analytical; the figure is illustrative and does not constitute a numerical certificate. If needed, use `python3 build_integration.py PATH/TO/OpenCombGeo/tools` with the corresponding collection tools to reproduce the integration sidecars. No external service or catalogue needs to be changed. Matplotlib and TeX versions can affect byte-level layout.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
