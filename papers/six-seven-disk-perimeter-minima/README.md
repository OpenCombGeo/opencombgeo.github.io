# Minimum-perimeter convex hulls of six and seven congruent disks

Alexander Tolmachev, 27 December 2026.

The article proves the exact minima, including uniqueness, for six and seven congruent non-overlapping disks. It concerns the perimeter of the convex hull, not the area, second moment, or smallest circular container. The proof uses a geometric two-interior-site replacement lemma and Oler's inequality; no numerical certificate is required.

## Reproduction

- Run pdflatex -halt-on-error paper.tex twice using standard LaTeX, Latin Modern, AMS and hyperref packages. The complete source inputs are paper.tex, opencombgeo-journal.sty and figure-1.pdf.
- Run python3 make_figure.py (NumPy and Matplotlib) to regenerate the illustration of both optimal disk clusters and their convex hulls.
- Run python3 build_reader.py (Pandoc and lxml), after compiling TeX to obtain aux labels, to generate the full native-MathML HTML reader and article citation.
- The public article card and exact reader-bound Notes excerpts are in card.json and integration/.
- Collection paths: preprints/six-seven-disk-perimeter-minima.pdf, reading/six-seven-disk-perimeter-minima/, papers/six-seven-disk-perimeter-minima/.
- Verify the artifact payload with sha256sum -c SHA256SUMS.txt.
