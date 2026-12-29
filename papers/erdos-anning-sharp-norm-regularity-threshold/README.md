# Sharp regularity thresholds for the higher-dimensional Erdős–Anning principle

## Public checkout and reproduction

- [Compiled PDF](../../preprints/erdos-anning-sharp-norm-regularity-threshold.pdf) and [native MathML reader](../../reading/erdos-anning-sharp-norm-regularity-threshold/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

For every real q≥2, a norm with uniform q-support and gradient modulus o(h^{1−1/q}) has the infinite integral-distance collinearity property. For every d≥3, every such q and every prescribed positive unit-ball tolerance below 1/2, a fixed strictly convex norm of class C^{1,1−1/q} with the same power support gap admits an infinite integral-distance set with no three collinear points. Without a fixed power support hypothesis, C^{1,1} is the sharp Hölder endpoint: collinearity holds for every strictly convex norm at that regularity and counterexamples exist for each lower positive exponent. The counterexamples answer the higher-dimensional convex-distance extension raised by Eppstein negatively. The known planar theorem, earlier smooth nonvanishing-curvature results of Iosevich–Rudnev and approximate-distance framework of Iosevich–Mayeli, the convex Whitney/convex-body interpolation theorems of Azagra–Mudarra, and Kravatskiy’s earlier countable M-set jet with subtraction and restoration of a separable convex correction are explicitly credited. The constructions concern fixed norms and ordinary positive integral mutual distances. Unit-ball closeness is not C² closeness; no arbitrary-modulus classification or strengthening of approximate-distance results is asserted.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` form the complete LaTeX source. Run `pdflatex paper.tex` until cross-references stabilize (four passes suffice with TeX Live, Latin Modern and standard AMS, microtype, graphics and hyperref packages). Set `SOURCE_DATE_EPOCH=1798416000` and `FORCE_SOURCE_DATE=1` for deterministic dates.
- `make_figure.py` plots the analytically proved Hölder threshold in PDF and PNG formats using Python 3, Matplotlib and NumPy. Set `SOURCE_DATE_EPOCH=1798416000` before reproducing them. No measured feature of the plot enters the proof.
- `build_reader.py` regenerates the native MathML reader and citation metadata from the TeX, aux file, card and reader style, using Python 3, Pandoc and lxml. `build_integration.py PATH_TO_SITE_TOOLS` generates literal card math spans and manuscript-derived Notes excerpts using the public OpenCombGeo tooling.
- `card.json`, `index.html`, `reader.css`, `figure-1.png`, `citation.bib`, `integration/` and `checks/paper.aux` contain the site metadata, reader, visual preview and reference checks. `SHA256SUMS.txt` records the release payload hashes.

The proof is analytical for all real q≥2. It uses no numerical certificate or software search.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
