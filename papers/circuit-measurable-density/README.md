# Measurable integral-distance colorings of circuit norms

Alexander Tolmachev, 27 December 2026.

This paper proves an exact arithmetic classification of measurable integral-distance-free density for genuine circuit polyhedral norms with a prime modulus. In the nonresonant branch it determines both measurable and Borel chromatic numbers. It also completes the measurable and Borel odd-distance classification of all genuine hexagonal norms. The earlier ordinary classification, the affine-regular upper bound, and the Manhattan local trimming method are credited. General resonant chromatic numbers beyond the odd-distance hexagonal case and the composite-modulus classification are not claimed.

## Files
- `paper.tex`, `opencombgeo-journal.sty`: full LaTeX proof.
- `make_figure.py`, `figure-1.pdf`, `figure-1.png`: schematic separated windows and the exact central-band geometry for three resonant masks.
- `build_reader.py`, `reader.css`: native MathML reader and typography.
- `card.json`, `citation.bib`: collection card and citation.

The proof is analytical and has no computational certificate or numerical optimization dependency. Regenerate the illustration with Python 3 and Matplotlib using `python3 make_figure.py`. Compile `paper.tex` three times with pdfLaTeX, with shell escape disabled. Generate the native MathML reader with `python3 build_reader.py` using Pandoc and lxml; `math-typography.css` and `math-reading.js` are shared public site assets.
