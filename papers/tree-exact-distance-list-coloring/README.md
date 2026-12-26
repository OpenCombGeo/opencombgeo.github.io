# List colorings at exact distances in regular trees

Alexander Tolmachev · 25 December 2026 · Significance: 4/5.

## Result and scope

For the exact-distance graph of the infinite q-regular tree (q≥3, b=q−1), the list chromatic number is Θ(d log b) for odd d≥3, and Θ(d log b · (q + d log b/log d)) for even d≥4, uniformly in both parameters with absolute constants. The d=1 and d=2 values are exactly 2 and q. At fixed q, the odd- and even-distance growth orders are d and d²/log d. Ordinary coloring at even distances is the prior result of Bousquet, Esperet, Harutyunyan and de Joannis de Verclos; their energy argument also yields the weighted independence estimate reused here. The new upper bound uses local random marking along ancestor rays and the local lemma; a weighted independent-replacement construction gives the main lower bound. Alon's 1992 complete multipartite estimate handles the remaining lower bounds. This result is for the discrete vertex metric of a tree, not the continuous hyperbolic plane, and does not resolve a conjecture for all bipartite graphs (the general Alon–Krivelevich conjecture was refuted by Yu and Yu in October 2026).

## Local reproduction

The proof is analytical and requires no computational certificate. The two illustrations are schematic; `make_figure.py` recreates the vector PDF and PNG versions. Requires standard TeX Live (pdfLaTeX, Latin Modern, AMS, needspace, geometry, hyperref, microtype, graphics and xcolor), Python 3, Matplotlib, lxml and Pandoc with its native MathML writer.

From the source folder first run `sha256sum -c SHA256SUMS` for the co-located inputs. Then optionally rebuild:

```sh
export SOURCE_DATE_EPOCH=1798156800
python3 make_figure.py
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
pdflatex -no-shell-escape -halt-on-error -interaction=nonstopmode paper.tex
python3 build_reader.py
```

Byte-identical regeneration across different TeX/font/figure package versions is not assumed. The HTML stores MathML directly, without a remote math-rendering engine.

## Finished edition

The canonical finished artifacts are stored separately from source inputs in the site's standard layout. Relative to the repository root:

| Artifact | SHA-256 |
| --- | --- |
| `preprints/tree-exact-distance-list-coloring.pdf` | `9cfd424bc7b713d65822bb72db9698dfe5b51a1c69aaa955c9828b6372b3fa90` |
| `reading/tree-exact-distance-list-coloring/index.html` | `9f1e326803731c9814809f6327d4d4eec47830f3b6c2530b82106bfefae6b88f` |
| `reading/tree-exact-distance-list-coloring/figure-1.png` | `1fd9f396bcaad37f97d2d26254b630ec561bcb247f50fd2cb09ab855ac9bacd1` |
| `reading/tree-exact-distance-list-coloring/figure-2.png` | `f811a409728636ab84d7902768a4a2d9425f0b5db69c543fba5c22d53686c102` |

Release source directory: `papers/tree-exact-distance-list-coloring/`. The source and reader each carry the corresponding figure PNGs. The reader's navigation assumes the collection layout.
