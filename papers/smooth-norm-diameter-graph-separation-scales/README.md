# Sharp separation scales for diameter graphs in smooth norms

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

This note studies exact diameter-one realizations of finite colorable graphs with a common nonedge gap. For a fixed smooth norm the worst-case gap must decrease faster than every exponential, and for uniformly smooth varying norms faster than every inverse power. Both scales are sharp for prescribed sequences in dimensions admitting sufficiently many acute centers. The general upper power under uniformly bounded C^k radial derivatives is n^{-2k/(D−1)}, for k≥2; the upper power with arbitrary varying norms is n^{-4/(D−1)}. Both are attained, up to constants, in odd D=2q+1≥3 for every fixed 2≤m≤2^q+1. The proof does not claim an exact power in even dimensions or for larger color ranges, or one norm optimizing all schedules. The earlier qualitative universal smooth norm and Banach–Mazur compactum results are explicitly credited, along with classical entropy, graph counting and smooth interpolation.

All arguments are analytical. The figure illustrates two opposing vertex patches and the corresponding set of distinct cross directions; it is not numerical evidence.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf`: complete LaTeX source; `paper.pdf`: compiled paper.
- `make_figure.py`: creates both PDF and PNG figure formats using Python 3, NumPy and Matplotlib.
- `build_reader.py`, `reader.css`, `index.html`, `citation.bib`: source-derived full native-MathML reader and citation.
- `card.json`, `history-labels.json`, `build_integration.py`, and `integration/`: result card, exact history titles, and inputs for the site's shared template for Notes and formula rendering.
- `make_metadata.py`: regenerates the card and history metadata from explicit literals, including the exact stated scope.

From the extracted directory run `python3 make_figure.py`, then `pdflatex -no-shell-escape -interaction=nonstopmode -halt-on-error paper.tex` twice, preserving `paper.aux`, then `python3 build_reader.py` and `python3 build_integration.py` (Pandoc and Python lxml required). The standalone reader and card use the catalogue's shared CSS and scripts. These scripts do not enable or deploy a site. See `SHA256SUMS.txt` for integrity verification of the distributed files.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
