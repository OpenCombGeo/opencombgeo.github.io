# Edge-length rewards and Tverberg tours

Alexander Tolmachev, OpenCombGeo, 27 December 2026.

The paper separates the open existence problem for Hamiltonian cycles with a common point in their diametral balls from the question of selecting such a tour by an additive reward. Each continuous strictly increasing edge reward has a unique maximizing tour with no common point on some Euclidean configuration. For squared-length maximization, the loss can be controlled: increasing the ball radii by a factor of the square root of three halves suffices even for local optima under exchanges of at most three edges. The constant is not claimed to be best possible.

## Reproduce the six-point example

Open the nested archive `edge-length-rewards-and-tverberg-tours.zip`, or use the identical `verification/` directory. Run `python3 -B verify_tours.py` from that directory. Its README documents the inputs, the enumeration, actual and expected output, file-integrity checks, and why the exact arithmetic certifies nonintersection for one tour and strict intersection for another. No third-party packages are required.

## Rebuild the manuscript and reader

1. With Python and Matplotlib installed, run `python3 make_figure.py` to regenerate the schematic in PDF and PNG format.
2. Run `pdflatex -no-shell-escape paper.tex` two or three times, until the cross-references stabilize. The bundled project style uses the standard AMS and Latin Modern packages and hyperref.
3. With Pandoc and Python lxml installed, run `python3 build_reader.py` to regenerate the HTML reader and native MathML after building the PDF. On the site, the reader uses the shared typography, navigation, and math scripts.
4. The release manifest and SHA256SUMS record the exact original files. Integration sidecars bind card typography and the Notes outline and excerpts to the reviewed reader.
