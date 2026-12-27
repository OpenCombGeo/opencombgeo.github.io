# Explicit norms with extremal unit and distinct distances

Alexander Tolmachev, 27 December 2026.

This paper answers the explicit-norm question of Alon, Bucić and Sauermann in the standard precision-oracle bit model, constructing real-analytic strongly convex norms with their sharp unit and distinct distance bounds and polynomial-time approximate evaluation. The construction uses exact semialgebraic decision procedures along entire sufficiently short perturbation rays and then chooses amplitudes determined by a discrete bit-computation clock. The theorem is an asymptotic evaluation-complexity statement, not an implementation benchmark, exact real-arithmetic computation, or a claim that the symbolic searches terminate rapidly.

## Files
- `paper.tex`, `opencombgeo-journal.sty`: complete LaTeX source with the deterministic construction algorithm and its proof.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: schematic of the perturbation ray and clock cutoff.
- `build_reader.py`, `reader.css`: native MathML reader and typography.
- `card.json`, `citation.bib`: collection card and citation.

The proof is analytical and algorithmic; it does not depend on running any particular semialgebraic search or on an experimental certificate. The illustration is schematic, not experimental data. Regenerate it with Python 3 and Matplotlib using `python3 make_figure.py`. Compile the manuscript three times with pdfLaTeX, with shell escape disabled. Generate the native MathML reader with `python3 build_reader.py` using Pandoc and lxml; `math-typography.css` and `math-reading.js` are shared public site assets.
