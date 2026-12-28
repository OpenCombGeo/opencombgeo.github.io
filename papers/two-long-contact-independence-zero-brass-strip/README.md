# Independence gaps for contact graphs in all nonrectilinear normed planes

## Public checkout and reproduction

- [Compiled PDF](../../preprints/two-long-contact-independence-zero-brass-strip.pdf) and [native MathML reader](../../reading/two-long-contact-independence-zero-brass-strip/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For every fixed normed plane with nonparallelogram unit ball, some integer m≥5 depending on the norm gives independence number at least mn/(4m−1) in every n-vertex minimum-distance graph. The same holds for contact graphs of translates of every fixed nonparallelogram convex disc. This extends the fixed-norm independence theorem of Swanepoel (2002), previously proved for nonparalleloids, to all nonrectilinear planes. Swanepoel's broken-lattice reduction and preliminary arbitrary-Brass angle inequalities are old; the proof here classifies the six fibers of a good Brass angular measure and excludes a compact-limit strip of zero angular defect. Brass's angular-measure construction is also established prior work.

The theorem is uniform in graph size for each fixed norm. It does not give a numerical gap or dependence on the largest boundary-segment length alone, as in the stronger survey conjecture. There is no weighted independence, fractional chromatic, or packing-density claim. Distinct Euclidean numerical bounds are not claimed here.

## Reproduction

The mathematical proof is in paper.tex, with the canonical style opencombgeo-journal.sty. Its compiled PDF is paper.pdf (six pages). No numerical optimization, exhaustive search or solver certificate is required. The figure illustrates the six-fiber orbit using an example with two directions of long faces; the proof does not depend on the illustration.

From the extracted archive, with Python 3, Matplotlib, Pandoc, lxml and a standard LaTeX installation:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The figure generator writes figure-1.pdf and figure-1.png. The reader generator transfers the displayed equations and statement references into native MathML. The integration step invokes the current public renderer's math parser and Notes excerpt helper, writing only local sidecar files. None of these commands publishes or deploys anything. The card.json, citation.bib, reader.css and index.html files supply catalogue metadata, a citation and a native reader. Integrity checks are in SHA256SUMS.txt and release-manifest.json.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
