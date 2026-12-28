# Exponential cylindrical partitions and a convexification gap

## Public checkout and reproduction

- [Compiled PDF](../../preprints/euclidean-line-cylinder-exponential-convexification-gap.pdf) and [native MathML reader](../../reading/euclidean-line-cylinder-exponential-convexification-gap/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For Euclidean convex bodies of nonconstant width in dimension n≥5, we prove that the worst minimum number of diameter-reducing cylinders with a common line axis and convex bases is at least ceil(2^((n−1)/2)), with upper exponential rate at most sqrt(1+sqrt(2)). This settles the exponential order for the convex-base convention in Heppes–Kuperberg's 2005 asymptotic problem. The original paper's abstract specifies convex bases, but its formal definition only requires closed cylinders. Our separate same-body theorem shows that the distinction matters: the constructed smooth positively curved bodies requiring exponentially many convex bases have covers by only 2(n−1) arbitrary closed bases. The examples can approach a round ball in C¹ support functions, and an exponential gap holds in any fixed C² neighborhood. We neither assert an exponential lower bound for arbitrary closed bases nor determine the exact exponential rate, and the result does not concern ordinary Borsuk partitions or higher-dimensional cylinder axes.

## Reproduction

The paper supplies complete analytic proofs: smooth support-function construction, optimized-axis compactness and tangent-cone volume obstruction, the explicit rotating-coordinate closed bases, and the radial lens/Jung/spherical-cap upper construction. No numerical experiment, computational certificate or formal proof is necessary. Figure 1 is a schematic of these constraints, not a purported low-dimensional example.

The archive contains `paper.tex`, `opencombgeo-journal.sty`, compiled PDF, reproducible figure PDFs/PNGs, native MathML reader `index.html`/ `reader.css`, `card.json`, `citation.bib`, and the two generated integration sidecars. To reproduce using Python 3, Matplotlib, NumPy, lxml, Pandoc, and a standard LaTeX installation:

    export SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1
    python3 make_figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The last step uses the current public renderer's MathML parser and Notes helper and writes only local integration sidecars. Reader formulas come directly from the same LaTeX source. SHA256SUMS.txt and release-manifest.json record the exact frozen payload hashes and category metadata. Publication is separate from all these local commands.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
