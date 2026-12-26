# Induced odd cycles in Cartesian powers of graphs

Alexander Tolmachev, 26 December 2026.

This paper answers Question 8.4 of Almási, Axenovich and Sagdeev (arXiv:2608.07102v3). Their finite-host hypothesis forces monochromatic induced C_{2s+1} in sufficiently large Cartesian powers for every s≥ℓ+4. The proof uses an induced deletion-word gadget and their Cube Layered Lemma. The Euclidean corollary gives the eventual equality for induced long odd-cycle colorings in fixed dimension; the ordinary equality is prior. The threshold is not claimed optimal.

## Reproduction

The proof is analytical. The figure script checks the exact Hamming adjacencies of the base eleven-cycle as a consistency check, and draws its labeled graph; the theorem does not depend on computational verification.

1. `python3 make_figure.py` (Matplotlib).
2. `pdflatex -halt-on-error paper.tex` twice, using the supplied style file.
3. `python3 build_reader.py` (Pandoc and lxml), to produce the native MathML reading edition using the compiled equation labels from `paper.aux`.

Verify the delivered files with `sha256sum -c SHA256SUMS`. PDF rebuilds may contain differing generation metadata.
