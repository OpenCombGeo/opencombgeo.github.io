# Steiner stars in graph transportation norms

## Public checkout and reproduction

- [Compiled PDF](../../preprints/steiner-graph-transportation-star-degrees.pdf) and [native MathML reader](../../reading/steiner-graph-transportation-star-degrees/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

The note proves exact maximum terminal degree for all finite connected simple graph transportation norms and characterizes minimal radial stars with nonprescribed centre in the complete-root norm. For n>=3, the exact nonterminal degree in that norm is n^2-3n+4. The proof uses the classical calibration framework with a graph-specific cube-face and order-polytope invariant. The dual oscillation-norm degree results and geodesic replacement methods of Swanepoel and Ziegler are credited; no resolution of Morgan's general problem is claimed. The tree and triangle-free corollaries are classical or follow from standard arguments and are not separate novelty claims. In dimension one, the value for additional vertices depends on the subdivision convention.

The proof is analytic. Figure 1 illustrates the source–target incidence graphs for all 12 roots of the complete graph on four vertices and a maximal family of 8 roots with disconnected incidence. The figure script has no numerical search or verification dependencies.

## Reproduction and integration

The archive contains the manuscript (paper.tex and paper.pdf), style file, source and rendered figures, a catalogue card, a standalone citation, the native-MathML reader and source-exact integration sidecars. Generate the figure and compile twice in an extracted folder using Python 3, Matplotlib, and a standard LaTeX installation:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The reader requires Pandoc and lxml; it uses paper.aux from the second LaTeX run for equation and statement labels. The integration step uses the current public renderer and Notes extractor only to generate the two local sidecars. It does not publish or deploy anything. SHA256SUMS.txt and release-manifest.json record integrity of the frozen files.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
