# A strict gap between Szlam and chromatic numbers of proper planar metrics

Alexander Tolmachev, 27 December 2026.

The paper resolves the existence question of a strict Szlam-versus-chromatic gap, even in the class of proper planar translation-invariant metrics that induce the usual topology. It also gives strict separation for a compact union of real distances on the line. The finite cyclic graph and its optimal-coloring rigidity are checked exhaustively in an exact, small, stand-alone verifier. The analytic passage to all real coordinates and arbitrary real translating vectors is proved in the paper.

## Files
- paper.tex, opencombgeo-journal.sty: complete LaTeX proof.
- verify_szlam.py, verification-README.md: the exact finite certificate and full reproduction instructions, also in the verification ZIP.
- make_figure.py, figure-1.pdf, figure-1.png: selected-cell illustration and quotient coloring, generated from the definitions.
- build_reader.py, reader.css: native MathML reader and typography.
- card.json, citation.bib: collection card and citation.

Run python3 -B verify_szlam.py (no third-party dependencies, and do not use -O). Consult verification-README.md for the exact expected output. Run python3 make_figure.py (NumPy and Matplotlib) to regenerate the illustration. Compile paper.tex three times with pdfLaTeX, disabling shell escape. Use python3 build_reader.py (Pandoc and lxml) to generate the native MathML reader. Shared mathematical typography and reader scripts are provided by the public site assets.
