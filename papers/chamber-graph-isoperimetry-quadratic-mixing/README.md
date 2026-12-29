# Edge isoperimetry and quadratic mixing in chamber graphs and maximum VC classes

## Public checkout and reproduction

- [Compiled PDF](../../preprints/chamber-graph-isoperimetry-quadratic-mixing.pdf) and [native MathML reader](../../reading/chamber-graph-isoperimetry-quadratic-mixing/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev — 29 December 2026. OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry.

## Mathematical result

A two-sided application of the classical shifting and weighted shadow bounds gives the fixed-dimensional edge-isoperimetric order asked by Marc for every maximum VC class, including the chamber graphs of affine hyperplane arrangements in general position. The sparse coefficient is sharp asymptotically along natural integer sizes in straight general-position arrangements. The ordinary lazy nearest-neighbor walk has worst-case order n² log(1/ε) for fixed dimension, with the upper bound in uniform relative error and matching lower bound in total variation on perturbed-grid arrangements.

The exact finite coefficient-one conjecture at positive density is a different question: Left to Solve reported a formal disproof on 26 December 2026, with statement review pending. This note does not verify that Lean proof or establish optimal finite positive-density coefficients, dimension-uniform mixing constants, arbitrary degenerate arrangements, or new general shifting/shadow/evolving-set methods. Earlier convex lower estimates and low-dimensional results are explicitly credited.

## Materials and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: full analytic proof, source and PDF.
- `make_figure.py`: Python source for the deterministic explanatory cone schematic `figure-1.pdf` and `figure-1.png`. Its simple drawing is illustrative, not a proof certificate. The mathematical construction is proved for every dimension and all stated parameters independently of the drawing.
- `index.html`, `reader.css`, `build_reader.py`: standalone native MathML reader and source generator.
- `card.json`, `citation.bib`, `integration/`: exact metadata and manuscript-derived excerpts/spans for the collection.

There is no computational dependence in the proof. To reproduce the schematic use Python 3, Matplotlib and NumPy: `SOURCE_DATE_EPOCH=1798502400 python make_figure.py`. Compile the TeX with pdfLaTeX and the supplied style, running four times to stabilize the cross-references; use `SOURCE_DATE_EPOCH=1798502400 FORCE_SOURCE_DATE=1` for deterministic metadata. Rebuild the native reader with Pandoc, Python and lxml by running `python build_reader.py`. The collection's public tooling uses the inputs in `integration/` for the Notes and reviewed literal math spans. Verify the delivered files against `SHA256SUMS.txt`.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
