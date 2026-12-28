# Exact diameter partitions at the vertex count of two-level polytopes

## Public checkout and reproduction

- [Compiled PDF](../../preprints/two-level-vertex-diameter-partitions.pdf) and [native MathML reader](../../reading/two-level-vertex-diameter-partitions/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

The manuscript proves an exact equality between the arbitrary partition optimum, the homothetic covering factor, and the vertex covering radius for two-level polytopes with the specified facet-slack norm. It evaluates the optimum for all Hanner polytopes via an integer recurrence and for all signed Birkhoff polytopes via a deficit-corrected Hall obstruction. The signed value is 1 - 1/floor((n+2)^2/4) relative to the original diameter. In signed orders one and two the values are old special cases. The vertex-generation parameter, ordinary unsigned coefficient, qualitative Hanner illumination and individual cube/crosspolytope values are prior results. No general ambient-norm or additional-piece conjecture is claimed.

The proof is analytic. Figure 1 illustrates the exact nonnegative signed Birkhoff obstruction for order five; the script uses rational entries to produce the diagram, not a computational search.

## Reproduction and integration

The archive contains the manuscript (paper.tex and paper.pdf), style file, source and rendered figures, a catalogue card, a standalone citation, a native-MathML reader and source-exact integration sidecars. Generate the figure and compile twice in an extracted folder using Python 3, Matplotlib, and a standard LaTeX installation:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The reader requires Pandoc and lxml; it uses paper.aux from the second LaTeX run for equation and statement labels. The integration step uses the current public renderer and Notes extractor only to generate the two local sidecars. It does not publish or deploy anything. SHA256SUMS.txt and release-manifest.json record integrity of the frozen files.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
