# Lattice point trapping by balls: a finite convex optimization theorem

Alexander Tolmachev, December 30, 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

For every fixed dimension at least two, this note represents all trapping forms, modulo integral changes of basis, by finitely many explicit convex branches. The branch constraints are rational linear matrix inequalities in the Gram matrix itself. The proof uses a connected fundamental tile, with one Delaunay simplex per translation orbit and covered boundary. It gives exact algebraic normalized optimum values, strict local minima and effective enumeration of all local optimum classes. No numerical optimum in any specific dimension, complexity guarantee, generic new percolation algorithm or extension beyond lattice arrangements of closed congruent Euclidean balls is asserted. Earlier void-percolation, cavity-enclosure, facet-weight/winding and lattice-covering optimization methods are explicitly credited.

## Reproduction

The proof is analytic, including the finite effectiveness statement, and no numerical enumeration is needed for its validity. `make_figure.py` draws the pedagogical square-lattice example (side 9/5) and its quotient adjacency graph using Matplotlib. The actual triangle circumcenters coincide; the diagram is not a computational certificate or an optimal-density claim. With Python 3, Matplotlib, NumPy, lxml, Pandoc (native MathML) and ordinary Tectonic, run from the source directory:

```
export SOURCE_DATE_EPOCH=1798588800 FORCE_SOURCE_DATE=1
export XDG_CACHE_HOME="$PWD/.cache" MPLCONFIGDIR="$PWD/mpl" PYTHONDONTWRITEBYTECODE=1
python3 -B make_figure.py
sh compile.sh
python3 -B build_reader.py
```

Tectonic 0.17.0 was used for the checked build, and may need its standard public TeX bundle initially. The native reader is generated from the exact LaTeX with statement and equation labels taken from the actual auxiliary file. The checksum manifest binds the exact manuscript and derived artifacts. The approved disclosure describes independent AI-based reviews; no human verification or Lean formalization is claimed.

`build_integration.py` takes the verified public presentation tools directory, prepares reviewed literal formula spans and note excerpts from the actual native reader. `author_fixture.py` takes the verified public663 compact site, constructs a local one-candidate presentation preview and verifies unchanged canonical identities. It is not a production release plan; `notes-preview.html` is a review aid rather than a deployed Notes payload.
