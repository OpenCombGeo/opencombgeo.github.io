# Sharp Borsuk growth for weighted cut codes and a locality bound for product maps

Alexander Tolmachev, 28 December 2026. OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry.

This note proves a sharp leading asymptotic for the ordinary and fractional Borsuk numbers of **full weighted cut spaces** with a bounded edge budget, plus uniform near-extremal rigidity of the support graph, normalized weights, and enclosing radius. The lower coefficient is the classical Kahn–Kalai complete-cut/Frankl–Wilson construction. It also proves a minimum-support bound for binary linear codes, and an upper bound for **full finite Cartesian product images** with coordinate-local maps under strictly increasing aggregation of distances. These are restricted-model results, not a bound for unrestricted Euclidean Borsuk numbers, arbitrary restricted domains, maximum metrics, or dense algebraic-geometric codes.

## Files and reproduction

- `paper.tex`, `opencombgeo-journal.sty`, and `figures/star-and-fiber.pdf`: complete TeX source and illustration used in the PDF.
- `paper.pdf`: manuscript compiled from the source with pdflatex twice.
- `code/make_figure.py`: deterministic analytic drawing of a six-vertex complete cut and an active-fiber example. No numerical experiment or external data is required for the theorem. Requires Python and Matplotlib. From this directory use `MPLCONFIGDIR=/tmp/ocg-mpl python3 code/make_figure.py` to generate both `figures/star-and-fiber.pdf` and `figure-1.png`. The two panels are schematic illustrations, not computational proof certificates.
- Compile from the archive directory with `pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex` twice, using the included journal style and standard packages (geometry, fontenc, lmodern, amsmath, amssymb, amsthm, microtype, graphicx, xcolor, hyperref). For a reproducible PDF timestamp, set `SOURCE_DATE_EPOCH=1798416000` and `FORCE_SOURCE_DATE=1`. Missing TeX installation components must be installed locally; the included files do not bundle a TeX distribution.
- `card.json`, `index.html`, `reader.css`, `figure-1.png`, and `citation.bib`: the site card, native MathML reader, stylesheet, illustration preview and bibliography record. `build_reader.py` regenerates the reader and BibTeX from the exact TeX source, card, stylesheet and the `paper.aux` produced by the two-pass compile; requires Pandoc and Python lxml. `python3 build_reader.py`.
- `integration/note_public_excerpts.json` contains exact reader-derived mathematical excerpts and history labels. `integration/card_math_spans.json` has literal reviewed card span offsets and hashes. The generator `build_integration.py` takes the public OpenCombGeo site repository's `tools` directory (containing `math_markup.py` and `collect_note_public_excerpts.py`): `python3 build_integration.py /path/to/public/site/tools`. Merge entries for the exact slug into the existing canonical registries, rather than replacing those registries wholesale. The reader's two shared math assets already exist in the public site.
- `SHA256SUMS.txt` hashes the payload; `release-manifest.json` records exact payload checksums and paths. Verify with `sha256sum -c SHA256SUMS.txt` after extraction.

All mathematics is proved in the manuscript. No computation is needed for the result, and no verification claim about humans or Lean is made.

## AI Usage

An OpenAI research agent, using a multi-agent research workflow, developed the mathematical argument, checked it through independent AI-based reviews, and drafted this note. Alexander Tolmachev directs the OpenCombGeo project and curates its results. No human verification or Lean formalization is claimed.
