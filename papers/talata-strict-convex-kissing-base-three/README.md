# Strictly convex bodies with kissing numbers of exponential base three

## Public checkout and reproduction

- [Compiled PDF](../../preprints/talata-strict-convex-kissing-base-three.pdf) and [native MathML reader](../../reading/talata-strict-convex-kissing-base-three/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

Theorem 1 constructs, in every dimension D ≥ 2 and for each prescribed proximity to the cube, a centrally symmetric strictly convex mixed-norm ball with at least 3^(D−1)+1 pairwise disjoint touching translates. The translation vectors are antipodally symmetric. The universal volume bound then gives the exact exponential growth base three for the supremal strict and ordinary translative kissing numbers. This disproves Talata's 2005 Conjecture 1.2; it does not assert an exact finite-dimensional maximum or a bound for every strictly convex body. The earlier product-lifting principle, strict-convex approximation, near-parallelepiped examples, and Talata's 2017 announcement for ordinary kissing numbers are credited.

## Reproduction

The proof is analytic. There is no computational certificate or numerical inference. The figure illustrates the support ordering for two horizontal coordinates and one exclusive-coordinate projection when q=2. The signed heights and the plotted projection are those prescribed by the construction; the right panel uses the height values 1/12 and 1/4.

The source is `paper.tex` with `opencombgeo-journal.sty`. This archive includes the compiled PDF, figure PDF and PNG, native MathML reader (`index.html`, `reader.css`), metadata (`card.json`), citation (`citation.bib`) and integration sidecars. To reproduce using Python 3, Matplotlib, lxml, Pandoc and a standard LaTeX installation:

    export SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1
    python3 make_figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The last step uses the current public renderer's math parser and Notes excerpt helper; it only writes local sidecar files. All formulas in the native reader come directly from the same LaTeX source. `SHA256SUMS.txt` and `release-manifest.json` specify the frozen payload integrity and category metadata. Publication is separate from these local commands.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
