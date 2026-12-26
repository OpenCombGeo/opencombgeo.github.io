# The exponential chromatic rate of isosceles triangles in the maximum norm

Alexander Tolmachev, 25 December 2026. Part of OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry.

This note determines the exponential rate for the chromatic number of high-dimensional maximum-norm spaces with forbidden isosceles triangle T(a,a,c), for all real 0 < a < c ≤ 2a. The new matching lower rate applies to every nondegenerate short-equal-side triangle, including irrational ratios, and resolves the specific T(2,2,3) question in Section 8 of Frankl, Kupavskii and Sagdeev, *Max-norm Ramsey theory*, European J. Combin. 118 (2024), 103918. The upper rate, the degenerate endpoint, and the other isosceles cases were known. The general Cartesian-product conjecture and scalene case are not resolved here.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`: manuscript source and common publication style.
- `paper.pdf`: compiled manuscript.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: illustration of the two compression steps, with reproducible generation script (requires Matplotlib).
- `index.html`, `reader.css`, `build_reader.py`: reading edition with native MathML; generation requires Pandoc and lxml.
- `card.json`: catalogue metadata.
- `SHA256SUMS`: checksums of the supplied article files.

The proof is entirely analytic and uses no computational certificate. Run `python3 make_figure.py` to recreate the figure, `pdflatex paper.tex` twice to compile the PDF, and `python3 build_reader.py` to recreate the reading edition. The hashes describe the delivered files, not necessarily byte-identical fresh PDF or figure compilations.
