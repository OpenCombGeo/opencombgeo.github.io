# Rank-controlled diameter geometry of rectangular spectral norm balls

## Public checkout and reproduction

- [Compiled PDF](../../preprints/spectral-matrix-ball-diameter-rank-growth.pdf) and [native MathML reader](../../reading/spectral-matrix-ball-diameter-rank-growth/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- [Exact witness replay](verify_ks_transfer.py): from this article directory, run `python3 verify_ks_transfer.py` (Python standard library only).
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For the real r×n spectral norm unit ball (1≤r≤n), the largest diameter-two clique has exactly 2^r points. The exterior-product lift makes diameter adjacency exactly orthogonality and has a fixed handle. The ordinary strict diameter-cover number is Θ_r(n) for fixed r, and the fractional number remains bounded solely in terms of r. A transfer of the classical Cabello–Estebaranz–García-Alcaine 18-ray witness to 2×3 coisometries yields the lower 9/2, exceeding the clique number four. Block products give the bound (9/2)^l 2^e when r=2l+e and n≥3l+e. In the ambient rectangular spectral norm the maximum cardinality of an s-distance set has order n^(rs) for fixed r,s, by applying the established Petrov–Pohoata polynomial inertia bound to the singular-value determinant and matching fixed-weight row-block examples.

The first three theorems are about the individual unit ball, not arbitrary ambient diameter-one sets. There is no new square illumination result, no claim of an exact general fractional Borsuk number, no ownership claim for the classical graph witness or polynomial inertia argument, and no solution of the general dual-equilateral-product conjecture. The latter is only a corollary for low-degree norm-sphere separators. The old 18-ray data come directly from Cabello et al. (1996), Eqs. (1)–(9). The known independence bound and basis graph enter only as established antecedents to a spectral matrix transfer.

## Reproduction

The LaTeX source is paper.tex, the style is opencombgeo-journal.sty, and the compiled eight-page note is paper.pdf. The proof is mathematical; no numerical search or solver certificate is required. The figure illustrates the disjoint row and column block constructions and is not a proof or a computed bound.

The optional script verify_ks_transfer.py uses only Python 3's standard library. It checks all nine classical bases for pairwise perpendicularity, the 18 distinct projective rays each appearing twice, the 18 exact distinct rational two-row rotation matrices for the coisometry condition, and all 153 pair determinant equivalences. The final printed conclusion is the elementary upper bound of four rays in each strict-diameter class, not a new contextuality graph claim. No floating-point eigensolver or exhaustive graph search is used.

From an extracted archive, with Python 3, Matplotlib, Pandoc, lxml and a standard LaTeX installation:

    python3 verify_ks_transfer.py
    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The figure generator writes both figure-1.pdf and figure-1.png. The reader generator transfers the equation, statement, table and section references from paper.aux into native MathML. The integration step invokes the current public renderer's math parser and Notes excerpt helper, writing only local sidecar files. It does not publish or deploy anything. The card.json, citation.bib, reader.css and index.html files provide catalogue metadata, citation and a native reader. Integrity checks are in SHA256SUMS.txt and release-manifest.json.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
