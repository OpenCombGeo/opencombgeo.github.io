# Hereditary epsilon-nets and disjoint tuple nets

[PDF](../../preprints/hereditary-epsilon-nets-disjoint-tuple-nets.pdf) · [Read online](../../reading/hereditary-epsilon-nets-disjoint-tuple-nets/index.html) · [Overview and history](../../notes/hereditary-epsilon-nets-disjoint-tuple-nets/index.html)

The first theorem transfers a bound for ordinary nets on all induced restrictions to a bound for a single family of vertex-disjoint tuples. The argument needs a sufficiently large ground set. It gives a constant multiple of the ordinary net profile evaluated at one quarter of the target density; it does not assert an optimal threshold. The linear profile gives a linear bound with constants independent of tuple size.

The affine-complement example shows that the infimum of the sufficient exponents in the tuple size, at fixed density and integer dual shatter exponent at least two, is the dual exponent. This does not establish sufficiency at the endpoint or an optimal joint dependence on density and tuple size.

The last part treats smaller ground sets under extra regularity and codegree assumptions. Its pair net need not be vertex-disjoint. The weighted restriction result and its unweighted linear counterpart have different hypotheses. The fractional corollary assumes an almost-regular optimal dual weighting and does not imply an integral rounding bound.

## Reproduce the article

All proofs are analytical. No search data, simulations or optimization outputs are required. The preview illustrates why one of the selected blocks must lie entirely inside a range when the number of mixed blocks is smaller than the number of distinct witnesses. It does not specify the sampling constants.

Run sh compile.sh with XDG_CACHE_HOME set to a populated Tectonic cache, or compile paper.tex with the included opencombgeo-journal.sty using a compatible LaTeX installation. Run python3 -B make_figure.py (Matplotlib) to draw the preview and python3 -B build_reader.py (Pandoc and lxml) after compilation to regenerate the MathML text.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
