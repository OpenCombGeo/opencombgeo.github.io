# Faithful unit-distance embeddings near the edge threshold

Alexander Tolmachev, December 30, 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

The theorem proves the sharp conjectured edge threshold of Alon–Kupavskii within the order range n ≤ d+4, d ≥ 16, with a faithful injective embedding and a surjective squared edge-length differential for every simple graph with strictly fewer than (d+2)(d+1)/2 edges. It does not settle the conjecture for unrestricted order. The classical degree bounds, complete multipartite realizations and generic framework regularity are prior work; the ordinary unit-distance threshold of Frankl, Kupavskii and Swanepoel allows additional unit distances and is a distinct theorem.

All proof steps are analytic. The figure illustrates four sufficient matching quotient patterns; it is not a computational dependency. The manuscript combines the full matching argument, analytic perturbation and remaining small complement matching cases in a single article. No human verification or Lean formalization is claimed.

## Reproduction

Use Python 3, Matplotlib, lxml, Pandoc (native MathML) and Tectonic. From the source directory:

    export SOURCE_DATE_EPOCH=1798588800 FORCE_SOURCE_DATE=1
    export XDG_CACHE_HOME=/path/to/your/normal/tectonic/cache
    export MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

Tectonic 0.17.0 may need its standard public TeX bundle initially. The HTML reader uses actual auxiliary labels and native MathML. The included checksums bind the manuscript and generated outputs. The presentation utility build_integration.py takes the current public tools directory and prepares formula spans and excerpts. The archive-only author_fixture.py and notes-preview.html are isolated one-article review aids, not public source requirements, proof dependencies or a release plan. To recreate the full private author review archive, run the presentation utilities with the genuine current site fixture and then freeze_package.py.
