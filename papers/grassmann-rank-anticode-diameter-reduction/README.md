# Diameter partitions of Grassmann and rank-metric anticodes

## Public checkout and reproduction

- [Compiled PDF](../../preprints/grassmann-rank-anticode-diameter-reduction.pdf) and [native MathML reader](../../reading/grassmann-rank-anticode-diameter-reduction/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For an arbitrary family of k-subspaces in dimension k+m with Grassmann diameter d, the maximum ordinary and fractional strict diameter partition numbers have order q^max(k,m) at fixed field q and diameter d. For a family not contained in a full (k−d)-star, the upper bound C(q,d)q^k is independent of m, with a dual bound for tops. Under the explicit sufficient gap |m−k| ≥ (d+1)^2+floor(d^2/4), the full star or top attains the exact ordinary and fractional maxima: the classical q-Kneser chromatic number and the q-EKR fractional ratio. Every extremizing family is contained in such a star or top, but no uniqueness or classification of proper subfamilies attaining equality is asserted. For arbitrary nonlinear rank-metric anticodes the exact ordinary and fractional maxima are q^max(k,m) in this aspect-ratio regime, and all extremizers have a common agreement restriction after suitable orientation. The proof uses a two-coordinate dual/projected subspace encoding and their shared bilinear rectangle.

The classical maximum-cardinality anticode theorems, the q-Kneser formula, MRD codes and the lifted graph isometry are prior work. There is no claim of an exact general balanced interior partition maximum, a sharp aspect-ratio threshold, a new cardinality theorem or a classification of all extremizers.

## Reproduction

The LaTeX source is paper.tex, the style is opencombgeo-journal.sty, and the compiled note is paper.pdf. The full proof is elementary finite-dimensional linear algebra and graph coloring; there are no numerical certificates or solver requirements. The figure is a mathematical schematic of the shared-rectangle rank estimate and the partition stages, not computed evidence.

From an extracted archive with Python 3, Matplotlib, Pandoc, lxml and a standard LaTeX installation:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The figure generator writes both figure-1.pdf and figure-1.png. The reader generator uses the source and LaTeX auxiliary labels to produce native MathML. The integration step invokes the public renderer's math parser and Notes excerpt helper, writing only local sidecar files; no publishing or deployment occurs. card.json, citation.bib, reader.css and index.html form the catalogue metadata, citation and native reader. Integrity checks are in SHA256SUMS.txt and release-manifest.json.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.

