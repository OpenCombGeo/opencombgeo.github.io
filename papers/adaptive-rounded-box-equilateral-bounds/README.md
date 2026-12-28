# Energy-adaptive rank bounds for equilateral sets in rounded boxes

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

For an arbitrary axis-aligned box rounded by a positive multiple of an ordinary ell-p ball, this note improves the uniform equilateral-number bound to order at most d^(1+1/(2p)) log(2d) for each fixed positive integer p, and at most d^(1+1/(2p)) log^3(2d) for each fixed real p>=1. In particular Euclidean rounding has upper order d^(5/4) log(2d), improving the previous d^(3/2) estimate. The key energy-adaptive count-band partition bounds the nuclear approximation error of an individual clipped displacement kernel by a multiple of the square root of its entry sum. The integer case has exact polynomial off-cell blocks; the real-power case uses elementary hierarchical block approximations. The earlier clipped displacement reduction, integral factorization and final negative-subspace argument are credited. No solution of the conjectured linear bound or matching lower bound is claimed.

The figure uses two explicitly listed ten-entry scalar arrays. It displays their monotone coordinate counts, dyadic cuts, and the corresponding same-cell and off-cell kernel entries for the base partition. It is an illustration, not a computational proof or exhaustive certificate.

## Reproduction

The LaTeX source is paper.tex, with the shared style opencombgeo-journal.sty. The compiled note is paper.pdf. The script make_figure.py generates the figure PDF and PNG using Python 3, NumPy and Matplotlib.

From an extracted archive, run:

    python3 make_figure.py
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex
    python3 build_reader.py
    python3 build_integration.py /path/to/current/public/tools

The two LaTeX passes preserve paper.aux, which the reader generator uses to transfer statement, section and equation references. The reader generator requires Pandoc and lxml. The integration step uses the current public OpenCombGeo shared renderer and Notes extractor; it writes the two local sidecars only and does not publish or deploy anything. The files card.json, citation.bib, reader.css and index.html are the catalogue metadata, citation and native-MathML reader. Check payload integrity using SHA256SUMS.txt.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
