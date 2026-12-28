# Finite diameter graphs of polynomial arcs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/polynomial-curve-diameter-critical-pairs.pdf) and [native MathML reader](../../reading/polynomial-curve-diameter-critical-pairs/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For a real nonconstant polynomial map of degree r, every nonzero complex squared-distance level with a stationary parameter is finite; all nonzero double-critical pairs across all levels number at most 4(r−1)^2. The complete compact interval image has at most 2r(r−1)+1 unordered diameter pairs. Its strict Borsuk number is exactly the chromatic number of its finite diameter graph and is at most r+1. The largest possible clique in dimension d is min(d+1,floor((r+3)/2)). The matching construction uses the classical positive quasi-Hermite–Fejér basis at Chebyshev second-kind nodes with endpoints. The exact clique bound is not an exact general extremal chromatic number; no theorem for arbitrary finite samples, rational arcs or unrestricted Borsuk partitions is claimed.

The normal-equation setup, bottleneck degree, Euclidean distance degree, Brooks coloring theorem, and classical interpolation basis are prior work. The new algebraic ingredient is finiteness for every real polynomial parametrization and every nonzero complex squared-distance level, including nonproper and singular parametrizations.

## Reproduction

The LaTeX source is paper.tex, the style is opencombgeo-journal.sty, and the compiled note is paper.pdf. The full proof is analytic and algebraic, using convergent Laurent expansions at infinity and Bézout's theorem; there are no numerical certificates or solver requirements. The figure is an illustration of the explicit cubic interpolation construction for a three-vertex simplex, not evidence from simulation.

From an extracted archive with Python 3, NumPy, Matplotlib, Pandoc, lxml and a standard LaTeX installation:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The figure generator writes both figure-1.pdf and figure-1.png. The reader generator uses the source and LaTeX auxiliary labels to produce native MathML. The integration step invokes the public renderer's math parser and Notes excerpt helper, writing only local sidecar files; no publishing or deployment occurs. card.json, citation.bib, reader.css and index.html form the catalogue metadata, citation and native reader. Integrity checks are in SHA256SUMS.txt and release-manifest.json.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.

