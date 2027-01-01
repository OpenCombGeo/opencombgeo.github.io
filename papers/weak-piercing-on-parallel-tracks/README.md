# A Sharp Half for Weak Piercing on Parallel Tracks

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

Theorem 2 determines the best fraction independent of the number of tracks: one point per track always hits at least half the members of a pairwise intersecting family, and no larger constant works uniformly. This is not a formula for each fixed number of tracks.

## Guide to the proof

- Section 2 counts missed members by deleting one member of an intersecting set. The same argument applies to chordal graphs and subtrees.
- Section 3 realizes paired stars on separate tracks. Figure 1 uses closed intervals with gaps: on every track each short interval lies inside a stack of three coincident intervals. This is not the balanced example.
- Section 4 computes fractional covers. [Figure 3 of Barát, Gyárfás and Sárközy](https://real.mtak.hu/232154/1/13267-PDFfile-56565-2-10-20250910.pdf) already implies the negative conclusions about fractional and coloring bounds discussed there.
- Section 5 first adapts the same three orders to a balanced example of matching length 9/10. The general construction then tiles half-open unit tracks with no gaps. A rational linear system equalizes total member lengths while preserving exact fractional coverage. The maximum length of a matching approaches the lower guarantee of one half from [Aharoni, Kaiser and Zerbib](https://arxiv.org/abs/1402.2064v2).
- Section 6 explains what approximate packing alone gives in successive limits.

## Reproduction

Use Python 3 with NumPy, Matplotlib and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/weak-piercing-on-parallel-tracks.pdf) · [HTML](../../reading/weak-piercing-on-parallel-tracks/index.html) · [Notes](../../notes/weak-piercing-on-parallel-tracks/index.html)
