# Finiteness of radius sets in three-dimensional compact sphere packings

Alexander Tolmachev, 27 December 2026.

The article proves the three-dimensional case of the finiteness conjecture of Messerschmidt and Kikianty for every fixed finite number of radii. It also proves uniqueness of the normalized common local realizer of an entire collection of labeled link types that occurs in a compact packing and describes an effective procedure for enumerating a finite algebraic superset of all realizable radius tuples. The procedure does not decide global realizability. The theorem does not assume periodicity or positive density of individual radius classes and does not assert finiteness in dimensions higher than three.

## Files and reproduction

- The complete LaTeX source inputs are paper.tex, opencombgeo-journal.sty and figure-1.pdf. Run pdflatex -halt-on-error paper.tex twice using standard LaTeX, Latin Modern, AMS and hyperref packages.
- Run python3 make_figure.py (NumPy and Matplotlib) to regenerate Figure 1, which shows the exact spherical triangles for three neighboring unit-radius spheres and two different central radii.
- The mathematical proof is analytic and no computational certificate is required. The effective enumeration is a mathematical algorithm specified in Section 6, using real quantifier elimination. It is not a claim that the generally enormous enumeration was run or that it decides which radius sets admit a global packing.
- After the TeX passes, run python3 build_reader.py (Pandoc and lxml) to build the complete native-MathML reader index.html and citation.bib.
- The public card and exact reader-bound result-overview excerpts are in card.json and integration/.
- Collection paths: preprints/compact-sphere-packing-radius-finiteness-r3.pdf, reading/compact-sphere-packing-radius-finiteness-r3/, papers/compact-sphere-packing-radius-finiteness-r3/.
- Verify file integrity with sha256sum -c SHA256SUMS.txt.
