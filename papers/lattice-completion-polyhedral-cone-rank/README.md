# Explicit lattice completions by a polyhedral rank-decrease algorithm

## Public checkout and reproduction

- [Compiled PDF](../../preprints/lattice-completion-polyhedral-cone-rank.pdf) and [native MathML reader](../../reading/lattice-completion-polyhedral-cone-rank/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev — 29 December 2026. OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry.

## Mathematical result

The note answers the full-dimensional nonsymmetric constructive lattice completion question of Codenotti and Freyer (Question 3.24). The algorithm preserves the ordered input field; in particular, rational vertices and rational lattice bases yield rational output. The general finite forbidden-difference theorem inside a polytope identifies extension points exactly by finite unions and intersections of halfspaces, then alternates vertex additions and rank-decrease moves. Every step is linear-polyhedral, and the lattice application has a dimension-only addition bound. The theorem covers arbitrary maximal convex superbody candidates, not just polytopes.

This is not a complexity bound, a new bound on output facet or vertex count, a volume optimization, or the lattice-point-endpoint diameter. Earlier existence, facet bounds, local point stacking, symmetric completions, finite ordinary normed completion and symmetric facet pinning are explicitly credited. The broad possibility of real-closed-field quantifier elimination from earlier results is acknowledged. Full-dimensional polytopal input is required.

## Materials and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: complete proof, source and PDF.
- `make_figure.py`: source for the deterministic explanatory schematic `figure-1.pdf` and `figure-1.png`. The schematic is not an instance of the algorithm or a numerical certificate.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reader and source generator.
- `card.json`, `citation.bib`, `integration/`: exact metadata and manuscript-derived excerpts/spans for the collection.

The proof is analytic and no computer experiment is needed to verify it. All finite subroutines in the theorem are specified by finite linear systems or feasibility problems over an ordered field; the note does not claim an optimized executable implementation for high-dimensional instances.

Generate the schematic with Python 3, Matplotlib and NumPy, using `SOURCE_DATE_EPOCH=1798502400 python make_figure.py`. Compile the TeX using pdfLaTeX with the listed style, running it four times so reference labels and hyperlinks stabilize. For deterministic metadata use `SOURCE_DATE_EPOCH=1798502400 FORCE_SOURCE_DATE=1`. Rebuild the native reader with Pandoc, Python and lxml by running `python build_reader.py`. The collection's public tooling generates the corresponding Notes and literal reviewed math spans; its inputs are in `integration/`. Verify delivered files against `SHA256SUMS.txt`.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
