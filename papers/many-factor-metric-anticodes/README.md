# Optimal anticodes in long products of finite metric spaces

## Public checkout and reproduction

- [Compiled PDF](../../preprints/many-factor-metric-anticodes.pdf) and [native MathML reader](../../reading/many-factor-metric-anticodes/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

The carrier is an additive product of finite integral metric spaces, with bounded alphabet size and a distance-one neighbor at every point. Under the explicit sufficient many-factor hypothesis (2) in Theorem 1, all maximum even-budget anticodes are complete balls (a direct consequence of known diameter-pair localization). For odd budgets every maximizer is described by an exceptional factor, a largest distance-one clique, an outside center, full lower shells and a weighted independent-set choice of entire outer shells on at most Q symbols. The formula covers arbitrary qualifying factors without transitivity. For rank, Grassmann and Johnson factors the conflict graph is empty; exact sphere and defect polynomials and strict within-type selection rules give explicit formulas. This settles a many-bounded-factor regime of the unrestricted nonlinear sum-rank anticode problem, not the general all-parameter problem. Classical Hamming, sequence-space, one-factor clique and diametric theorems, earlier disjoint-support arguments and the prior OpenCombGeo even-ball implication are credited; no novelty is asserted for those ingredients or for weighted independent sets.

## Reproduction

The proofs are analytic; there is no computational certificate or numerical inference. The figure is a reproducible schematic of two five-cycles sharing an edge and the resulting two conflicting top fibers, with the illustrative parameter s=3. In particular it is not an assertion that the shown clique is globally optimal in its factor.

The source is `paper.tex` with `opencombgeo-journal.sty`. This archive includes the compiled PDF, figure PDF and PNG, native MathML reader (`index.html`, `reader.css`), metadata (`card.json`), citation (`citation.bib`) and integration sidecars. To reproduce using Python 3, Matplotlib, lxml, Pandoc and a standard LaTeX installation:

    export SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1
    python3 make_figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The last step uses the current public renderer's math parser and Notes excerpt helper; it only writes local sidecar files. All formulas in the native reader come directly from the same LaTeX source. `SHA256SUMS.txt` and `release-manifest.json` specify the frozen payload integrity and category metadata. The publication workflow is separate from these local commands.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
