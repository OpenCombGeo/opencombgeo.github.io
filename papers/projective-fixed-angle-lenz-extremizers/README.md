# Fixed-angle pairs in real projective space: eventual Lenz extremizers and periodic corrections

## Public checkout and reproduction

- [Compiled PDF](../../preprints/projective-fixed-angle-lenz-extremizers.pdf) and [native MathML reader](../../reading/projective-fixed-angle-lenz-extremizers/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For fixed real vector dimension N≥5 and 0<α<1, this paper studies the unrestricted maximum number of pairs of distinct projective lines with absolute inner product α between unit representatives. It proves eventual exact positive-height Lenz geometry: r=floor((N−1)/2) circles in odd N; one two-sphere and r−1 circles in even N. The eventual odd count equals t_r(n)+λn−P(n) with bounded eventually periodic P, the phase table of Theorem 2 and an exact finite description, including the unequal-height N=5 case. The even case has exact reduction to factor counts and excess Θ(n^(4/3)); no exact internal sphere count or excess constant is asserted. All thresholds concern fixed N,α. No α=0, sparse N≤4, complex-projective or all-pairs equiangular cardinality result is claimed.

The classical Euclidean Lenz stability and replacement methods, sphere incidence bounds, Brass and van Wamelen’s variable-circle analysis, and Beukers–Smyth cyclotomic theorem are explicitly prior. The earlier public prescribed-radius signed diameter theorem is distinguished. The new residual is the absolute-inner-product projective structure, the exact odd two-angle phase and periodic correction, and the corresponding even-dimensional structure and reduction.

## Reproduction

The complete analytical proof is in paper.tex, with the canonical journal style opencombgeo-journal.sty and compiled paper.pdf. No numerical optimization, exhaustive computation or solver certificate is required. The finite optimization for the odd correction is specified mathematically in the proof, with an explicit eventual formula in the irrational common-height case. An efficient uniform enumeration for an arbitrary unspecified real α is not claimed. The illustration is a schematic of the direct-sum dimensions and the proven phase coefficients.

With Python 3, Matplotlib, lxml, Pandoc and a standard LaTeX installation, run from the extracted archive:

    SOURCE_DATE_EPOCH=1798416000 python3 make_figure.py
    SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1 pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The figure generator writes figure-1.pdf and figure-1.png. The reader generator transfers the actual equations and references into native MathML. The integration step invokes the public renderer’s literal math parser and Notes excerpt helper, writing only local sidecar files. None of these commands publishes or deploys anything. The card.json, citation.bib, reader.css and index.html files supply catalogue metadata, a citation and a native reader. Integrity checks are in SHA256SUMS.txt and release-manifest.json.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
