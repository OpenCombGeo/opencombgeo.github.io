# Random near-diameter graphs of polytopes: face staircases and sample-diameter thresholds

## Public checkout and reproduction

- [Compiled PDF](../../preprints/random-polytope-near-diameter-face-staircase.pdf) and [native MathML reader](../../reading/random-polytope-near-diameter-face-staircase/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](code/make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 code/make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry  
Alexander Tolmachev, 28 December 2026  
Primary subject: Diameter graphs & Borsuk Problem. Significance: 3/5.

## Result and scope

For independent uniform samples in a fixed full-dimensional polytope with a fixed polyhedral norm, the near-diameter graph has a deterministic homomorphism-class staircase indexed by codimensions of exposed-face intersections. At a critical scale, the limiting class is obtained by finite independent Poisson marks on transverse inward tangent sectors of the exact face types. The first critical scale for the sample's actual diameter is determined by the minimal maximum codimension of the opposite support faces. The paper gives the sample-deficit law and joint randomly shifted class limits at positive slacks of this scale, bipartiteness at smaller positive slacks, and the unchanged original staircase at larger slacks. Ordinary and fractional chromatic numbers and clique numbers follow from the class comparisons.

The classical face/subcube conflict encoding, tangent-cone description, Poisson rare-type mechanism, previous scalar random extreme-distance laws and local Poisson methods for random spherical Borsuk graphs are credited. The contribution is the class-level staircase and finite marked limit, including adaptive thresholds in this polytopal model. The maximum-norm cube illustrates the old covering-array coloring correspondence. No convergence of the entire sample graph, no dimension-varying or arbitrary convex-body/norm assertion, and no new sphere or universal partition theorem is claimed.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: the complete mathematical note and PDF.
- `figures/face-staircase.pdf`, `figure-1.png`, `code/make_figure.py`: the reproducible schematic (not data or numerical evidence).
- `index.html`, `reader.css`, `build_reader.py`, `citation.bib`: a native MathML article reader and bibliography.
- `card.json`, `build_integration.py`, `integration/note_public_excerpts.json`, `integration/card_math_spans.json`: the catalog card and site integration excerpts. All excerpts come from this manuscript's reader. The numbered list in Theorem 3 is extracted as its exact component paragraphs, without the list wrapper, for the Notes allowlist.
- `checks/paper.aux`: stable LaTeX labels for reader regeneration.
- `SHA256SUMS.txt`, `release-manifest.json`: file integrity records.

The proofs are self-contained; no computational certificate or random simulation is needed. To rebuild with Python, Matplotlib, TeX Live, Pandoc and lxml installed, run from the archive directory:

```sh
export SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1
python3 code/make_figure.py
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
python3 build_integration.py /path/to/opencombgeo/tools
```

The PDF uses the environment variables above to fix the document date; matching tool versions ensure stable regeneration. The native reader expects the project's shared math typography resources at their usual paths. The integration script expects the public project's current `math_markup.py` and `collect_note_public_excerpts.py`. Test the distributed files before regeneration with `sha256sum -c SHA256SUMS.txt`.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
