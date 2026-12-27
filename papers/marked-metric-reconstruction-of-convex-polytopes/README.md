# Reconstructing convex polytopes from edge lengths and a marked point

Alexander Tolmachev, 27 December 2026.

The first result proves finiteness for arbitrary marked polytopes and uniqueness for a known face lattice with a ridge mark. The second proves directed marked rigidity and unmarked equal-edge reconstruction for chordal graphs. The arguments are analytic; the polygon count is not asserted sharp and there is no claim of directed rigidity for arbitrary graphs.

Read **paper.pdf** or **index.html**. From this directory use TeX Live to run **pdflatex paper.tex** twice, and once more if the log requests it. **opencombgeo-journal.sty** and **figure-1.pdf** accompany the source. With **paper.aux** present, **python3 build_reader.py** regenerates the reader and BibTeX entry; it uses Pandoc and Python lxml. **python3 make_figure.py** reproduces both versions of Figure 1 using NumPy and Matplotlib. The diagram illustrates two proofs; no computation is used to establish a result.

**card.json** contains the question, answer and historical references. The **integration/** files bind literal card formulas and Notes excerpts to this reader. **SHA256SUMS** covers the fourteen payloads. The site supplies common reader typography and navigation.

