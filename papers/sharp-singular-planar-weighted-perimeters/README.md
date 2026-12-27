# Sharp singular weighted perimeters of planar convex bodies

Alexander Tolmachev, 27 December 2026.

The article establishes the planar case of Conjecture 1 of Csató, Giovagnoli and Roy for every singular exponent between zero and one and no symmetry restriction, with a matching logarithmic inequality. Its main step is a sharp truncated quadratic moment comparison for centrally symmetric bodies or bodies with the origin outside their interior. Equality in the singular inequalities is uniquely the centered needle, under doubled arclength; sharpness for full-dimensional bodies follows by thin rectangles. No higher-dimensional sharp theorem is asserted.

## Files and reproduction

- The complete LaTeX source inputs are paper.tex, opencombgeo-journal.sty and figure-1.pdf. Run pdflatex -halt-on-error paper.tex twice using standard LaTeX, Latin Modern, AMS and hyperref packages.
- Run python3 make_figure.py (NumPy and Matplotlib) to regenerate Figure 1. The polygon and circle in the illustration demonstrate the disk-cut identity and the comparison segment; the illustration is not a computational certificate.
- The proof is entirely analytic. No solver, numerical proof, external data, or machine-verification archive is required.
- After the TeX passes, run python3 build_reader.py (Pandoc and lxml) to build the complete native-MathML reader index.html and citation.bib.
- The public card and exact reader-bound result-overview excerpts are in card.json and integration/.
- Collection paths: preprints/sharp-singular-planar-weighted-perimeters.pdf, reading/sharp-singular-planar-weighted-perimeters/, papers/sharp-singular-planar-weighted-perimeters/.
- Verify file integrity with sha256sum -c SHA256SUMS.txt.
