# Facet obstructions to integral-distance colorings of normed spaces

Alexander Tolmachev, 26 December 2026.

This work gives an ordinary chromatic lower bound for graphs on finite-dimensional normed spaces whose forbidden distances are positive integers not divisible by an integer q ≥ 2. The lower bound is controlled by the linear matroid of the actual facet normals. Infinitely many facet pairs force countably infinite chromatic number, and this and the dense generic finite upper bound imply nowhere continuity. The exact odd-distance chromatic number of the affine-regular hexagonal norm is seven.

## Exact finite verification

Run the following command using Python 3.10 or later (standard library only):

    python3 verify_hex.py

The verifier enumerates all independent masks of the 8 by 8 facet-equation grid, verifies the size distribution and the single orbit of the 256 masks of size twelve, then checks that the complement of a canonical size-twelve mask cannot be covered by five masks. The recursive search is exhaustive with only exact integer bit operations. No solver or external data is required. Expected output:

    Counter({2: 52220, 3: 32265, 1: 509, 4: 470, 5: 1}) CacheInfo(hits=1925, misses=85465, maxsize=None, currsize=85465)

The upper bound is analytic; the figure illustrates the canonical mask and the lattice triangle covering. The main matroid theorem and discontinuity result are analytic and do not depend on the script.

## Rebuilding the manuscript

Run `python3 make_figure.py` (Matplotlib and NumPy), then compile `paper.tex` with pdfLaTeX twice using the supplied project style, and run `python3 build_reader.py` (Pandoc and lxml) to reproduce the native MathML reading edition. Verify delivered files using `sha256sum -c SHA256SUMS`; PDF rebuilds may contain differing generation metadata.

The results concern general ordinary and Borel odd-distance colorings (and the more general family of forbidden integral distances), not fixed unit distances, torus partition counts, or an assertion about all nonpolyhedral norms. The cited earlier measurable, clique and generic unit-distance results are distinct.
