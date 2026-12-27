# Open Tverberg tours near a concurrent pairing

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

The paper proves a strict tour theorem for independently sized pairs on opposite rays and characterizes its centered orthogonal exceptions. It also gives a two-sided estimate for the power margin after unrestricted small perturbations, an odd-site result for symmetric cores, and an exact four-site classification. It does not assert unrestricted existence in higher dimensions. All proofs are analytic; the figure is explanatory.

## Rebuild

- Run `python3 make_figure.py` with NumPy and Matplotlib to regenerate the PDF and PNG figure from the displayed coordinates.
- Build the supplied LaTeX source with `pdflatex -no-shell-escape paper.tex` two or three times, until the cross-references stabilize. The bundled project style uses the standard AMS and Latin Modern packages and hyperref.
- After building the PDF, run `python3 build_reader.py` with Pandoc and Python lxml installed. This regenerates the reader and its native MathML from the same source. The published reader also uses the shared site typography and navigation.
- The release manifest and SHA256SUMS record the exact original files. The two integration sidecars bind card typography and the Notes outline and selected excerpts to the reviewed reader.
