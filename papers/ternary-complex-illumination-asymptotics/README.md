# Sharp illumination asymptotics for ternary complex convex bodies

The article proves a sharp leading asymptotic for the fractional illumination of the convex hull of all cube-root-of-unity complex discs in dimension n. Its ordinary illumination number has the same order, and the same leading term when n is a power of three. The universal claim is a lower bound for the extremal complex illumination number, not an upper bound. The proof is entirely analytic and uses an explicit finite-field construction.

## Reproduction

The LaTeX source is paper.tex, with the included opencombgeo-journal.sty style.
Compile with pdflatex twice from this directory. The supplied figure-1.pdf is ready for compilation. To regenerate it and the matching figure-1.png, run python3 make_figure.py (NumPy and Matplotlib required). The diagram is illustrative only.

To regenerate the HTML reader, run python3 build_reader.py after compilation (Pandoc and lxml required). The reader is generated from the manuscript source using native MathML and carries the standard shared website assets when installed. No experimental data or executable verification archive is required for the analytical proof.
