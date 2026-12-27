# Unit distances in centrally symmetric convex polygons: a logarithmic deficit

Alexander Tolmachev, 27 December 2026.

For every even n at least 2, this note constructs n centrally symmetric points in strictly convex position in the Euclidean plane determining at least 2n−3 ceil(log₂(n/2+1)) unit distances. It improves Ábrego and Fernández-Merchant's 2002 square-root deficit to logarithmic. Their circle-intersection primitive and upper bound are credited; their constant-deficit conjecture remains open. The proof is an exact finite recursive construction with a common, sufficiently small positive parameter. The drawing is a limiting-coordinate illustration, not an isometric drawing of the point set.

## Files

- `paper.tex`, `opencombgeo-journal.sty`, `paper.pdf`: the complete manuscript and its typeset edition.
- `figure-1.pdf`, `figure-1.png`, `make_figure.py`: the two-panel construction illustration and generator.
- `verify_example.py`: exact rational verification of the illustrative seven-label chain with anchors at 0, 1, and 7, all six decreasing slopes, and the 19 constructive incidences. This checks only the example; the actual Euclidean distances follow from the exact circle construction in the proof.
- `card.json`, `citation.bib`: result metadata, prior history and standalone citation.
- `index.html`, `reader.css`, `build_reader.py`: native MathML reading edition, stylesheet and generator.
- `build_integration.py`, `integration/card_math_spans.json`, `integration/note_public_excerpts.json`: reviewed literal spans and reader-derived overview excerpts, ready for the current site renderer.
- `SHA256SUMS`, `release-manifest.json`: integrity and integration metadata.

## Reproduction

Run `python3 verify_example.py` to check the model using only the Python standard library. Generate the drawing with `python3 make_figure.py` (Matplotlib and NumPy). Compile `paper.tex` with pdfLaTeX until references stabilize (TeX Live, Latin Modern, AMS packages, hyperref, microtype, xcolor and graphicx). Run `python3 build_reader.py` (Pandoc and lxml), using the resulting `paper.aux`, and `python3 build_integration.py`. The paper's date is retained; generation metadata may differ between builds. Verify the delivered files with `sha256sum -c SHA256SUMS`.

Relative reader and preprint links in the card and HTML are intended for the OpenCombGeo site layout.

## Research and authorship disclosure

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
