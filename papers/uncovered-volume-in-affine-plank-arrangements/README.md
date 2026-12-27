# The uncovered volume in affine plank arrangements

Alexander Tolmachev, 27 December 2026.

The article proves the conjectured lower bound for the fraction of a convex body left outside planks in three classes: centrally symmetric bodies, planks in at most two directions, and recursively eliminable directions such as the facet directions of a two-level polytope. It does not settle the conjecture for arbitrary nonsymmetric bodies. Figure 1 illustrates the inscribed rectangle used for the two-direction argument; no calculation or figure is needed to verify the proofs.

Read **paper.pdf** or **index.html**. From this directory use TeX Live to run **pdflatex paper.tex** twice, and once more if the log requests it. **opencombgeo-journal.sty** and **figure-1.pdf** accompany the source. With **paper.aux** present, **python3 build_reader.py** regenerates the reader and BibTeX entry; it uses Pandoc and Python lxml. **python3 make_figure.py** reproduces both versions of Figure 1 using NumPy and Matplotlib.

**card.json** contains the question, answer and historical references. The **integration/** files bind the literal card formulas and Notes excerpts to the accepted reader. **SHA256SUMS** covers the fourteen payloads. The site supplies common reader typography and navigation.
