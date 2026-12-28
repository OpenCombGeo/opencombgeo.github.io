# Strict diameter covers of non-Euclidean projective power spheres

## Public checkout and reproduction

- [Compiled PDF](../../preprints/projective-lp-diameter-cover-entropy.pdf) and [native MathML reader](../../reading/projective-lp-diameter-cover-entropy/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

In d≥2 coordinates, the metric studied is the antipodal quotient of the real coordinate power-norm unit sphere, with distance min(||x-y||_p, ||x+y||_p). For 1≤p<2, the entire quotient has both ordinary and fractional strict Borsuk number d. For 2<p<∞, the diameter graph is a disjoint union of finite sign-orthogonality graphs indexed by the coordinate p-power magnitudes, and the two covering numbers are independent of p. Their sharp common logarithmic growth exponent is 1−H₂(1/4) in base two. A simultaneous weighted sign covering supplies the explicit polynomial-prefactor bounds on finite ordinary and fractional strict covers; the classical binary orthogonality-graph bound supplies the lower exponent. All diameter cliques have at most d points. The diameter itself is the classical James constant; the Clarkson inequalities, weighted cube-approximation rate of Gatzouras–Giannopoulos, and Frankl's binary independence theorem are explicitly credited. No p=2, p=∞, arbitrary norm, or ambient Borsuk claim is made; no optimal polynomial prefactors or exact finite covering numbers above p=2 are asserted.

## Reproduction

The proof is analytic; no experimental or numerical computation is necessary. The schematic figure is generated from exact sign words in two four-coordinate fibers, illustrating the diameter relation by a direct weighted mismatch test. It is not evidence for the asymptotic theorem.

The source is `paper.tex`, with `opencombgeo-journal.sty`. The archive contains the compiled `paper.pdf`, figure PDF and PNG, native MathML reader (`index.html`, `reader.css`), metadata (`card.json`), citation (`citation.bib`) and integration sidecars. To reproduce using Python 3, NumPy, Matplotlib, lxml, Pandoc, and a standard LaTeX installation:

    export SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1
    python3 make_figure.py
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The last step uses the current public renderer's math parser and Notes excerpt helper; it only writes local sidecar files. All formulas in the native reader come directly from the same LaTeX source. `SHA256SUMS.txt` and `release-manifest.json` specify the frozen payload integrity and category metadata. The publication workflow is separate from these local commands.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
