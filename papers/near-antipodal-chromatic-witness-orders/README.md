# Sharp orders for finite chromatic witnesses on nearly antipodal spheres

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

For fixed k ≥ 3 and n ≥ k, the paper identifies the sharp order Θ(δ^{−(k−2)}) of the smallest finite point set on the unit sphere in R^n that needs at least k colors when edges have exact angular distance π−δ. In critical ambient dimension k−1 the same order is achieved along controlled angle sequences; a uniform upper bound there is not proved. The lower bound applies to near-antipodal threshold graphs as well. The upper proof quantitatively refines the earlier layered exact-angle construction of Cherkashin and Voronov and uses Lovász's latitude embedding; known full-sphere chromatic bounds are not claimed as new. These are exact-distance graphs, not diameter graphs.

## Build and reproducibility

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete source. Run `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex` twice in a standard TeX Live installation.
- `paper.pdf`: complete analytic proof. No numerical certificate is required for the theorem.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: illustrative layered realization for q=11. Run `python3 make_figure.py` with NumPy, SciPy and Matplotlib to regenerate. The script numerically solves the scalar recurrence and checks its displayed edge inner products to tolerance 10^-9. This illustration does not certify the angular existence proof or the asymptotic theorem; those are analytic.
- `build_reader.py`, `index.html`, `reader.css`: complete reader. Run `python3 build_reader.py` using Pandoc and lxml after the two TeX passes, so the exact equation and theorem numbers are available from the auxiliary file.
- `card.json`, `citation.bib`, `integration/`: card and citation, literal formula spans and reader-derived Notes excerpts. `build_integration.py` regenerates both sidecars using the current public site's `tools/` directory, passed as its argument. It uses only reader text and the public canonical parser/excerpt sanitizer.
- `SHA256SUMS.txt`, `release-manifest.json`: exact file identity of the packaged artifacts.

## Research and authorship disclosure

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
