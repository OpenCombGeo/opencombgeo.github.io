# When do the diametral balls of an optimal matching meet?

Author: Alexander Tolmachev. Research collection: OpenCombGeo, 27 December 2026.

The paper distinguishes ordinary from squared length in Euclidean Tverberg matchings. A spatial six-point example has no common point in the three balls; a different planar example has common interior but an arbitrarily small inradius at separation one. Both reproduce exactly. The paper also proves a sharp inradius for squared length and characterizes the continuous strictly increasing radial rewards that guarantee any good optimizer in all dimensions together.

## Build and verification

- Run `python3 make_figure.py` with Matplotlib to regenerate the two-panel PDF and PNG figure.
- Build the supplied LaTeX source with `pdflatex -no-shell-escape paper.tex` two or three times, until the cross-references stabilize. The project style, figure, AMS packages, hyperref and Latin Modern fonts are required.
- Run `python3 build_reader.py` with Pandoc and Python lxml installed to regenerate the HTML reader and its native MathML from the same manuscript. The published reader also uses the shared site typography and navigation.
- The nested archive `when-diametral-balls-of-optimal-matchings-meet.zip` contains a dependency-free exact verifier for the two six-point examples, its expected output, file hashes, and step-by-step instructions in `README.md`. These files are also provided in `verification/`. This computation is not needed to establish any theorem in the paper.

Integration sidecars bind card typography and the Notes outline and excerpts to the reviewed reader. The release manifest and SHA256SUMS record the exact artifact versions.

