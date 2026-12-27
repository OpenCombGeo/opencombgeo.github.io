# Line transversals to equal disks with cocircular centers or symmetric hulls

Alexander Tolmachev. OpenCombGeo research preprint, 27 December 2026.

- `paper.pdf` is the typeset article; `paper.tex`, `opencombgeo-journal.sty`, and `figure-1.pdf` are its LaTeX sources and vector illustration.
- `index.html` is the complete native-MathML reader. Its style sheet `reader.css` is local; the reader's relative links to the site's shared assets and Note are intentional.
- `card.json`, `citation.bib`, and the two `integration/` sidecars are the current site metadata.
- `verification.zip` contains both exact certificates and a detailed README. Unpack it and run `python3 -B -O trig_verify.py` and `python3 -B -O central_verify.py`; neither script needs nonstandard packages or network access.

For the figure, run `python3 make_figure.py` with NumPy and Matplotlib installed. To rebuild with TeX Live, run `pdflatex paper.tex` three times, then `python3 build_reader.py` with Pandoc and Python lxml installed. The compiled PDF, PNG and HTML are included.
