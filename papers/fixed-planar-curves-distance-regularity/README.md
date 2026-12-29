# Equal-distance incidences on fixed planar curves: the regularity threshold between C² and C¹,¹

## Public checkout and reproduction

- [Compiled PDF](../../preprints/fixed-planar-curves-distance-regularity.pdf) and [native MathML reader](../../reading/fixed-planar-curves-distance-regularity/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev — 29 December 2026. OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry.

## Mathematical result

Any two fixed finite unions of compact regular planar C² arcs admit one linear bound on the number of ordered pairs in finite samples at a common Euclidean distance, uniformly over all distance levels. The arcs may be nonconvex and nonembedded. The local argument uses Rolle's theorem at a doubly tangent pair and compactness of the parameter rectangles; the uniform family statement also tracks second-derivative continuity.

At the C¹,¹ endpoint one strictly convex oval, with absolute positive lower and finite upper almost-everywhere curvature bounds and arbitrarily close to a circle, can contain finite samples of every sufficiently large size realizing the superlinear finite unit-distance construction of Kruer, Kohlmeyer and Price. Their finite construction and antecedents, including the rotation products of Swanepoel and Valtr, are prior. The quantitative support margin and simultaneous placement in countably many separated shrinking angular windows give the common carrier. Ghomi's shifted-disc and outer-parallel interpolation and smoothing and Azagra–Mudarra's convex jet interpolation are explicitly credited. Varying smooth carriers with common curvature bounds are also possible; no fixed smooth carrier with these superlinear counts is claimed. The unrestricted extremal order for strictly convex point sets and higher-dimensional analogues remain unresolved.

## Materials and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: the complete analytic manuscript and its exact PDF.
- `make_figure.py`: deterministic illustrative preview of angular windows, producing `figure-1.png` and `figure-1.pdf`. It is a schematic, not a witness or numerical certificate.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reader and source generator.
- `card.json`, `citation.bib`, `integration/`: exact metadata and manuscript-derived excerpts/spans for the collection.

The proof is analytic; no numerical experiment is used for any conclusion. Rebuild the figure with Python 3, Matplotlib and NumPy, using `SOURCE_DATE_EPOCH=1798502400 python make_figure.py`. Compile the TeX using pdfLaTeX with the listed style, running four times to stabilize reference labels and hyperlinks. For deterministic metadata use `SOURCE_DATE_EPOCH=1798502400 FORCE_SOURCE_DATE=1`. Rebuild the reader with Pandoc, Python and lxml using `python build_reader.py`. The collection's public tooling generates the corresponding Notes and reviewed literal math spans from `integration/`. Verify the delivered files with `SHA256SUMS.txt`.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
