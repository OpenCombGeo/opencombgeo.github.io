# Structural gaps for almost-equidistant diameter sets

Alexander Tolmachev, 27 December 2026. OpenCombGeo.

This note proves effective conditional gaps below the asymptotic cardinality coefficient 2 for almost-equidistant diameter sets: bounded average degree of the short-distance graph, or bounded Hall ratio. The Hall-ratio result supplies a linear-sized induced subgraph with small independence ratio in any sequence whose size tends to twice the ambient dimension. The finite thresholds use positive inertia and the geometric upper bound d+1. The proof does not give a uniform gap for unrestricted sets, an optimal coefficient for any fixed degree, or a new general matching/partition theorem. The schematic illustrates the proof's heavy-pair selection and is not a geometric realization.

All proofs are analytic. The earlier spectral and positive-inertia bounds of Polyanskii, Yi and Schubr are credited, along with the semidefinite rank work of Deaett and Lu–Wu–Zhou. The manuscript addresses a restricted regime of Yi's Question 7.1, not the full question. Both original Yi papers were checked directly. The preceding public OpenCombGeo two-term bound concerns unrestricted almost-equidistant sets, not this short-distance structural regime.

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source.
- `paper.pdf`: compiled paper.
- `make_figure.py`, `figure-1.png`: reproducible vector/PNG schematic.
- `index.html`, `reader.css`, `build_reader.py`: reading edition and native MathML generator.
- `card.json`, `citation.bib`, `history-labels.json`: card metadata, references and citation.
- `integration/`, `build_integration.py`: literal formula spans and exact reader-derived Notes excerpts for the public adapter.

Rebuild: run `python3 make_figure.py` (Matplotlib), then `pdflatex -interaction=nonstopmode -halt-on-error paper.tex` twice (TeX Live), followed by `python3 build_reader.py` and `python3 build_integration.py` (Pandoc and lxml). The reading edition uses shared site assets; the package does not deploy the site. Verify distributed files using `sha256sum -c SHA256SUMS.txt`.

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
