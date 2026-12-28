# Unit distances and diameters in Korányi Heisenberg groups

## Public checkout and reproduction

- [Compiled PDF](../../preprints/heisenberg-koranyi-lenz-density.pdf) and [native MathML reader](../../reading/heisenberg-koranyi-lenz-density/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For every fixed integer n ≥ 1, the leading coefficients of both maximum pair counts, unit-distance pairs and diameter pairs among N distinct points of the Korányi Heisenberg group, are exactly (1−1/n)/2 after division by N². The central result is a multipartite obstruction: if r ≥ 2 disjoint classes each contain at least 4·7^(2n)+1 distinct points, and every cross-class distance is one, then r ≤ n. There is no restriction on within-class distances in this exclusion. For n ≥ 2, the matching balanced configurations use orthogonal complex coordinate arcs at height zero with within-class distances strictly less than one.

The polynomial null-lift tensor and its inertia, together with the lift of infinity, are known from Jiang–Cai–Yu's equilateral theorem. Each large class is enlarged using its affine lift to an infinite compact real algebraic set, by Milnor's old component bound. The classical Puiseux endpoint fact excludes injective polynomial projection of this set into a line. Each direction space must therefore have at least two negative directions, and the nonzero null vector at infinity accounts for an additional negative direction in the orthogonal complement. Erdős–Stone gives the leading pair counts from this exact exclusion. For n = 1, the explicit exclusion of K_{197,197} and the existing Fox–Pach–Sheffer–Suk–Zahl semi-algebraic incidence theorem yield O_ε(N^(3/2+ε)) for each ε>0. This latter corollary is not a new incidence method.

The paper makes no claim to a new equilateral dimension, an optimal n=1 exponent, an exact finite value, a second-order term, a stability classification, a chromatic or Borsuk number, or a corresponding result for other Carnot metrics.

## Files and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled manuscript.
- `figure-1.png`, `make_figure.py`: analytic construction schematic; the proof uses no computational certificate.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reader and generator.
- `card.json`, `citation.bib`: card metadata and citation.
- `integration/`, `build_integration.py`: reviewed literal math spans and exact reader-derived Notes excerpts.

Rebuild the figure with `SOURCE_DATE_EPOCH=1798416000 python3 make_figure.py` (Matplotlib). Compile `paper.tex` twice with `pdflatex -interaction=nonstopmode -halt-on-error`. Use `SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1` for deterministic PDF metadata. Run `python3 build_reader.py` (Pandoc and lxml), then `python3 build_integration.py PATH_TO_SITE_TOOLS` using the canonical OpenCombGeo site tools. Verify the payload using `SHA256SUMS.txt`. This package does not deploy the site.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
