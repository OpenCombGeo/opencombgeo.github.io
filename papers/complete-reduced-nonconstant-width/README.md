# Complete and reduced polytopes need not have constant width

This work characterizes the full interval of possible width-to-diameter ratios for a fixed polytope as the norm varies subject to simultaneous completeness and reducedness. The lower endpoint is specified by finitely many linear programs. A six-vertex integer polytope has the exact attainable interval [36/37,1]. No universal optimum over all polytopes is claimed.

## Reproducing the materials

Compile paper.tex twice with pdflatex, using the included opencombgeo-journal.sty. The supplied figure-1.pdf is ready for compilation. To regenerate both image formats, run python3 make_figure.py (NumPy and Matplotlib required). The diagram is illustrative only.

Run python3 build_reader.py after compilation to regenerate the native-MathML HTML reader (Pandoc and lxml required). The reader uses the shared site math assets after installation.

The exact finite arithmetic for the six-vertex example is reproduced by verify.py, using only Python 3's standard library. Run python3 verify.py without -O. See VERIFICATION-README.md or the self-contained verification.zip for the exact checks and expected output. No numerical optimization is needed for the proof.
