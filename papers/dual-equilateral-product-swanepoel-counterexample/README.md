# Simultaneously large equilateral sets in dual normed spaces

## Public checkout and reproduction

- [Compiled PDF](../../preprints/dual-equilateral-product-swanepoel-counterexample.pdf) and [native MathML reader](../../reading/dual-equilateral-product-swanepoel-counterexample/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

Swanepoel's Conjecture 6 proposes a uniform bound e(X)e(X*) ≤ 2^{d+o(d)} in real dimension d. We disprove it for every sufficiently large integer d: a rational polyhedral norm has e(X) ≥ (1−4 exp(−7d/1040))2^d and e(X*) ≥ 2^{d/16}. With one extra dimension D=d+1, an acute perturbation and strictly exposed reciprocal supports give analytic unit spheres of everywhere positive curvature in both spaces, with e(X) ≥ (1−4 exp(−77(D−1)/26000))2^{D−1} and e(X*) ≥ 2^{(D−1)/16}. Both constructions yield counterexamples in any fixed arbitrarily small Banach–Mazur neighborhood of the maximum norm, with the separate quantitative bounds given in the paper. We do not settle the weaker proposed upper bound o(4^d), or claim the optimal exponential product rate, exact finite equilateral maxima, maximal-equilateral-set results, or a curvature lower bound uniform in dimension. The old balanced binary-code and difference-hull methods, exponential strictly convex construction, acute cube perturbation and convex interpolation are credited precisely.

## Reproduction

The proof is analytic and uses deterministic existence arguments. No numerical experiment, computational certificate or formal proof is needed or claimed. The figure of retained cube vertices and reciprocal supporting points is schematic, not a purported low-dimensional counterexample.

The archive contains `paper.tex`, `opencombgeo-journal.sty`, the compiled PDF, figure PDF and PNG, native MathML reader (`index.html`, `reader.css`), metadata (`card.json`), citation (`citation.bib`) and integration sidecars. To reproduce using Python 3, Matplotlib, lxml, Pandoc and a standard LaTeX installation:

    export SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1
    python3 make_figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The last step uses the current public renderer's math parser and Notes excerpt helper and only writes local sidecar files. All formulas in the native reader come directly from the same LaTeX source. `SHA256SUMS.txt` and `release-manifest.json` specify the frozen payload integrity and category metadata. Publication is separate from these local commands.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
