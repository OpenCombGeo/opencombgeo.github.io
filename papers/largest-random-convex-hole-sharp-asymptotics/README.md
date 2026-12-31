# Sharp asymptotics for the largest convex hole in random point sets

[PDF](../../preprints/largest-random-convex-hole-sharp-asymptotics.pdf) · [Read online](../../reading/largest-random-convex-hole-sharp-asymptotics/index.html) · [Overview and history](../../notes/largest-random-convex-hole-sharp-asymptotics/index.html)

What is the leading constant in the size of the largest empty convex polygon spanned by independent random points, and how does the size change in higher dimensions? In every fixed dimension d≥2, the number of vertices of the largest convex hole is asymptotic to d(d−1)/2 times (log n)/(log log n), both with high probability and in expectation. In the plane the coefficient is one, rather than the tentatively suggested one half. We also determine the second logarithmic term and the sharp exponential order of the expected counts of holes of growing size, with a matching logarithmic count below the largest-hole threshold. The results hold for every fixed convex sampling body and for densities bounded above and bounded away from zero there.

## Scope and reproducibility

The proofs are analytic. The sample consists of independent points from a full-dimensional compact convex body, with uniform density or a density bounded above and bounded away from zero there. Dimension is fixed. The expected count estimate holds for k above a fixed bound and at most n/2; the high-probability count concerns sequences of k growing below the threshold by a fixed fractional margin. No exact constant term after the second logarithmic term, limiting distribution, or concentration above the threshold is asserted. The schematic illustrates thin plates and convex-position cells, not computational evidence.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Regenerate the figure and card preview before compilation with python3 -B make_figure.py (NumPy and Matplotlib with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.
