# Helly numbers of exponential lattices in all dimensions

Alexander Tolmachev, 27 December 2026.

The article proves finiteness of Helly numbers for exponential lattices in every dimension, with an explicit recurrence and the uniform bound of order (1 + 1/log a)^(d−1) for fixed dimension. This gives an upper-bound improvement in the planar asymptotic question of Arun and Dillon. It also extends the planar rationality criterion for mixed bases to every dimension. The prior 2026 Jig formal proof in dimension three already uses homogeneous coordinates, transitive coloring and a staircase construction; these ideas are explicitly credited. The new proof uses dimension reduction along relative exponent levels and a dimension-independent positive contraction argument. The exact Helly numbers and the optimal asymptotic growth are not claimed.

## Files and reproduction

- The complete LaTeX inputs are paper.tex, opencombgeo-journal.sty and figure-1.pdf. Run pdflatex -halt-on-error paper.tex twice in this directory (a standard LaTeX installation with Latin Modern, AMS and hyperref packages).
- Run python3 make_figure.py to regenerate the illustrative exponent matrices using NumPy and Matplotlib. The script checks the exact integer scaling relation. The proof does not depend on the figure or numerical computation.
- After the TeX passes, run python3 build_reader.py (Pandoc and lxml) to regenerate the complete native-MathML reader index.html and citation.bib.
- The reader uses common collection math typography and reflow assets. Card metadata and exact reader-bound result-overview excerpts are in card.json and integration/.
- In the collection the PDF belongs at preprints/exponential-lattice-helly-all-dimensions.pdf, the reader and PNG at reading/exponential-lattice-helly-all-dimensions/, and sources at papers/exponential-lattice-helly-all-dimensions/.
- Verify file integrity with sha256sum -c SHA256SUMS.txt.
