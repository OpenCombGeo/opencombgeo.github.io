# The maximum number of geometric permutations of congruent balls

This package contains the English manuscript, compiled PDF, HTML reader with native MathML, a result card, a citation, the explanatory figure and its generation script. The theorem concerns non-overlapping congruent Euclidean balls. It counts line orders up to reversal, not individual lines.

## Proof certificate

The paper uses a finite exhaustive verification after the geometric reduction. The self-contained `geometric-permutations-of-congruent-balls.zip` holds the mathematical checking program, a full original output covering all 256 sign charts, a verification README with exact commands and resource requirements, and SHA-256 checksums. Extract the archive and follow its README. For convenience the same source, output and instructions are also present as `verify.cpp`, `exact-output.txt`, and `README-verification.md` alongside the manuscript. They are byte-for-byte identical; no binary is needed or supplied.

## Presentation files

Run `python3 make_figure.py` (Matplotlib) to regenerate Figure 1. Its left panel gives two transversals to four disks; its right panel illustrates the angular order of a minimal four-ball pin. Compile `paper.tex` twice with pdfLaTeX and the supplied journal style. Run `python3 build_reader.py` with Pandoc and lxml installed to regenerate the HTML reader and citation from the manuscript and its auxiliary labels. The project supplies its common reading script and typography stylesheet.

The two files under `integration/` bind the reviewed Notes excerpts and card markup to this exact reader and card. `SHA256SUMS.txt` records the release-manifest and payload hashes.
