# Small-diameter partitions of the disk: six exact values and bounds for sixteen pieces

Alexander Tolmachev, consolidated manuscript dated 27 December 2026.

The paper treats the diameter-one disk, with exact values for nine through fourteen pieces and strict lower and nonstrict upper bounds for sixteen pieces. The separate published fifteen-piece result is only cited, not presented again as new. The introduction preserves the historical dates for the original arguments.

**Build:** From this directory, run `pdflatex paper.tex` three times with a standard TeX Live installation (the common project style and the figure PDFs are included). Shell escape is not required.

**Exact arithmetic checks:** From this directory, run:

    node checkers/ten-disk-exact-replay.cjs
    node checkers/eleven-disk-exact-replay.cjs
    node checkers/thirteen-disk-exact-replay.cjs
    python3 checkers/fourteen-disk-exact-replay.py
    python3 checkers/check-lower.py
    python3 checkers/check-upper.py

The Node and Python checkers use no external libraries. They certify the scalar and finite geometric comparisons described in the manuscript. They are not substitutes for the analytic proofs. The nine- and twelve-piece arguments require no numerical replay. The code used for several of the illustrations is included separately in `figures/`; the checked PDF illustrations are supplied so no plotting dependencies are needed to compile the article.

