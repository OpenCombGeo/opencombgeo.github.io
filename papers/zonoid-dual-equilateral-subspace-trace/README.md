# Equilateral sets in zonoid polars and subspaces of Lebesgue spaces

## Public checkout and reproduction

- [Compiled PDF](../../preprints/zonoid-dual-equilateral-subspace-trace.pdf) and [native MathML reader](../../reading/zonoid-dual-equilateral-subspace-trace/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For each fixed p in [1,2), the equilateral number of a real d-dimensional linear subspace of any real L_p space is at most 1+C_p d^(2/p), independent of the ambient measure space. The endpoint p=1 has the valid explicit bound d²+1. If either unit ball of a finite-dimensional primal-dual pair is a zonoid, the product of their equilateral numbers is at most (d²+1)2^d, with sharp exponential base two for this class. The same type of upper bound holds when either partner is represented as an L_p subspace for fixed p in the stated range.

The classical Schoenberg negative-type kernel, centered cut representation, Lewis normalization and zonoid/L_1 representation are credited. Alon–Pudlák, Davis/OpenAI Codex and Eriksson obtain stronger bounds or related kernel estimates in the coordinate-space setting. The distinction here is the lower bound retaining the linear coordinate and the trace on the common affine-column space of dimension at most d, even for an integral representation with no finite ambient coordinate count. The polynomial exponent is not asserted optimal. No new coordinate extremum, lower/extension theorem, ambient Borsuk bound or unrestricted dual equilateral conjecture result is asserted.

## Reproduction

The mathematical proof is in paper.tex, with the canonical style opencombgeo-journal.sty. Its compiled PDF is paper.pdf (six pages). All inequalities are analytical; no numerical optimization, exhaustive search or external solver certificate is required. The illustration uses four exact threshold values (0, 1/4, 13/20, 1) to depict the centered-cut representation. The proof does not depend on the illustration.

From the extracted archive, with Python 3, Matplotlib, NumPy, Pandoc, lxml and a standard LaTeX installation:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The figure generator writes figure-1.pdf and figure-1.png. The reader generator transfers equations and statement references into native MathML. The integration step invokes the current public renderer's math parser and Notes excerpt helper, writing only local sidecar files. None of these commands publishes or deploys anything. The card.json, citation.bib, reader.css and index.html files supply catalogue metadata, a citation and a native reader. Integrity checks are in SHA256SUMS.txt and release-manifest.json.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
