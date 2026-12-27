# Sharp odd-cycle transfer in Cartesian powers of unit-distance graphs

OpenCombGeo research note, 27 December 2026. Alexander Tolmachev.

This note completely answers Question 8.3 of Almási, Axenovich and Sagdeev (arXiv:2608.07102v3): yes for each number of colors at least two and every odd starting length, no for one color. Its witnesses and all their Cartesian powers admit faithful unit-distance realizations in a common fixed Euclidean dimension. The statement concerns ordinary cycles and finite Cartesian hosts, not colorings of all ambient Euclidean points or the separate induced question. The complete-host section gives exact thresholds and explicitly leaves the three-color five-cycle threshold between ten and eleven.

## Contents and local build

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete TeX source; compile twice with `pdflatex paper.tex` in a standard TeX Live installation.
- `paper.pdf`: seven-page manuscript.
- `figure-1.png`, `make_figure.py`: analytic schematic illustration; regenerate with Python and Matplotlib.
- `index.html`, `reader.css`, `build_reader.py`: MathML article reader; regenerate after the TeX passes using Pandoc and Python with lxml.
- `card.json`, `citation.bib`, `integration/`, `build_integration.py`: card, citation and reviewed display metadata; rerun the integration builder after reader generation.
- `SHA256SUMS.txt`, `release-manifest.json`: exact file identity and local checks.

No numerical certificate or external computation is needed for the theorem. The mathematical arguments were independently reviewed by an AI agent, including bounded searches for prior work. No human or Lean verification is claimed. This package is not itself a publication or deployment.
