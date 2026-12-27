# The Boltyanski–Gohberg bound for polyhedral norms with few facets

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

The theorem establishes the ordinary Boltyanski–Gohberg diameter-partition bound for every n-dimensional normed space with a polytopal unit ball having at most 2n+4 facets, with a uniform positive diameter reduction depending only on n. Its affine cube-section theorem works for arbitrary codimension-two offsets, including tangencies and degeneracies. A maximal determinant pivot reduces the selection of a vertex in each fiber to a two-coordinate rounding lemma with cyclic tie-breaking; compactness converts the selected vertices into genuinely diameter-reducing covers. The general conjecture and the stronger characterization of equality are not resolved.

## Build and reproducibility

- paper.tex, opencombgeo-journal.sty, figure-1.pdf: complete TeX source. Compile twice with pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex in a standard TeX Live installation.
- paper.pdf: the complete analytic proof. No numerical certificate is required for the theorem.
- make_figure.py, figure-1.png, figure-1.pdf: an original illustration of the cyclic tie convention. The script uses Python fractions and Matplotlib, checks the four exact rounding assignments and their successive midpoints, and generates the two image formats. Run python3 make_figure.py to regenerate.
- build_reader.py, index.html, reader.css: full native-MathML reader. Run the Python builder after two TeX passes using Pandoc and Python lxml. Shared collection typography and navigation use the normal site paths.
- card.json, citation.bib, integration/: catalog card, citation, reviewed literal formula spans and reader-derived Notes excerpts.
- SHA256SUMS.txt, release-manifest.json: exact file identity.

## Research and authorship disclosure

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
