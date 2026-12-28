# Unbounded generalized Hanan-grid depth in nonrectilinear normed planes

## Public checkout and reproduction

- [Compiled PDF](../../preprints/du-hwang-planar-hanan-grid-depth.pdf) and [native MathML reader](../../reading/du-hwang-planar-hanan-grid-depth/index.html). The LaTeX source and required journal style are in this directory.
- [Figure generator](make_figure.py). Run from this article directory after the prerequisites described below (including extracted certificate files if required): `python3 make_figure.py`. The figure is illustrative unless the manuscript explicitly says otherwise.
- To rebuild the manuscript locally, run the LaTeX passes specified below from this source directory. The supplied PDF is linked above, not stored as `paper.pdf` beside the source.
- `build_reader.py` can regenerate a local HTML reader after compiling the source; see dependencies below. The published reader is linked above.

The notes below also describe the complete author archive layout. Its `build_integration.py`, integration sidecars, and per-archive `SHA256SUMS.txt`/release manifest are archive-only assembly files (not part of this public article directory); `index.html` is served from the public reader path above. If an archive verification filename is mentioned below, use the public verification archive link above. The published PDF, card, reader, mathematical proof and any verification archive are unchanged.


Alexander Tolmachev, 28 December 2026.

**Theorem.** In every real normed plane with a nonparallelogram unit ball, fix any finite family of line directions with at least two nonparallel directions. For every integer grid depth i ≥ 0 and every integer n ≥ 3(2^i+1), there are n distinct terminals whose unique reduced geometric Steiner minimal tree is full with positive edge lengths and has a junction outside the ith recursively generated grid. In the polygonal case, use the unit-vertex directions; this resolves the planar case of the multilevel Du–Hwang conjecture as stated in Hwang, Richards and Winter, *The Steiner Tree Problem*, Part IV §1.1 p. 289 (1992). The theorem also applies to nonpolygonal balls and arbitrary fixed finite directions. It does not assert optimal grid depth, the exact tightness of the known n−2 upper bound, a theorem in dimension greater than two, or a computational complexity bound.

## Prior and proof

The old hexagonal/special-space examples, Euclidean short-twig splitting trees, consistent triples in smooth strictly convex planes, Brass angular measures, norming-functional calibration, and canonical direction/location results are credited in the text, with direct primary links. The new proof gives a strictly exposed balanced triple for arbitrary nonparallelogram balls and transfers the classical splitting construction with exact control of zero-edge clusters to a globally unique full directional tree. On its open optimal parameter family a linear velocity recurrence shows that fixing fewer terminals than the number of leaves in each root branch cannot determine the distinguished junction. Since every fixed grid recipe at depth i depends on at most 2^i labels, a finite union of proper linear subspaces is avoided. It is an existence proof, not a practical grid search. No earlier public OpenCombGeo result is cited, as the proof does not depend on one.

## Reproduce the archive

The proof is analytical; there are no numerical certificates or numerical optimality assumptions. The figure is illustrative and does not specify certified lengths for the short-twig construction. It is generated from code in this archive.

Use Python 3 (NumPy and Matplotlib), pdfLaTeX with the standard packages required by the included journal style, Pandoc (native MathML) and Python lxml. In the directory containing the paper source:

```sh
export SOURCE_DATE_EPOCH=1798416000 FORCE_SOURCE_DATE=1
python3 make_figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
python3 build_integration.py /path/to/canonical/public/site/tools
sha256sum -c SHA256SUMS.txt
```

If LaTeX requests a further cross-reference pass, repeat the pdfLaTeX command. The source and generated artifacts are frozen by the manifest. The figure, PDF, native MathML reader, bibliography, canonical card and two reader-derived integration sidecars are included. The final independent phase uses an isolated fixture against the pinned current canonical public renderer. A PDF may differ in metadata under a different TeX installation; the substantive verification is exact source, text, visual layout and mathematical markup.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
