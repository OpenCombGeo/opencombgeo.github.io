# A quasipolynomial upper bound for geometric Ramsey numbers of outerplanar graphs

## Public checkout and reproduction

- [Compiled PDF](../../preprints/geometric-ramsey-outerplanar-quasipolynomial.pdf) and [native MathML reader](../../reading/geometric-ramsey-outerplanar-quasipolynomial/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 29 December 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

For all nonempty outerplanar graphs G and H of orders n and m, the geometric Ramsey number on arbitrary planar point sets in general position is at most exp(C log(2n) log(2m)) for an absolute constant C. The diagonal is quasipolynomial. A more explicit asymmetric threshold gives a red noncrossing G or an abstract blue clique of order m. The theorem concerns arbitrary two-edge-colorings and non-induced noncrossing copies, not convex position, prescribed orders, faithful representations, or semialgebraic edge colors.

The earlier convex-geometric quasipolynomial bound of Balko, Cibulka, Král and Kynčl is credited, as are the universal outerplanar drawing theorem of Gritzmann, Mohar, Pach and Pollack, old same-type/weighted orientation regularity, and the sparse-pair mechanism of Conlon, Fox, Lee and Sudakov. The latter ingredients are not new. The displayed quantitative extraction uses Tidor and Yu's old weighted theorem; the stronger old Bukh–Vasileuski n^(-5) same-type extraction is explicitly noted as an alternative. Sadhu's 22 December 2026 preprint proves a superquadratic lower bound, refuting the former quadratic proposal. The polynomial question for all outerplanar graphs on arbitrary geometric hosts remains open.

## Source and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` form the LaTeX source. Run `python3 make_figure.py` and then `pdflatex paper.tex` until cross-references stabilize (four passes follow the existing OpenCombGeo workflow). Set `SOURCE_DATE_EPOCH=1798502400` and `FORCE_SOURCE_DATE=1` for deterministic dates.
- `make_figure.py` uses Python 3 and Matplotlib to draw two transversals of six exact integer-coordinate same-type clusters. These illustrate the robust placement lemma; no measured or computed value from the figure is used in the theorem.
- `build_reader.py` generates the native MathML reader and citation generator, using Python 3, Pandoc, lxml, the actual LaTeX auxiliary file and the standard reader CSS. `build_integration.py PATH_TO_SITE_TOOLS` generates the manuscript-derived Notes and literal card math generator.
- The proof is analytical, modulo the stated classical theorems; no numerical certificate or software search is needed.

The archive includes the compiled PDF, exact figure PDF and PNG, native MathML reader, and site integration sidecars. `bash compile.sh` reproduces the four-pass build using the declared OpenCombGeo TeX compiler environment. `python3 -B build_reader.py` regenerates `index.html` and `citation.bib`; `python3 -B build_integration.py PATH_TO_SITE_TOOLS` regenerates the two integration JSON files. The generated deliverables are identified by `SHA256SUMS.txt`. Math and figure verification do not require any proprietary software. No human or formal-logic verification is claimed.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
