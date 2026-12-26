# Quantum coloring and orthogonal rank below the Hamming threshold

Alexander Tolmachev, 26 December 2026.

The paper proves a uniform logarithmic-order law for the quantum chromatic number and both orthogonal ranks of exact-distance Hamming graphs when the alphabet size is fixed, the relative distance is bounded away from zero and lies below or at the critical threshold. It also identifies the exact smallest adjacency eigenvalue for generic standardized deficits of bounded order. Prior binary exponential lower bounds, character representations, root-based techniques, spectral ratio bounds and the degree-two minimum window are explicitly credited. The proof does not assert an exact quantum chromatic number.

## Reproduction

The proofs are analytical and do not depend on numerical experiments. The figure illustrates the Hermite index regimes from the polynomial recurrence; its numerical root locations are for visualization only. The plotting code checks the defining signs at each displayed interval midpoint.

1. `python3 make_figure.py` (NumPy and Matplotlib).
2. `pdflatex -halt-on-error paper.tex` twice, using the supplied style file.
3. `python3 build_reader.py` (Pandoc and lxml), to produce the native MathML reading edition using the compiled equation labels from `paper.aux`.

Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
