# Measurable chromatic stability in normed spaces

Alexander Tolmachev, 27 December 2026.

The paper proves Hausdorff lower semicontinuity of the weak measurable unit-distance chromatic number at strictly convex norm balls, including nonsmooth perturbations. The ordinary/measurable separation in analytic norms uses this perturbation theorem and the published generic-norm method. The proof is analytical and has no computational certificates.

Reproduce the PDF: compile `paper.tex` with `pdflatex` twice, or until references stabilize. The bundled `opencombgeo-journal.sty` is the common publication style. The standalone card illustration is an inscribed regular 12-gon and exact supporting-normal schematic; regenerate it with `python3 make_figure.py` (NumPy and Matplotlib). It illustrates the geometric estimate, not the ordinary chromatic number of that specific polygon.

Reproduce the HTML reader: with Pandoc and Python lxml installed, run `python3 build_reader.py` in this directory after compiling the PDF. It converts the source to native MathML and obtains equation and theorem numbers from the LaTeX auxiliary file. The card metadata and BibTeX use the canonical OpenCombGeo routes. Only public prior literature and the already public related compact-distance-set preprint are cited.

