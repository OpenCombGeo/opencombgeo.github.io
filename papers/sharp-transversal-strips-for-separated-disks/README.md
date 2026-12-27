# A sharp transversal strip for separated congruent disks

Alexander Tolmachev. OpenCombGeo research preprint, 27 December 2026.

- `paper.pdf` is the typeset article. `paper.tex`, `opencombgeo-journal.sty`, and the vector illustration `figure-1.pdf` are its TeX inputs.
- `index.html` is the full native-MathML reader. Its links to the shared site assets and Notes are relative by design; `reader.css` is included.
- `card.json`, `citation.bib`, and the two `integration/` sidecars are publication metadata.
- `verification.zip` contains three exact verifiers, the local nonnegative integer multipliers, and a detailed README with commands, expected counts, and interpretation.

To verify the mathematical certificate, extract `verification.zip` and run `python3 -B -O verify_separated.py`, `python3 -B -O five_global_verify.py` and `python3 -B -O five_local_verify.py` in the extracted directory. No external packages, numerical solver, or network access are needed.

To recreate the figure, use Python 3 and Matplotlib and the adjacent verification.zip to run `python3 make_figure.py`. To reproduce the PDF and reader with their usual build dependencies, run `pdflatex paper.tex` three times, then `python3 build_reader.py` (Pandoc and lxml). The finished PDF, figure, and reader are included.
