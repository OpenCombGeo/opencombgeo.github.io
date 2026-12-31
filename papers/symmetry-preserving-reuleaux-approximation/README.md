# Symmetry-preserving approximation by Reuleaux polyhedra

Alexander Tolmachev, 31 December 2026

Theorem 2 answers Problem 11.3 in Gábor Damásdi’s [Geometric realizations with strong self-duality, Part II](https://arxiv.org/abs/2610.06340). Given a group of motions preserving some Reuleaux polyhedron, every invariant body of width one can be approximated in Hausdorff distance by invariant Reuleaux polyhedra. If the group is the full symmetry group of the body, Corollary 13 shows that equality eventually holds along any such approximation.

The word “Reuleaux” follows Damásdi and Hynd: the center set attains the three-dimensional diameter-pair bound. We allow dangling vertices and do not impose standardness. We neither prescribe the combinatorial type nor prove density of a symmetric Meissner or elliptic modification.

## Reading the proof

The argument is analytic and combinatorial. No computational search or external data are used. Lemma 4 describes orbit completion. Lemma 7 proves that protected circular arcs persist; Lemma 9 excludes triple points beyond the cylinder of a half-turn. Lemma 12 checks compatibility where belts meet. Section 6.4 combines these facts for the remaining groups. Figure 1 uses the projected coordinates of Section 6.2 in a spherical neighborhood with N = 6. Lines in the projection represent chords, not boundary arcs. The figure is illustrative and not an additional hypothesis.

## Reproducing the article

Run from the directory containing paper.tex. The two figure files are included, so LaTeX compilation does not need Python. Set XDG_CACHE_HOME to a populated Tectonic cache, then run:

    sh compile.sh

To regenerate the figure first, use Python 3, NumPy, Matplotlib and the DejaVu Sans fonts:

    export MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py

After the figure and compilation, build the reader with Pandoc, Python 3 and lxml:

    python3 -B build_reader.py

The reader uses the labels in paper.aux. In the public site the PDF, reader and figure are served from their respective preprints and reading directories. The two shared assets referenced by the reader are supplied by the site.

## Online edition

[PDF](../../preprints/symmetry-preserving-reuleaux-approximation.pdf) · [HTML](../../reading/symmetry-preserving-reuleaux-approximation/index.html) · [Notes](../../notes/symmetry-preserving-reuleaux-approximation/index.html)
