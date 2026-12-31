# First selection for axis-parallel boxes: three-dimensional bounds and exponential rates

[PDF](../../preprints/axis-parallel-box-first-selection-depth.pdf) · [Read online](../../reading/axis-parallel-box-first-selection-depth/index.html) · [Overview and history](../../notes/axis-parallel-box-first-selection-depth/index.html)

For every large set of points, what fraction of the axis-parallel boxes spanned by pairs must cover a common point? In three dimensions the limiting fraction is between 6.925% and 7.099%. A sign-moment argument gives the lower bound. A mixture with correlated coordinates gives the upper bound and improves the exponential rate in higher dimensions. Neither the exact three-dimensional constant nor the rate is determined.

## Reproduce the article

Run python3 -B verify.py with SymPy installed and compare to verification.log. The verifier checks the rational certificates and symbolic identities, not the analytic lemmas. To regenerate Figure 1 run python3 -B make_figure.py with NumPy and Matplotlib. Use a populated Tectonic bundle with XDG_CACHE_HOME set, and run sh compile.sh. Run python3 -B build_reader.py with Pandoc and lxml after compilation.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
