# Strong Carathéodory Numbers of Regular Polygonal Frusta

Alexander Tolmachev, December 29, 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

This note proves height-dependent bounds for the point-membership strong
Carathéodory number of a regular polygonal frustum. The directional lower
bound and the general upper bound are consequences of Vuong Bui's earlier
theorems; the new bound yields the sharp shallow-height leading order and,
with an explicit near-apex construction, shows dependence on facet offsets
for fixed facet-normal directions. All proofs are analytic. The schematic
figure is illustrative, not a certificate and not drawn to the scales of
the theorem's regimes.

## Reproduction

`paper.tex` is the typeset source, using the collection's
`opencombgeo-journal.sty`. For systems with Tectonic (tested using version 0.17.0), native
Pandoc MathML output, Python 3, Matplotlib, NumPy and lxml installed, run
from the source directory:

```sh
export SOURCE_DATE_EPOCH=1798502400
export FORCE_SOURCE_DATE=1
export XDG_CACHE_HOME="$PWD/.cache"
export MPLCONFIGDIR="$PWD/mpl"
python3 make_figure.py
sh compile.sh
python3 build_reader.py
```

The compile script invokes the standard Tectonic engine in untrusted mode;
it automatically reruns LaTeX until auxiliary files stabilize. Tectonic may
need its public TeX bundle on the first run. `build_reader.py` uses
LaTeX auxiliary labels for equation and theorem numbering, retains native
MathML and links the current notes, PDF, and bibliography. The proof does
not depend on computer algebra or numerical experiments. The PDF, reader,
figure, and data files have checksums in `SHA256SUMS.txt` in the assembled
archive.

The main theorem does not determine the exact integer at each intermediate
height, nor address the separate numbered conjectures in Bui's paper.
No human verification or Lean formalization is claimed.

For integration into OpenCombGeo, `reviewed-card-spans.json` and
`reviewed-note-excerpts.json` bind the literal card formulas and reader
excerpts. Generate those two files with `build_integration.py` using the
verified public presentation tools. `author_fixture.py` builds a separate
one-candidate author-only Notes preview from the genuine presentation
builder; it is not a production release plan. `notes-preview.html` is a
review aid, not a deployed Notes payload.
