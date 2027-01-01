# Contact numbers and degrees in totally separable packings

Alexander Tolmachev · 1 January 2027 · v3 (first published 21 December 2026)

[PDF](../../preprints/separable-contact-degrees-v3.pdf) · [Read online](../../reading/separable-contact-degrees-v3/index.html) · [Overview and history](../../notes/separable-contact-degrees/index.html) · [Second edition](../../preprints/separable-contact-degrees-v2.pdf) · [First edition](../../preprints/separable-contact-degrees.pdf)

For smooth strictly convex bodies the leading contact-deficit coefficient equals the dimension. The integer-lattice maximum is attained for all sufficiently large sizes in dimensions three and four; every maximizer then has at most three and six centers, respectively, outside a translated Auerbach lattice. In every fixed dimension the gap to the lattice maximum is bounded. The sharp deficit order holds under either regularity assumption, and the earlier degree and local rigidity results are retained.

## Changes

Establishes the sharp leading contact-deficit coefficient and quantitative lattice-box stability, proves eventual lattice optimality in dimensions three and four with explicit exceptional-center bounds, and obtains a bounded error in every fixed dimension and the sharp continuous bound with equality classification. Also answers both uniform contact-deficit questions of Bezdek and Naszódi under either regularity assumption, while retaining the earlier degree results.

## Reproduction

The earlier figure and finite-star data are retained. The exact verification script is extended to check the four-dimensional sector comparison. To check the rational witnesses and rebuild, use Python 3, lxml, Pandoc, and Tectonic. Set TECTONIC_BUNDLE to an absolute path to the populated local offline bundle and XDG_CACHE_HOME to the matching cache.

    python3 -B verify.py
    sh compile.sh
    python3 -B build_reader.py

Keep paper.aux until the reader has been built. The reader uses shared site assets and is served alongside reader.css and figure-1.png. The four-dimensional lattice-layer comparison includes 2,510 finite integer inequalities (sizes 8 through 2517). The verifier checks these and the earlier finite star witnesses with exact arithmetic. The remaining estimates are analytic.
