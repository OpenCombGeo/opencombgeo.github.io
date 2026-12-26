# Small-distance colorings of generic Riemannian metrics

Alexander Tolmachev · 25 December 2026 · Significance: 4/5.

## Result and scope

For every closed connected smooth manifold of dimension d≥2, a Baire-residual set in each smooth conformal class satisfies χ(Gₜ)≤2d at all sufficiently small distances simultaneously. The proof bounds the rank deficiency of the length-variation map by the number of long cyclic chains of geodesic segments, and then combines finite-dimensional Sard transversality with classical critical-graph edge bounds. A robust generalized Moser spindle gives the universal local lower bound d+2. In particular, generic closed surfaces require exactly four colors. The upper bound disproves Karabash's 2011 Conjecture 2 in sufficiently large dimensions by Frankl–Wilson's exponential Euclidean lower bound. No claim is made about measurable/Borel coloring, exact values in dimensions above two, or eventual constancy for every metric. Kloeckner’s Problem W for the constant-curvature hyperbolic plane remains outside the scope of the generic theorem. The generic-norm 2d theorem of Alon–Bucić–Davies (2026) has a distinct scope and mechanism and is credited.

## Local reproduction

The proof is analytical; no computational certificate is required. The illustration script checks the displayed spindle's unit edge lengths and regenerates the two vector PDF figures and reader PNGs. Requires standard TeX Live (pdfLaTeX, Latin Modern, AMS, needspace, geometry, hyperref, microtype, graphics and xcolor), Python 3, NumPy, Matplotlib, lxml and Pandoc with its native MathML writer.

From the source folder first run `sha256sum -c SHA256SUMS` to verify the co-located inputs. Then optionally rebuild:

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

The verified canonical finished artifacts are stored separately from source inputs in the site's standard layout. Relative to the repository root:

| Artifact | SHA-256 |
| --- | --- |
| `preprints/generic-riemannian-distance-colorings.pdf` | `ee796a4d26abe814ee86bf267632f3780b30df45aecf0f73a83067c4aed29c46` |
| `reading/generic-riemannian-distance-colorings/index.html` | `96f862fb67cb42df298aab36420b0c5266ac236f21aecd0b0209a6f74984792b` |
| `reading/generic-riemannian-distance-colorings/figure-1.png` | `71602e8b18dd1e536ccf4682055361d347d329eec0c289728352c91faca6cf7e` |
| `reading/generic-riemannian-distance-colorings/figure-2.png` | `fdae880d6d55b1e35f0141d756fd222b3a2d1da175b65a761c31b3ac5b54e3ce` |

Release source directory: `papers/generic-riemannian-distance-colorings/`. The source and reader each carry the corresponding figure PNGs. The reader's navigation assumes the collection layout.
