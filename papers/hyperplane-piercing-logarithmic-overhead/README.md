# Sharp logarithmic dimensional overhead for hyperplane piercing

[PDF](../../preprints/hyperplane-piercing-logarithmic-overhead.pdf) · [Read online](../../reading/hyperplane-piercing-logarithmic-overhead/index.html) · [Overview and history](../../notes/hyperplane-piercing-logarithmic-overhead/index.html)

Can finite families of nonempty compact convex sets of matching number at most p be pierced by p/d + O(log d) affine hyperplanes, uniformly in dimension d and p, as asked by Garcia, Lidický and Zerbib? Yes. Even for finite families of nonempty compact connected sets in dimension at least two, p/d + ceil(log₂ d) + 4 − 3/d hyperplanes suffice. The optimal uniform dimensional overhead is log₂ d + O(1), with an absolute additive error. The proof uses capacity-one reserve families and a joint initial schedule that postpones parity corrections.

## Scope and reproducibility

The proof is analytic. The schematic illustrates a capacity-one transfer. The fixed-dimensional problem was already answered by Garcia, Lidický and Zerbib. Here the bound is uniform and the optimal dimensional overhead is determined up to an absolute additive constant.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (NumPy and Matplotlib with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.
