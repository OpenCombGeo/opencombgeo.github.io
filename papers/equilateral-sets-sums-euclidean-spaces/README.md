# Equilateral sets in sums of Euclidean spaces

Alexander Tolmachev — OpenCombGeo, December 30, 2026.

The article proves the equilateral-set lower bound for every two-block Euclidean sum and every p, including the original ℓ₁ question considered by Karasev and Lin. For a fixed number of summands it also proves the same bound uniformly in p when all dimensions grow at least proportionally to their total, with no parity assumptions. This is not a solution of Petty's conjecture for all normed spaces or of the unrestricted many-summand question. The p≥2 range has a direct elementary proof.

## Reproduction

The LaTeX source is self-contained with the shared style and schematic figure. To reproduce the PDF using the existing Tectonic cache, and the HTML reader, run:

```sh
export XDG_CACHE_HOME=/path/to/writable/tectonic-cache-parent
MPLCONFIGDIR="$PWD/mpl" python3 -B make_figure.py
./compile.sh
python3 -B build_reader.py
python3 -B code/check-algebra.py
python3 -B make_verification.py
```

Dependencies: Tectonic and its cached article/AMS/Latin Modern LaTeX bundle; Python 3, Matplotlib, lxml, SymPy, Pandoc. `make_figure.py` makes a schematic illustration of a finite rank adjustment, not a numerical result. `code/check-algebra.py` is a supplementary exact check of selected scalar identities and conservative constants. The full mathematical proof is in `paper.tex`.

The article reader uses the site's native MathML typography. The project citation is in `citation.bib`. In the private author package, `author_fixture.py` and `build_integration.py` test the actual one-candidate presentation against the verified canonical 674 baseline without modifying it. These are author QA steps, not publication instructions. The private freeze includes integrity hashes and the generated PDF/reader/Notes preview. No publication is performed by these scripts.
