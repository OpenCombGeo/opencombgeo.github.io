# A sharp curvature threshold for relaxed packing colorings of the hyperbolic plane

Alexander Tolmachev, 26 December 2026.

The paper proves that the continuous relaxed packing coloring problem of Bacher has a sharp curvature threshold in the hyperbolic plane: a finite Borel coloring exists iff κ < 2 log 3. At or beyond the threshold nonexistence holds in all real hyperbolic dimensions at least two. The proof uses an interval obstruction, a recursive variable-width horizontal word, and a finite dyadic schedule of horocyclic bands. The prior horocyclic arrangement for ordinary distance coloring is explicitly credited to Székely and Kloeckner. No conclusion is claimed for positive higher-dimensional cases, minimum palette size or the discrete square-grid problem.

## Reproduction

The proofs are analytic. Run `python3 make_figure.py` (Matplotlib) to render the horizontal word illustration and schematic vertical schedule, compile `paper.tex` twice with pdfLaTeX, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the native MathML reading edition. The package contains the common publication style, figure PDF/PNG, article PDF, reader, card, and source files. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
