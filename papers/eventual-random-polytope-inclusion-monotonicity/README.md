# Eventual inclusion monotonicity of random polytope volumes

Alexander Tolmachev, 27 December 2026.

The article answers the dimension-only eventual inclusion-monotonicity question for the expected volume of a random polytope. It provides an explicit sufficient sample threshold and quantitative comparison, and additionally proves eventual monotonicity of positive volume moments, inverse moments (in the opposite direction), and the logarithmic moment for every fixed parameter. The threshold is not claimed to be optimal. Earlier fixed-small-sample counterexamples and the classical anchored-simplex inequality and Crofton variation are credited.

## Files and reproduction

- The complete LaTeX source inputs are paper.tex, opencombgeo-journal.sty and figure-1.pdf. Run pdflatex -halt-on-error paper.tex twice using standard LaTeX, Latin Modern, AMS and hyperref packages.
- Run python3 make_figure.py (NumPy and Matplotlib) to regenerate the illustrative cap diagram. Proofs are analytic; no numerical certificate is required.
- After the TeX passes, run python3 build_reader.py (Pandoc and lxml) to build the complete native-MathML reader index.html and citation.bib.
- The public card and exact reader-bound result-overview excerpts are in card.json and integration/.
- Collection paths: preprints/eventual-random-polytope-inclusion-monotonicity.pdf, reading/eventual-random-polytope-inclusion-monotonicity/, papers/eventual-random-polytope-inclusion-monotonicity/.
- Verify file integrity with sha256sum -c SHA256SUMS.txt.
