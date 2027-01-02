# Finite Helly witnesses for multipiercing on the line and circle

Alexander Tolmachev, 2 January 2027 · v2 (first published [31 December 2026](../../preprints/finite-template-multipiercing-line-circle.pdf))

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/finite-template-multipiercing-line-circle-v2.pdf) · [Read online](../../reading/finite-template-multipiercing-line-circle-v2/index.html) · [Overview and history](../../notes/finite-template-multipiercing-line-circle/index.html)

If no set of $k$ points meets every member of a finite family of translates of a fixed finite collection of bounded interval unions, a bounded subfamily already witnesses failure. The bound depends on the templates and on $k$. For congruent closed arcs on a circle, the paper characterizes the minimal witnesses by consecutive gaps and determines their maximum size.

## What changed in v2

The first edition used circular configurations to give a lower bound for two intervals on the line. For translates of $K_g=[0,1]\cup[g,g+1]$ with $g>1$, the largest minimal family with empty intersection has exactly $\lfloor 2g/(g-1)\rfloor$ members. Here $g$ measures the separation of the left endpoints. For several piercing points, the revision gives a finite path search for all possible sizes of minimal witnesses. It also gives an acyclic graph construction for rational separations and proves local constancy of the size spectrum at irrational separations.

## Reproduction

Run in this edition’s source directory in a local checkout. Use Python 3.12 with lxml 6.1.1, Pandoc 3.1.11.1 and Tectonic 0.17.0. Export absolute paths for OCG_BUNDLE (local Tectonic bundle) and XDG_CACHE_HOME (writable cache). The supplied PNG suffices; to redraw it first run `python3 -B make_figure.py` with Inkscape 1.4 and DejaVu Sans.

    sh compile.sh
    python3 -B build_reader.py
    cmp paper.pdf ../../preprints/finite-template-multipiercing-line-circle-v2.pdf
    cmp index.html ../../reading/finite-template-multipiercing-line-circle-v2/index.html

Keep paper.aux from compilation for the reader. These commands create both outputs in the source directory. Use the linked reader above for the correct relative asset and navigation paths. Exact comparisons require matching software, fonts and bundle. The proof does not depend on computation.
