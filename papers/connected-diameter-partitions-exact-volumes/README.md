# Connected diameter partitions with prescribed volumes

## Public checkout and reproduction

- [Compiled PDF](../../preprints/connected-diameter-partitions-exact-volumes.pdf) and [native MathML reader](../../reading/connected-diameter-partitions-exact-volumes/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the two LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For a full-dimensional compact convex body of dimension at least five, any finite nonempty compact convex cover and any subordinate measurable partition can be simultaneously approximated in Hausdorff distance and measure by path-connected Borel parts with regular closed, path-connected closures and interiors. Individual positive volumes can be preserved exactly; the zero-volume or empty-label case gives approximation, not exact zero-volume regular cells. For semialgebraic bodies the cells can be chosen semialgebraic. This proves equality of the diameter-partition infima with or without prescribed positive volumes and equivalence in strict diameter feasibility. The theorem does not evaluate these infima, assert their attainment, or require convex cells.

The proof uses the classical nearest-site segment property, strict measure slack for a finite Hall allocation, and explicit local homeomorphisms in protected overlap boxes. Exact-volume connected approximation in measure alone is an older consequence of the measure-preserving Lusin theorem and is explicitly credited. The figure illustrates two-coordinate sections of the higher-dimensional construction and is not a planar theorem or computational certificate.

## Reproduction

The proof is analytic and uses no computational search. The archive includes the paper, style, figure source and renderings, independent native-MathML reader, source-exact integration sidecars, card and citation. To reproduce locally in an extracted folder, use Python 3, Matplotlib, a LaTeX installation, Pandoc and lxml:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The reader uses paper.aux from the second LaTeX pass to attach equation and statement labels to native MathML. The integration step invokes the current public renderer locally to generate two source-exact sidecars, without publishing or deploying anything. The hashes in SHA256SUMS.txt and release-manifest.json record the exact frozen files.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
