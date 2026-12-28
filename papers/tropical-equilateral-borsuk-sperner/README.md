# Equilateral sets and the Borsuk number of the tropical norm

Alexander Tolmachev, 28 December 2026. OpenCombGeo.

This note proves Swanepoel's 2007 Conjecture 26 (revisited as Rosenmann's 2026 Conjecture 6.6) for the variation norm on the quotient of R^(n+1) by the all-ones line. The equilateral number, finite Borsuk number, and unrestricted Borsuk number are all the central binomial coefficient with n+1 as upper index. For finite sets of diameter at most one, the proof associates incomparable Boolean-lattice labels to distance-one pairs through the sources of directed graphs of tight coordinate differences. It then uses an enclosing polytope and compact convex covering sets to obtain genuinely smaller-diameter pieces even for arbitrary bounded sets, not just finite sets. Every maximum equilateral set in quotient dimension n≥3 is a translate of a scaled complete middle-layer indicator family; the earlier dimension-three and dimension-four equality cases are credited, and the new rigidity is in dimensions n≥5. The classical spherical case, lower construction, Sperner/Dilworth theorems, alcoved envelopes and tight face graphs, and Euclidean polytopal vertex reduction are prior. No whole-space unit-distance chromatic result or Euclidean Borsuk result is claimed, nor a classification of maximal-by-inclusion sets.

All mathematical proofs are analytic. The figure illustrates the three tight-coordinate graphs of a tropical equilateral triangle, not a computational certificate or an assumption in the proof. The code checks the displayed triangle's distances and tight graphs in exact integer arithmetic after scaling its centered representatives by three.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf`: complete LaTeX source; `paper.pdf`: compiled note.
- `make_figure.py`: generates both figure formats, using Python 3, NumPy and Matplotlib.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: complete source-derived native-MathML reader and citation.
- `card.json`, `build_integration.py`, and `integration/`: exact catalogue metadata and inputs for the shared Notes and formula renderer.

From the extracted directory, run `python3 make_figure.py`, then `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex` twice, keeping `paper.aux`. With Pandoc and Python lxml installed, run `python3 build_reader.py`. For the shared public renderer and Notes extractor run `python3 build_integration.py /path/to/current/public/tools`. These scripts do not publish or deploy a website. The reader and card use the catalogue's shared CSS and scripts. Run `sha256sum -c SHA256SUMS.txt` before rebuilding to verify the exact distributed payload.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
