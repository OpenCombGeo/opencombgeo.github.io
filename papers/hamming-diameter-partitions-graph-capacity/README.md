# Diameter partitions of powers of binary word alphabets

Alexander Tolmachev, 31 December 2026.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

The article constructs finite constant-weight binary alphabets whose normalized diameter profiles recover graph invariants. It proves exact fixed-length anticode sizes, rigidity and partition numbers under explicit parameter conditions, and asymptotic gaps between ordinary, bounded-block and cross-distance constructions. It does not concern the full Hamming cube as alphabet.

## Reading and checking the argument

- Section 3 gives the weighted cut and balanced sign representation; clearing rational denominators gives ordinary binary coordinates.
- Sections 4–5 use conditional exponential moments and the geometry of large pattern fibers to bound rates uniformly in product length.
- Section 6 proves the exact finite-length formula and its equality statement using the outgoing-edge bound on the binary cube.
- Sections 7–8 give explicit pentagon examples and the transitive random-orbit construction underlying unbounded gaps.

## Reproduction

The proofs are analytic. No solver or external data is required. With a populated Tectonic bundle and cache, run:

    export SOURCE_DATE_EPOCH=1798675200 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

The plot uses Matplotlib and NumPy. The PDF uses the supplied journal style and cached Tectonic bundle. Set TECTONIC_BUNDLE to the absolute path to the populated bundle and XDG_CACHE_HOME to a populated local cache if necessary. The native MathML reader requires Pandoc, Python and lxml; keep paper.aux from compilation for the cross-references. Byte identity depends on matching tools, fonts and cache.

## Online edition

[PDF](../../preprints/hamming-diameter-partitions-graph-capacity.pdf) · [HTML](../../reading/hamming-diameter-partitions-graph-capacity/index.html) · [Notes](../../notes/hamming-diameter-partitions-graph-capacity/index.html)
