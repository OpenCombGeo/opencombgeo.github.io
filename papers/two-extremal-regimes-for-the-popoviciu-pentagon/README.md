# Two extremal regimes for the Popoviciu pentagon

Alexander Tolmachev, 27 December 2026.

The paper disproves a proposed formula for the largest central area and proves the correct optimizer near two different division regimes. It does not identify all optimal shapes at intermediate ratios.

Read **paper.pdf** or **index.html**. The self-contained **verification.zip** reproduces the outward-rounded derivative intervals, regular-pentagon comparisons, crossing polynomial and exact rational example. Extract it and run **python3 -B -O verify.py**. No third-party module, network call, or search is used in those checks.

To regenerate the illustrations, run **python3 make_figure.py** with NumPy and Matplotlib. Compile **paper.tex** with **pdflatex** twice or until references stabilize, keeping the style and figure PDF alongside it. Run **python3 build_reader.py** with Pandoc, Python lxml, the generated **paper.aux** and **card.json** present for the full native-MathML edition. The reader uses shared site assets for the project-wide typography.

**SHA256SUMS** covers the fifteen payloads. The card and two files in **integration/** supply the site metadata, reviewed formula spans and excerpts from this edition.

