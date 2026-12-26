# An exact real-arithmetic algorithm for paired geodesic ball coverings and packings

Alexander Tolmachev · 21 December 2026 · Significance: 3/5.

## Result and scope

An output-sensitive polynomial-time construction in an exact real-arithmetic model with bounded-degree root selection gives a cover by at most 19q closed radius-r geodesic balls and a packing by q pairwise disjoint closed balls of the same radius. Chepoi, Estellon and Naves proved the factor 19 and geometric construction in 2017; this work implements their construction and addresses Question 4.1 in the stated model. No polynomial bit-time complexity claim is made. Vigan (2013) gave earlier separate packing and radius-cover approximations; Talia (26 November 2026, Batch 14) proved the diameter-cover coefficient 18. The latter is not claimed as new here.

This corrected edition retains the original 21 December result date. The 25 December editorial revision removes the independent priority claim for the 18-approximation and preserves only the paired covering and packing theorem. Earlier editions are retained in the closed archive, not as separate results.

## Build and verification

Compile `paper.tex` twice with `pdflatex`, with `opencombgeo-journal.sty` and `figure-1.pdf` alongside it. The diagram can be regenerated with `python make_figure.py` (Matplotlib). `python build_reader.py` regenerates the native MathML reader using Pandoc 3.1 or later and lxml; `reader.css` is its style. This is an analytical proof (not a computer-verified theorem); the computational model and the fixed-dimensional semialgebraic selection argument are fully specified in the note.
