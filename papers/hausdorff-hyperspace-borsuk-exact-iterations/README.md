# Strict diameter partitions of compact Hausdorff hyperspaces

## Public checkout and reproduction

- [Compiled PDF](../../preprints/hausdorff-hyperspace-borsuk-exact-iterations.pdf) and [native MathML reader](../../reading/hausdorff-hyperspace-borsuk-exact-iterations/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For a compact positive-diameter metric space X, its Hausdorff hyperspace, and any compact intermediate family Y containing every singleton and the full set X, the strict multiple Borsuk numbers admit an exact first-level reduction to the diameter-neighborhood family T_Y. At the second level the full hyperspace K(Y) has a complete diameter join of two isometric diameter-endpoint copies and three individual points. Consequently the first and second numbers are at least b_k(X)+k and 2b_k(X)+3k, with equality for every k if every point of X has at most one diameter neighbor. Fractional values in this regime are 2, 3 and 7, and the classical Hujter–Lángi sphere and ball theorem gives 3k+d−1 and 7k+2d−2 at the first two iterations. The same transfers hold for compact families of convex subsets qualifying as Y, with the full outer hyperspace. Arbitrary further-iteration equalities are not asserted except for full iterations in the diameter-clique equality regime. These are counts of the entire specified spaces, not a universal ambient Borsuk result.

Hyperspace compactness and the singleton embedding are classical. The finite support-pattern exponential cover lift, elementary compact cover extension, weighted covers, and Euclidean sphere base values are prior machinery. Related work on Gromov–Hausdorff geometry and reconstruction, plasticity and dynamical cover amplification is credited separately.

## Reproduction

The LaTeX source is paper.tex, the style is opencombgeo-journal.sty, and the compiled note is paper.pdf. The proof is entirely analytic; it requires no computations or numerical certificates. The figure is a schematic of the explicit complete join, not numerical evidence.

From an extracted archive with Python 3, NumPy, Matplotlib, Pandoc, lxml and a standard LaTeX installation:

    export SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1
    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The figure generator writes both figure-1.pdf and figure-1.png. The reader generator uses the source and LaTeX auxiliary labels to generate native MathML. The integration step invokes the public renderer's math parser and Notes excerpt helper, writing only local sidecar files; no publishing or deployment occurs. card.json, citation.bib, reader.css and index.html form the catalogue metadata, citation and native reader. Integrity checks are in SHA256SUMS.txt and release-manifest.json.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
