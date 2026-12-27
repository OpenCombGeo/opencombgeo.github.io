# Double pinning and the transversal Helly number of disjoint unit balls

This package contains a proof of a lower bound for disjoint unit balls with no common line, together with a sharp statement for families that admit exactly two transversals. The construction and the proof are explicit in every dimension at least three. They do not rely on code, numerical optimization, or a separately stored certificate.

## Reproducing the presentation

1. Run `python3 make_figure.py` with Matplotlib installed. This regenerates the vector and PNG versions of Figure 1. Its left panel enlarges the angle at the two shared balls for clarity. Its right panel uses the actual three-dimensional construction with a nonuniform plotting scale.
2. Run `pdflatex -no-shell-escape paper.tex` twice, with pdfLaTeX, Latin Modern and the standard AMS and graphics packages installed. Keep the included `opencombgeo-journal.sty` and `figure-1.pdf` beside the manuscript.
3. With Pandoc and Python lxml installed, run `python3 build_reader.py` to regenerate the HTML reader and BibTeX citation. The reader uses the site's shared typography and reading script.

The two files under `integration/` bind the reviewed Notes excerpts and card formula spans to this exact reader and card. `SHA256SUMS.txt` lists the release manifest and its payload.
