## Large strictly antipodal cliques in convex polytopes

Standalone OpenCombGeo research article: LaTeX source, PDF, browser reader, and site integration metadata. The proof is entirely analytic. The optional figure is an illustration of the Gale zonotope and a graph, not a computational certificate.

To regenerate the figure, run `python3 make_figure.py` (Matplotlib and NumPy). Compile the PDF with a standard LaTeX installation: `pdflatex paper.tex` twice, or until references stabilize. Run `python3 build_reader.py` with Pandoc and lxml installed to regenerate the browser reader from the LaTeX source. The public reader uses shared OpenCombGeo typography and Notes pages.

Check the packaged payload with `sha256sum -c SHA256SUMS.txt`.
