# The X-ray number of polytopes with max-norm-equilateral vertices

Alexander Tolmachev, 27 December 2026.

The proof is analytic. The main bound concerns polytopes whose vertices are equilateral in a single maximum norm in their own affine dimension, not all antipodal polytopes. The matching identity applies to every antipodal polytope. The two-level-coordinate corollary asserts a bound, not a further rigidity statement. The example attaining the bound is classical; the manuscript credits it to the X-ray literature. No experimental evidence or computational certificate is required.

## Reproduction

1. Run `python3 make_figure.py` with Matplotlib installed. This draws two placements of the extremizing triangle in a square. The midpoints on the second panel are computed from the displayed top vertex and the two bottom corners.
2. Keep the supplied style and vector figure next to `paper.tex` and run `pdflatex paper.tex` until cross-references stabilize in a standard TeX Live installation.
3. Run `python3 build_reader.py` with Pandoc and Python lxml installed. The script translates TeX to native MathML, uses `paper.aux` to match reference numbers, and writes the HTML reader and standalone BibTeX from this article's metadata.

The reader and its PNG occupy the reading path specified in the card. The site provides its shared mathematical typography and reader script. The two integration records contain exact-reader excerpts for the result note and the checked mathematical spans for the card.
