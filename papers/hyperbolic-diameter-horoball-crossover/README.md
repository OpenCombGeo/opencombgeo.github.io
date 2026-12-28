# The horoball coefficient for hyperbolic diameter partitions

## Public checkout and reproduction

- [Compiled PDF](../../preprints/hyperbolic-diameter-horoball-crossover.pdf) and [native MathML reader](../../reading/hyperbolic-diameter-horoball-crossover/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev; OpenCombGeo, 28 December 2026.

For curvature −1 real hyperbolic n-space, n≥2, and all sequences 0<d<D with D−d→∞, the worst-case number of parts of diameter at most d in any diameter-D set is asymptotic to the count for the ball of radius D/2. Their common leading term is σ_m μ(d) sinh(D/2)^m, where m=n−1, σ_m is the area of the Euclidean unit m-sphere, and μ(d) is the successive horizontal-size and vertical-height limit of covering counts in finite horoball slabs. Pieces have arbitrary shape. The density is finite and positive, with explicit comparison bounds and an exact relative truncation error T^(−m). At small d it grows as a_n/(m d^n); at large d it grows as a_m/(2 sinh(d/2))^m, where a_j is the ordinary Euclidean diameter-covering density.

The exact old boundary identity and spherical localization already imply the boundary-only asymptotic for every D−d→∞. At fixed d that boundary count is strictly smaller than the new full-ball count by a factor at least 1/(1−e^(−md)). The large-target endpoint, Euclidean localization, and the angular-profile inequality of Chen and its application are prior. No new explicit planar large-target error bound, finite-D ball extremality, exact intermediate-scale value of μ(d), or continuity of μ is asserted.

## Reproduction

The LaTeX source is paper.tex, the style is opencombgeo-journal.sty, and the compiled note is paper.pdf. The proof is analytical; no solver, numeric certificate, or computational assumption enters it. Figure 1 illustrates the polar-shell and slab geometry and the analytic upper and lower bounds in dimension two, not the actual intermediate-scale coefficient.

With Python 3, Matplotlib, NumPy, Pandoc, lxml, and a standard LaTeX installation:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The reader generator transfers the equation numbers and statement references into native MathML. The integration step invokes the current public renderer's math parser and Notes excerpt helper, writing only local sidecar files. It does not publish or deploy anything. The card.json, citation.bib, reader.css and index.html files provide catalogue metadata, citation and a native reader. Integrity checks are in SHA256SUMS.txt and release-manifest.json.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
