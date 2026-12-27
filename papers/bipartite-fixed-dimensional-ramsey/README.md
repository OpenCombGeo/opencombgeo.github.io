# Bipartite Ramsey thresholds in fixed-dimensional Euclidean spaces

Alexander Tolmachev · 27 December 2026.

**Statement.** For a nonempty forbidden-distance set and dimension at least four, avoiding monochromatic copies of any finite bipartite graph with an edge requires exactly as many colors as the corresponding proper distance-graph coloring. The same result holds for countable bipartite graphs with finite components. A single color and one selected forbidden distance give complete bipartite graphs of all finite sizes with arbitrarily small parts and arbitrarily far from the origin. Fractional equality is stated in terms of the supremum of finite-restriction fractional chromatic LP values, for finite bipartite targets. The induced results concern complete bipartite graphs and the specified disjoint unions, not arbitrary induced targets or infinite connected graphs.

**Proof and reproduction.** The proof is wholly analytic and uses only elementary finite probability, orthogonal rotations, de Bruijn–Erdős compactness, and finite linear programming duality. There is no computational search or optimization. The finite sampling construction and its quantitative size bound are explicitly given in the text. The supplied \`make_figure.py\` reproduces the schematic PDF and PNG with NumPy and Matplotlib; the illustration is not part of the proof.

**PDF and HTML.** Compile \`paper.tex\` with \`pdflatex -no-shell-escape paper.tex\` twice, using standard TeX Live, Latin Modern, AMS, graphicx, geometry, hyperref and microtype. With Pandoc and Python lxml installed, run \`python3 build_reader.py\` to regenerate the native MathML reader and citation. The package includes card and Notes integration metadata and an exact SHA-256 manifest.
