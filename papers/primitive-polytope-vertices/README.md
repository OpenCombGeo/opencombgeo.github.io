# Sharp vertex counts for primitive polytopes

Alexander Tolmachev, 25 December 2026. A slack-coordinate reduction and a weighted upper bound establish exact maximum vertex counts through dimension twenty and a universal asymptotic upper bound. Previously published lower constructions are credited to Rangineeni (9 December 2026).

## Build and verification

With TeX Live (`geometry`, `lmodern`, `amsmath`, `amssymb`, `amsthm`, `microtype`, `xcolor`, `graphicx`, `hyperref`), Python 3, Matplotlib, lxml and Pandoc installed, run in this directory:

```sh
python3 check_arithmetic.py
python3 figure.py
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
pdflatex -interaction=nonstopmode -halt-on-error paper.tex
python3 build_reader.py
```

The check uses exact Python integers and fractions, with no external packages. It verifies the small binomial comparisons in Section 4, the displayed exact maxima, and initial coefficients of the rational generating function in Section 5. All geometric arguments are given in the paper. The figure illustrates the result and does not serve as a computational certificate. The native-MathML reading edition is generated in `reading/primitive-polytope-vertices/` at the collection root. The standalone citation and metadata are in `citation.bib` and `card.json`.
