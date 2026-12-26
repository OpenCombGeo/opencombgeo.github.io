# Symmetric pentagons and odd girth in rational three-space

Alexander Tolmachev · 25 December 2026. Category: Chromatic numbers. The proof is analytic and uses no search, machine certificate or numerical premise. The finite rational-coordinate calculation below checks only the illustration.

## Files

- `paper.tex`, `opencombgeo-journal.sty`, `figure-1.pdf`: complete LaTeX source and figure inputs.
- `paper.pdf`: the finished, two-pass compiled preprint.
- `figure.py`: exact checks of the five coordinates, their reflection and the seven squared distances; draws the vector PDF and high-resolution preview PNG.
- `build_reader.py`, `reader.css`, `card.json`: native MathML reader, page style, catalogue card and dated history.
- `index.html`, `figure-1.png`, `citation.bib`: ready-to-serve reader, preview and canonical article citation.
- `SHA256SUMS`: hashes of the complete distributable set, excluding the checksum file itself.

## Local reproduction

Requires Python 3, matplotlib, lxml, TeX Live (pdfLaTeX, Latin Modern and standard packages), and Pandoc with its native MathML writer. In this directory:

```sh
export SOURCE_DATE_EPOCH=1798156800
python3 figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

Compare received files with `sha256sum -c SHA256SUMS` before rebuilding. Byte-identical rebuilt PDFs may also require the same installed TeX/fonts and Matplotlib versions. HTML links to the catalogue and canonical PDF assume the collection's standard directory layout; the reader's figure and MathML do not depend on network services.

## Scope

The new result classifies odd girth in rational three-space and proves the density of reflected diagonal lengths. The known bipartiteness and triangle criteria are credited. The fixed-scale integer-lattice question of Brouwer–Joe–Noble and the separate Benda–Perles chromatic-number question are not claims of this article.

