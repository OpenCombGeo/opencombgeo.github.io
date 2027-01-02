# The volume exponent for diameter partitions of repeated normed spaces

Alexander Tolmachev, 2 January 2027 · v3 (first published 1 January 2027)

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/diameter-partitions-repeated-normed-spaces-v3.pdf) · [Read online](../../reading/diameter-partitions-repeated-normed-spaces-v3/index.html) · [Overview and history](../../notes/diameter-partitions-repeated-normed-spaces/index.html)

At any fixed contraction strictly between zero and one, the volume exponent is sharp exactly for ℓ₁ sums of Euclidean spaces at power one and inner-product norms at power two.

For strictly convex blocks at any finite outer power greater than one, except Euclidean blocks at power two, diameter cells can cover almost all the volume at exponentially lower cost than translates need for any fixed positive fraction. For full coverage the gap holds in particular for strictly convex planes even for a range of powers below two, with the same exception. No universal block length recovers the full partition rate.

## Edition history

- **v3, 2 January 2027.** Theorem 8 separates partial coverage costs without smoothness or symmetry assumptions. Theorem 7 extends the full coverage separation, in particular to strictly convex blocks real analytic off zero, and to all strictly convex planes for $2(\sqrt{39}-3)/5<p<\infty$, with the same Euclidean quadratic exception. For strictly convex blocks with $1<p<2$, a single admissible point (Definition 6) suffices for every contraction in any dimension. Theorem 10 approximates the logarithmic fractional coloring costs per letter of all strong powers of any nonempty finite simple graph, with an additive shift of $\log 4$. Corollary 11 rules out a universal cutoff for joint diameter labels. The unbounded error is measured per block, not per ambient dimension. The question for each fixed choice of parameters remains open.
- [v2, 1 January 2027](../../preprints/diameter-partitions-repeated-normed-spaces-v2.pdf). The second edition completed the volume classification for arbitrary norms, gave formulas for full and partial coverage, and established exponential separation from translates for mixed norms with both powers finite and greater than one, except at outer power two with a Euclidean block.
- [v1, 1 January 2027](../../preprints/diameter-partitions-repeated-normed-spaces.pdf). The first edition related sharpness to a convolution identity and treated smooth and polyhedral norms.

## Reproduction

Run in this edition’s source directory in a local checkout. Use Python 3.12 with lxml 6.1.1, Matplotlib 3.10.8, NumPy 2.3.5 and DejaVu Serif and Sans, Pandoc 3.1.11.1 and Tectonic 0.17.0. Export absolute paths for TECTONIC_BUNDLE (journal profile, hyperref 2022-02-21 v7.00n) and XDG_CACHE_HOME (writable cache). The supplied figures suffice; to redraw them, run `python3 -B make_figure.py` before compiling.

    sh compile.sh
    python3 -B build_reader.py
    cmp paper.pdf ../../preprints/diameter-partitions-repeated-normed-spaces-v3.pdf
    cmp index.html ../../reading/diameter-partitions-repeated-normed-spaces-v3/index.html

Keep paper.aux from compilation for the reader. Both outputs are created in the source directory. Use the linked reader above for the correct relative asset and navigation paths. Exact comparisons require matching software, fonts and bundle. The proof does not depend on computation.
