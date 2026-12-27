# Exact atomic clique masses and local perturbations in the unit-disk degree–clique problem

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

This note addresses the continuum degree–clique inequality in the planar unit-disk problem. The earlier public stratified-measure theorem already proves the global stripe inequality for finite or periodic transverse measures, including atoms, and the exact formula for strictly positive continuous periodic transverse densities. Here the exact closed-window formula is extended to every locally finite transverse measure, with both boundary atoms retained, and to planar norms with centered sections. We derive an endpoint-event equality criterion for purely atomic periodic Euclidean stripes with finitely many atoms per period, classify the equality spacings of equally weighted line lattices, and prove sparse equality rigidity. A separate local result establishes strict inequality along every fixed nonzero finite Fourier direction of mean zero in a planar period lattice, with a uniform neighborhood under a finite-spectrum nonresonance hypothesis. The general finite unit-disk graph conjecture and arbitrary planar densities remain open.

The earlier public result is *Sharp degree-to-clique bounds for stratified measures*, OpenCombGeo, 27 December 2026, https://opencombgeo.github.io/preprints/stratified-degree-clique.pdf (Theorems 1–2 and the pointwise construction in Section 3, inequality (13)). The earlier global inequality and the classical antimonotone coupling are not claims of novelty in this sequel.

## Build and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source. Run `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex` twice in a standard TeX Live installation.
- `paper.pdf`: complete analytic proofs. Neither a numerical certificate nor a formal proof kernel is claimed.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: illustration of the first exact equality spacing and the alternating semicircle parity difference. Run `python3 make_figure.py` with NumPy, SciPy and Matplotlib to regenerate. The script checks the displayed first-spacing geometry and numerically locates the first six roots by bracketing; it should print `First exact spacing and six illustrative roots checked.` The analytic root existence, uniqueness and asymptotics are proved in the manuscript, not inferred from the illustration.
- `build_reader.py`, `index.html`, `reader.css`: complete native-MathML reader. Run `python3 build_reader.py` using Pandoc and lxml after the two TeX passes, so exact theorem and equation numbers are available from the auxiliary file. The deployed reader additionally uses public OpenCombGeo shared mathematics assets.
- `card.json`, `citation.bib`, `integration/`: card metadata, citation, literal formula spans and exact reader-derived Notes excerpts. Run `python3 build_integration.py PATH/TO/PUBLIC/SITE/tools` with the current public OpenCombGeo tools directory. It uses only reader text and the canonical public parser and excerpt sanitizer.
- `SHA256SUMS.txt`, `release-manifest.json`: identity of the packaged artifacts.

## Research and authorship disclosure

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
