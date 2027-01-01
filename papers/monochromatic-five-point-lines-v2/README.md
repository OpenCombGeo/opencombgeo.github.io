# Five Equally Spaced Points in Two-Colored Euclidean Space

Alexander Tolmachev · 1 January 2027 · v2

In sufficiently high dimension every red-blue coloring forces five points of one color on a line at unit spacing. Six cannot be forced. This edition also proves that one must find three red points or seventeen blue points at unit spacing, answering AFTD problem OP-1482. The first edition gave sixteen in place of seventeen. For four red points the forced blue length rises from nine to eleven, and for five red points it rises from five to six. For quadratic lists on the rational grid with denominator d, the forcing conditions are exact: d must be a multiple of 1615 for (3,17), of 33 for (4,10), of either 19734 or 49335 for (4,11), and of 130 for (5,6). The necessary grid condition for (5,7) also improves. No minimum dimension is claimed; (5,7) remains open in Euclidean space.

## Proof and exact checks

Section 2 treats finite lists of squared-norm labels. Sections 3 and 4 characterize the rational grids that force the pairs (3,16) and (3,17), respectively. Section 5 proves the exact grid criterion for (5,6) and strengthens the necessary condition for (5,7). Section 6 characterizes the grids that force (4,10) and (4,11). Section 7 transfers the finite obstructions to Euclidean space.

Extract the [verification archive](../../verification/monochromatic-five-point-lines-v2.zip) in an empty directory. Follow README.txt there for the commands, checksums and expected output. Use a C++17 compiler, Python 3.8 or later with assertions enabled, and CaDiCaL 2.1.3. In particular:

- Compile and run `verify.cpp` for Section 2 and `ramsey113verify.cpp` for Section 3.
- Run `window.py` for the short-grid table and the local profile formula. Confirm the formula checksum before generating a text LRAT proof. CaDiCaL should exit with status 20.
- Check the generated proof against that formula with `rup.py`. Compile and run `profiles.cpp` to exclude the remaining compatible rows. These last two tests establish different steps of Section 4.
- Run `five_six.py` for Section 5. It uses CaDiCaL to prove periodicity, independently checks the generated proof, enumerates periodic seeds and checks the overlap and barrier conditions. The last two tests give necessity only for (5,7).
- Run `ram115verify.py` and `ram115eleven.py` for Section 6. They generate and check proofs for the two local windows, enumerate periodic seeds for ten, and test the six lifts for eleven. The largest proof is generated temporarily, not included in the archive.

## Manuscript and HTML reader

The supplied figure shows two label sequences with second difference twenty. Run the following from the source directory with a populated local Tectonic bundle and cache, Python with lxml, and Pandoc. The reference build used Tectonic 0.17.0 and Pandoc 3.1.11.1.

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Keep paper.aux for the MathML reader. To regenerate the illustration before compilation, use `python3 -B make_figure.py` with NumPy and Matplotlib. The supplied illustration is sufficient; it is not part of the proof. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/monochromatic-five-point-lines-v2.pdf) · [Reader](../../reading/monochromatic-five-point-lines-v2/index.html) · [Notes and history](../../notes/monochromatic-five-point-lines/index.html) · [First edition](../../preprints/monochromatic-five-point-lines.pdf) · [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)
