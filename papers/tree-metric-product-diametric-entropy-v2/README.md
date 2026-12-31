# Diameter bounds for products of tree metrics

[Current PDF](../../preprints/tree-metric-product-diametric-entropy-v2.pdf) · [Read online](../../reading/tree-metric-product-diametric-entropy-v2/index.html) · [History](../../notes/tree-metric-product-diametric-entropy/index.html#history) · [First edition](../../preprints/tree-metric-product-diametric-entropy.pdf)

Alexander Tolmachev · 31 December 2026 · v2

The first edition gave an entropy estimate for the largest bounded-diameter subset of a finite product of tree metrics and partition estimates for transitive factors. This edition preserves those results, reduces the logarithmic-size error to logarithmic order in the number of coordinates for bounded alphabets, and treats diameter partitions without transitivity. It also proves a uniform cost-covering theorem for finite alphabets and a diameter-partition estimate for continuous boxes in the sum metric, with no restriction on side-length ratios.

The variational rate-distortion functional is classical. The new estimates compare it at finite length with the number needed to cover every word and, for trees, with the number of arbitrary diameter-bounded parts. They do not assert this comparison for general graph metrics. In the finite Euclidean representation the tree sum distance is a squared distance, not the Euclidean distance.

## Reproduction

The proofs are analytic. The figure illustrates the weighted Hamming example and is not a computational certificate. In a working copy of this checkout use Python 3, Matplotlib, NumPy, Pandoc, lxml and Tectonic with a writable TeX bundle cache in XDG_CACHE_HOME. Use the card from the same commit as the article to rebuild the reader.

    cp ../tree-metric-product-diametric-entropy/card.json .
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

The build produces paper.pdf and index.html. The first-edition source, article, reader and illustration have separate, preserved paths. See the article for the precise scope and AI usage.
