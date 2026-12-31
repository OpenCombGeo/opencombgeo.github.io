# Sharp partial spherical coverings near the orthoplex packing threshold

[PDF](../../preprints/spherical-cap-orthoplex-packing-end.pdf) · [Read online](../../reading/spherical-cap-orthoplex-packing-end/index.html) · [Overview and history](../../notes/spherical-cap-orthoplex-packing-end/index.html)

For fixed ambient dimension d≥2 and 2≤k≤d, the article proves a sharp leading asymptotic for the optimum partial union of d+k congruent spherical caps just beyond their packing threshold. The rank bound for unrestricted vectors is proved variationally and also derived from Eriksson’s projection identities. The paper gives the second-order asymptotic for k=2 and the limiting minimizing orbit. 

## Scope and reproducibility

The proof is analytic; no numerical certificate is required. The figure illustrates the center displacement, not a proof or a quantitative depiction of the cap overlap. The circular case is elementary and the six-cap result on S² is classical. The five-cap initial branch is proved as a supporting result, with explicit historical limitations: older proposals are credited, the original 1996 full paper was not accessed, and no historical priority is asserted for that branch. No complete all-radius optimum or full-covering theorem is claimed.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the figure and card preview with python3 -B make_figure.py (NumPy and Matplotlib). Run python3 -B build_reader.py with Pandoc and lxml after compilation to regenerate the native MathML reader.
