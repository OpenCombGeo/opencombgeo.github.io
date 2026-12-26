# The exact origami cover factor of two overlapping disks

Alexander Tolmachev · 2026-12-25

The proof is analytic. The source `paper.tex` uses the common `opencombgeo-journal.sty` style. Run `pdflatex -no-shell-escape -halt-on-error paper.tex` three times with a standard TeX Live installation (AMS packages, Latin Modern, geometry, hyperref, microtype, graphicx, xcolor).

The diagrams are original. Their reproducible source is `figures.py` (Python 3, NumPy, SciPy, Matplotlib). The vector PDFs and PNG previews it produces are supplied, so figure regeneration is not required for LaTeX compilation. Rebuild the MathML edition with `python build_reader.py` (Pandoc 3.1+, lxml; run after LaTeX to obtain the equation numbers from `paper.aux`). The canonical publication PDF is in `../../preprints/two-disk-origami-cover.pdf`; the reading edition is in `../../reading/two-disk-origami-cover/`.

The article treats the arbitrary-fold cover factor of the entire family of unions of two overlapping disks. The factor-one sufficient condition is due to Aichholzer et al. (2013, 2014); we prove the converse, the exact remaining branch, and sharp attainment by a two-crease fold. No single-fold or general-sheet characterization is claimed.

