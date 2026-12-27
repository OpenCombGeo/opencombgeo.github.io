# Every collinear triple is canonically Ramsey

Alexander Tolmachev · 27 December 2026

For each real division ratio strictly between zero and one, every coloring of a suitable finite-dimensional Euclidean space contains a monochromatic or rainbow congruent copy of the prescribed triple. There is no restriction on the palette. The new case comprises all irrational ratios, including transcendental ones. In conjunction with the noncollinear theorem and the classical four-term counterexample this gives the sharp universal cardinality three, not a classification of individual configurations with four points, nor a numerical or uniform dimension bound.

## Reproduce the only finite calculation

The source files and verifier are together under `site/papers/quadratic-collinear-ramsey/`. From that directory run `python3 verify_cubes.py`. Python 3.8 or later suffices. The program does not use external packages, input files, network access, random numbers or floating-point arithmetic. It enumerates the two local lattice boxes in the proof, not sample Euclidean colorings. Expected output:

```text
27 vertices; 126 triples; 17 colorings; 7 stars; 9 type-2 cubes: PASS
36 vertices; 202 triples; 19 colorings; 7 stars; 9 type-2 cubes: PASS
```

All admissible triples are generated from integer coordinate pairs; repeated sites remain in the triple. An assigned triple is retained iff exactly one pair has equal colors. Branches try every old color and one fresh color, with no bound on palette size. The next site is chosen by a rule invariant under relabeling. At each leaf the program records the central star, the positive cube for type 2 and (in the larger box) the types of two adjacent stars. It checks all signatures and palette sizes, and the face-diagonal property of the equal pairs in a type-2 cube. A different exhaustive search may choose a different site order but must produce the same two counts and signatures.

The existence of a suitable labeling of the replica pairs follows from the probability bound in the paper. Neither this labeling nor the ambient dimension is estimated computationally. No unpublished dataset or private source is needed for the finite verification.

## Rebuild the representations

- `paper.tex` and `opencombgeo-journal.sty` are the source. The supplied typeset article is `site/preprints/quadratic-collinear-ramsey.pdf`.
- The diagram is supplied in both PDF and PNG. To regenerate it, run `python3 make_figure.py` with Matplotlib; it is a schematic, not evidence for the proof.
- Run `pdflatex -no-shell-escape -halt-on-error paper.tex` twice, once more if cross-references have not stabilized. A standard TeX Live installation with Latin Modern, amsthm, geometry, microtype, graphicx and hyperref suffices.
- After typesetting, run `python3 build_reader.py` with Pandoc and Python lxml. This produces the full `index.html` reader with native MathML and `citation.bib`; the reader and PNG belong under `site/reading/quadratic-collinear-ramsey/`. Typography assets and the result overview use the site's shared paths.
- `card.json` gives the precise result and public prior work. Two files under `integration/` contain reviewed literal formula spans and exact reader excerpts for the result overview. At the archive root run `sha256sum -c SHA256SUMS.txt` to verify all payload files. TeX or font versions can affect bytes when rebuilding.

