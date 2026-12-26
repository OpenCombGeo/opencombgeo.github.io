# Square-free sphere covers and Bogatyi's conjecture

Alexander Tolmachev, 25 December 2026.

This note disproves the 1986 covering conjecture of Bogatyi (Conjecture 1) with centered squares: for every k≥7, Sᵏ has a closed or open cover by k−1 sets none of which contains the four vertices of a square centered at the origin. The lifting lemma gives the extension to each fixed positive gap k−m and sufficiently large m. It does not settle the conjecture about regular simplices or Hadwiger's all-distances conjecture, and does not concern the Euclidean Borsuk problem.

## Reproduce the editions

The proofs are analytical, requiring no numerical certificates or external data.

1. With NumPy and Matplotlib installed, run `python3 figure.py` in this directory to create the original PDF and PNG diagram.
2. Run `pdflatex -no-shell-escape -halt-on-error paper.tex` twice, from this directory. The supplied `opencombgeo-journal.sty` is part of the source.
3. With Pandoc and Python lxml installed, run `python3 build_reader.py`. It creates `reading/square-free-sphere-covers/index.html` in the site tree. Place `figure-1.png` next to that HTML, and the compiled PDF at `preprints/square-free-sphere-covers.pdf`.
