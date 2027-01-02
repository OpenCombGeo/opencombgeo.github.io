# Universal convex geometric graphs for plane caterpillars with vertex slack

Alexander Tolmachev, 2 January 2027 · v3 (first published 29 December 2026)

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/convex-universal-plane-caterpillars-vertex-slack-v3.pdf) · [Read online](../../reading/convex-universal-plane-caterpillars-vertex-slack-v3/index.html) · [Overview and history](../../notes/convex-universal-plane-caterpillars-vertex-slack/index.html)

How many edges does a convex geometric graph need to contain every plane caterpillar on $n$ vertices? The embedding must be crossing-free and preserve the cyclic order of the edges at each vertex. With exactly $n$ host vertices the answer is $\Theta(n^2)$. With $2n$ vertices it drops to $\Theta(n\log n)$, which is optimal even without a restriction on the host size.

## Edition history

- **v3, 2 January 2027.** Theorem 1 removes the logarithmic loss in the lower bound. The order remains quadratic for up to $n/(\log n)^{4+\varepsilon}$ unused vertices, for every fixed $\varepsilon>0$. The proof reserves gaps at block boundaries and controls local densities along approximations of the moving endpoints.
- [v2, 31 December 2026](../../preprints/convex-universal-plane-caterpillars-vertex-slack-v2.pdf). With $J=\lceil\log_2 n\rceil$, the second edition proved a lower bound of order $n^2/J^{15}$ for up to $n/(200000J^6)$ unused vertices.
- [v1, 29 December 2026](../../preprints/convex-universal-plane-caterpillars-vertex-slack.pdf). The first edition gave the paired-arc construction on $2n$ vertices and a lower bound for arbitrary slack. These are Theorems 2 and 3 in v3.

## Reproduction

Run in this edition’s source directory in a local checkout. Use Python 3.12 with lxml 6.1.1, Matplotlib 3.10.8, NumPy 2.3.5 and DejaVu Sans, Pandoc 3.1.11.1 and Tectonic 0.17.0. Export absolute paths for TECTONIC_BUNDLE (local Tectonic bundle) and XDG_CACHE_HOME (writable cache). The supplied figures suffice; to redraw them, run `python3 -B make_figure.py` before compiling.

    sh compile.sh
    python3 -B build_reader.py
    cmp paper.pdf ../../preprints/convex-universal-plane-caterpillars-vertex-slack-v3.pdf
    cmp index.html ../../reading/convex-universal-plane-caterpillars-vertex-slack-v3/index.html

Keep paper.aux from compilation for the reader. Both outputs are created in the source directory. Use the linked reader above for the correct relative asset and navigation paths. Exact comparisons require matching software, fonts and bundle. The proof does not depend on computation.
