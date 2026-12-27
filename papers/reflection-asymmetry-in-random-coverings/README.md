# The cost of reflection asymmetry in random coverings

Alexander Tolmachev, 27 December 2026.

The article identifies Janson’s reflection penalty in dimension three with a positive average of circle energies and proves a sharp two-sided negative Sobolev estimate for comparable even normal densities. The analogous statement in higher dimensions concerns only the second variation of the biased sign law. Applications to fixed grains and higher-order difference bodies use the previously proved spatial projection-volume theorem. The spherical multipliers of the second Berg function and abstract positivity in higher-rank mixed volumes are credited to their prior sources.

* Read **paper.pdf** or **index.html** (native MathML). Rebuild the PDF with **pdflatex paper.tex** twice, keeping the journal style and figure PDF beside the source.
* Run **python3 make_figure.py** with Matplotlib and NumPy to regenerate the figure in PDF and PNG format. It shows the two projected angular gaps obtained from a pair separated by sixty degrees under the diagonal map with entries 1 and 0.48. It illustrates the angle-averaging step, and is not a numerical part of the proof.
* After compiling the PDF, run **python3 build_reader.py**, with Pandoc and Python lxml installed, to regenerate the native reader and BibTeX.
* **card.json** contains the question, answer and history. **integration/** contains current-reader Notes excerpts and literal formula spans. The analytic proofs require no external certificate. **SHA256SUMS** covers the source, figure, PDF and all site payloads.
