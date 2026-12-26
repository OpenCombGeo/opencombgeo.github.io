# Degeneracy of penny graphs on Hadamard surfaces

Alexander Tolmachev, 26 December 2026.

The paper proves a structural elimination order for finite equal-disk contact graphs on every Hadamard surface. Such graphs are 3-degenerate and 4-choosable, or 2-degenerate and 3-choosable when triangle-free. The uniform bounds are sharp in the hyperbolic plane. The proof uses a winding argument on the visual boundary, a short direction-cap lemma and the non-expansive behavior of asymptotic rays. Eppstein's Euclidean results, including the stronger four-low-degree-vertices conclusion, are credited. The article makes no claim to solve contact-density or edge-number conjectures.

## Reproduction

The proofs are analytic. Run `python3 make_figure.py` (Matplotlib) to render the geometric illustration and sharp examples, compile `paper.tex` twice with pdfLaTeX, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the native MathML reading edition. The package contains the common publication style, figure PDF/PNG, article PDF, reader, card, and source files. Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
