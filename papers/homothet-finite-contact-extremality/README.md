# Contact extremality in totally separable packings of strictly convex homothets

Alexander Tolmachev, December 30, 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

The proofs are analytic except for the exhaustive finite graph classification used in the ten-body necessity proof. The exact standard-library Python certificate and a separately implemented checker are included; the complete geometric criterion and sufficiency are proved analytically. The classical matching-cut graph bound (Graham, with its omitted case completed by Jones and Torrence), cubical edge-isoperimetric theorem, and planar translative contact-count formula are credited as prior results. The new conclusions concern geometric equality and unequal positive homothets of one fixed strictly convex body under full pairwise global separation. The figure illustrates the graph and support data, not a computational certificate. No unrestricted all-size sharp threshold in higher dimensions for unequal scales is claimed.

## Reproduction
With Python 3, Matplotlib, lxml, Pandoc (native MathML) and Tectonic, run from the source directory:

    export SOURCE_DATE_EPOCH=1798588800 FORCE_SOURCE_DATE=1
    export XDG_CACHE_HOME=/path/to/your/normal/tectonic/cache
    export MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py
    python3 -B make_verification.py

Tectonic 0.17.0 may need its standard public TeX bundle on the first run. For the finite certificate, see VERIFICATION-README.md or the README inside verification.zip. The native MathML reader uses actual auxiliary labels. The included checksums bind the manuscript and generated outputs. No human verification or Lean formalization is claimed.

The separate presentation utility build_integration.py takes the current public tools directory as its argument and prepares reviewed formula spans and excerpts. The archive-only author_fixture.py and notes-preview.html are isolated one-article review aids, not public source requirements, proof dependencies or a release plan. To recreate the full author review archive, run the presentation utilities with the genuine current site fixture and then freeze_package.py.
