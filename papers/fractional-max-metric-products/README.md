# Fractional coloring of maximum-metric products

Alexander Tolmachev, 25 December 2026.

The main theorem proves a fractional product identity for norms with unit balls that are products of planar parallelohedra, intervals and Voronoi polytopes of the root lattices A_k. The proof uses a diameter-controlled patch-counting condition. It is analytic and does not rely on computer searches.

## Files
- paper.tex: manuscript (standard article, 11pt).
- opencombgeo-journal.sty: shared publication style.
- figure.py: reproducible schematic (Python 3, matplotlib).
- figure-1.png: figure used in the paper and the reading page.
- card.json: title, result and prior work.
- citation.bib: standalone citation.

Run **python figure.py** to redraw the schematic; run **pdflatex -interaction=nonstopmode -halt-on-error paper.tex** twice to compile the PDF. The reading page uses native MathML. The proof does not claim that arbitrary metric factors satisfy a multiplicative law.

Chilakamarri established the planar four-color results in *Geometriae Dedicata* 37 (1991), 345–356, doi:10.1007/BF00181411. The prior one-factor estimates are from Bachoc, Bellitto, Moustrou and Pêcher, *Discrete Comput. Geom.* 62 (2019), 497–524. The special case of a cube factor for density and the hexagonal prism case are already in Moustrou's 2017 dissertation, Chapter 4, Section 5. The contribution here is the weighted local criterion with arbitrary second metric factor. 
