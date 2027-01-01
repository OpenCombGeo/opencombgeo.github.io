# Diameter Partitions and Half-Diameter Balls in Powers of Finite Metric Spaces

Alexander Tolmachev · 1 January 2027 · v3

For uniform random words over arbitrary finite metrics on at least three letters, this edition determines the sharp initial interval of equality of diameter-partition and intrinsic-ball label entropy rates for every Rényi order, including all fractional orders. The earlier theorems about counts, prescribed compositions and nonuniform product laws remain unchanged.

## Guide to the proof

Sections 3–6 give the weighted product inequality and the counting threshold. Sections 7–11 prove the composition and higher-order entropy results. Section 12 introduces fractional orders and a kernel secant inequality; Sections 13–14 control the optimizing weights and distance excess, and Section 15 proves sharpness. The ball exponent is classical (Arıkan–Merhav; Saito–Matsushima). The new assertion is its transfer to diameter partitions up to the exact universal radius.

Two finite exact arithmetic checks supplement the proof. [Verification supplement](../../verification/diameter-partitions-finite-metric-powers-v3.zip). The earlier counting expansion and the new fractional checks can all be replayed with standard Python.

## Manuscript and HTML reader

With populated offline Tectonic bundle and cache paths and Python with lxml, run

    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

The reference build used Tectonic 0.17.0 and Pandoc 3.1.11.1. Keep paper.aux for the MathML reader. Byte identity depends on matching tools, fonts, bundle and cache. The existing figure illustrates the counting problem; it is not part of the proof. To regenerate it, use NumPy and Matplotlib with make_figure.py.

## Online edition

[PDF](../../preprints/diameter-partitions-finite-metric-powers-v3.pdf) · [Reader](../../reading/diameter-partitions-finite-metric-powers-v3/index.html) · [Notes and history](../../notes/diameter-partitions-finite-metric-powers/index.html) · [First edition](../../preprints/diameter-partitions-finite-metric-powers.pdf) · [Second edition](../../preprints/diameter-partitions-finite-metric-powers-v2.pdf) · [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)
