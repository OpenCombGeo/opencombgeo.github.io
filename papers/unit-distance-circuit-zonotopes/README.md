# Unit-distance avoidance in circuit zonotopes

Alexander Tolmachev · 27 December 2026

For a norm whose unit ball is a projection of a (d+1)-cube into d-space, the largest density of a measurable set avoiding distance one is 2⁻ᵈ. All three of the ordinary, measurable and finite-subgraph fractional chromatic numbers equal 2ᵈ. This includes arbitrary generating lengths in the rhombic-dodecahedral type. The proof uses a single family of finite mixed-step graphs, not numerical optimization, and handles arbitrary irrational coefficients. The theorem is not a classification of all parallelohedra or of all extremizers.

## Source and outputs

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: the complete LaTeX source, publication style and vector figure.
- `make_figure.py`: reproducible figure source (Python 3, NumPy and Matplotlib). Left: binary footprints at (0,0), (1,0) and (2,1). Right: the convex sum of the three coordinate segments and the segment with vector −(1,1,1)/2; the program draws the visible facets by orthographic projection. Both PDF and PNG images are supplied.
- `verify_example.py`: independent finite check of the binary-footprint identity on three small boxes; standalone Python, no package, solver, network or input files.
- `card.json`, `citation.bib`, `build_reader.py`, `reader.css`: catalog data, citation and reader generator.
- The publication package includes the final PDF in `site/preprints/`, reader and figure in `site/reading/unit-distance-circuit-zonotopes/`, and exact card-math and Notes metadata in `integration/`. The manifests record the SHA-256 and length of every payload file.

## Run the finite cross-check

From the source folder run `python3 verify_example.py` (Python 3.8+). Expected output:

```
m=2, L=3: 180 independent sets; maximum size 6.
m=3, L=2: 52 independent sets; maximum size 4.
m=4, L=2: 300 independent sets; maximum size 5.
Dimension 3: box side 30 forces eight colors (810000 labels).
```

The program enumerates independent subsets by separately excluding or including the least undecided vertex. In the inclusion branch it removes exactly the vertices joined by a mixed-sign unit step. At every leaf it explicitly forms the footprint union, searches for connected components among close pairs and checks both their chain order and the full equality, including multisite-step deficits. The last line verifies the two adjacent rational inequalities at box sides 29 and 30; the 810000-vertex graph is not enumerated. The computations illustrate the proof and are not assumptions in it.

## Rebuild the paper and reader

Run `pdflatex -no-shell-escape -halt-on-error paper.tex` twice, then `python3 build_reader.py`. The latter requires Pandoc with MathML support and Python lxml. To regenerate the illustration independently, run `python3 make_figure.py` first. For a full-site preview, use the listed reader and PDF paths and the existing shared typography stylesheet and reader script in `assets/`. The theorem and the PDF build do not require private files or external data.

