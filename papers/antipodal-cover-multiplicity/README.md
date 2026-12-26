# Multiplicity in antipodal-free covers of spheres

Alexander Tolmachev, 25 December 2026.

The exact depth Q(d,n)=n+⌊d/2⌋+1 resolves Conjecture 2.3 of Bárány–Fabila-Monroy–Vogtenhuber (2015). The abstract depth-shift identity also follows from the earlier general results of Ostrand and Stahl, as credited in the text. The elementary weighted construction additionally controls the number of labels and facet depth on the equator, leading to improved bounds for f(d,n,m). For odd d≥3, f(d,2,m)=m+2+⌈d/2⌉ when m≥2d+2−⌈d/2⌉. These are statements about antipodal-free open multiple covers, not the Euclidean Borsuk number or general cardinality problem for covers of equal diameter.

## Reproduce the editions

All proofs are analytical. No solver, data download or numerical certificate is required.

1. With NumPy and Matplotlib installed, run `python3 figure.py` in this directory to create the vector PDF and PNG diagram.
2. Run `pdflatex -no-shell-escape -halt-on-error paper.tex` twice, from this directory. The supplied `opencombgeo-journal.sty` is part of the source.
3. With Pandoc and Python lxml installed, run `python3 build_reader.py`. It creates `reading/antipodal-cover-multiplicity/index.html` in the site tree. Place `figure-1.png` beside that HTML, and the compiled PDF at `preprints/antipodal-cover-multiplicity.pdf`.
