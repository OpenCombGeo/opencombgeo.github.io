# Dimension laws for pairs of diameter simplices

Alexander Tolmachev, 2 January 2027 · v3 (first published 28 December 2026)

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/spherical-dimension-law-diameter-simplices-v3.pdf) · [Read online](../../reading/spherical-dimension-law-diameter-simplices-v3/index.html) · [Overview and history](../../notes/spherical-dimension-law-diameter-simplices/index.html)

Two cliques in a Euclidean diameter graph can cover at most $\lfloor 3(d+1)/2\rfloor$ vertices in all sufficiently large dimensions $d$. This bound is attained even by disjoint cliques with every cross distance strictly below the diameter.

## Edition history

- **v3, 2 January 2027.** No containing sphere is prescribed. For two unit regular simplices of sizes $k,m$ sharing $s$ vertices, Theorem 1 proves $2(k+m)-s\le 3(d+1)$ whenever their union has diameter one and is sufficiently large. Write $n=k+m-2s$. If each simplex has at least $(1/3+\eta)n$ unshared vertices for fixed $\eta>0$ and $n$ is sufficiently large, Theorem 3 gives the minimum dimension $s+\lceil 2n/3\rceil$. In this range a configuration not lying on a sphere of radius $1/\sqrt{2}$ needs linearly many extra dimensions. Sections 12–16 prove these bounds.

  Sections 8–11 treat disjoint simplices with every cross distance less than one. For $k\ge m\ge2$ put $N=\max\{k,m+\lceil k/2\rceil\}$. Theorem 8 gives minimum dimension $N-1$ without a sphere constraint and $N$ on any prescribed sphere of radius $R>1/\sqrt{2}$ whenever $k\ge2m$, $k$ is even, or $\lceil k/2\rceil-1\le(\sqrt{3}-1)m$. This includes every equal-size pair. Both formulas also hold for all sufficiently large $k$, uniformly in $m$ and $R>1/\sqrt{2}$. In the remaining cases the lower bounds are one dimension below these upper bounds.
- [v2, 31 December 2026](../../preprints/spherical-dimension-law-diameter-simplices-v2.pdf). Added results for disjoint simplices with every cross distance strictly less than one, including exact dimensions for equal sizes of at least three vertices at admissible radii up to $1/\sqrt{2}$. Above this radius, the second edition gave a construction for strict pairs of equal sizes. The general minimum when additional diameter edges are allowed remains open.
- [v1, 28 December 2026](../../preprints/spherical-dimension-law-diameter-simplices.pdf). Determined the minimum dimension at prescribed radii through $1/\sqrt{2}$, allowing further diameter edges between the two simplices.

## Reproduction

Run in this edition’s source directory in a local checkout. Use Python 3.12 with lxml 6.1.1, Pandoc 3.1.11.1 and Tectonic 0.17.0. Export absolute paths for TECTONIC_BUNDLE (journal profile, hyperref 2022-02-21 v7.00n) and XDG_CACHE_HOME (writable cache). Use both supplied PDF and PNG figure pairs without regeneration. The plotting scripts document the illustrations, not steps of the proof.

    sh compile.sh
    python3 -B build_reader.py
    cmp paper.pdf ../../preprints/spherical-dimension-law-diameter-simplices-v3.pdf
    cmp index.html ../../reading/spherical-dimension-law-diameter-simplices-v3/index.html

Keep paper.aux from compilation for the reader. Both outputs are created in the source directory. Use the linked reader above for the correct relative asset and navigation paths. Exact comparisons require matching software, fonts and bundle.
