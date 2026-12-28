# Near-touching Euclidean ball arrangements and projection constants

## Public checkout and reproduction

- [Compiled PDF](../../preprints/near-touching-balls-projection-constants.pdf) and [native MathML reader](../../reading/near-touching-balls-projection-constants/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For fixed integer surplus s≥1, the paper considers d+2+s pairwise intersecting Euclidean balls of arbitrary positive radii, with each center pair separated by at least the larger radius plus μ times the smaller radius. The infimal deficit D_s(d) from external tangency is the infimum of 1−μ. We prove a finite lower bound in terms of the real maximal absolute projection constant λ_s, giving liminf dD_s(d)≥2s/λ_s. A matching asymptotic geometric construction gives exact limits 2, 3, 12/(1+√5), 28/5, and 69/7 for s=1,2,3,7,23, respectively, in every sufficiently large integer dimension. The construction provides positive radii tending to equality. The first three open transition intervals are determined exactly; no critical-equality, all-surplus, congruent-ball, or general Minkowski-arrangement conjecture claim is made.

The augmented inverse sphere coordinates and classical Descartes–Soddy–Gossett relations are old, as are the projection-constant estimates of Basso and Deręgowska–Lewandowska. The exact entrywise trace inequality, doubled equiangular sign graph and its balanced blowup are explicitly prior in Sivashankar–Tang–Wakhare (2026), with the icosahedral precedent of Linz and related signed spectral and inversive work of Eriksson. Only the radius-affine tangency-defect restriction and geometric transfer of those spectra to positive-radius Euclidean balls, with all-dimension padding and explicit pole, are claimed as the new argument.

## Reproduction

The complete analytical proof is in paper.tex, with the canonical journal style opencombgeo-journal.sty. Its compiled PDF is paper.pdf. No numerical optimization, exhaustive search or external solver certificate is required. The illustration displays the general lower and upper coefficients for the scaled deficit and the five exact limits; the proof does not depend on the plot.

From the extracted archive, with Python 3, Matplotlib, NumPy, Pandoc, lxml and a standard LaTeX installation:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The figure generator writes figure-1.pdf and figure-1.png. The reader generator transfers equations and statement references into native MathML. The integration step invokes the current public renderer's math parser and Notes excerpt helper, writing only local sidecar files. None of these commands publishes or deploys anything. The card.json, citation.bib, reader.css and index.html files supply catalogue metadata, a citation and a native reader. Integrity checks are in SHA256SUMS.txt and release-manifest.json.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
