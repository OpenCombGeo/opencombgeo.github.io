# Compressed difference profiles for robust Hamming landmarks and adder probes

[PDF](../../preprints/robust-hamming-compressed-difference-profiles.pdf) · [Read online](../../reading/robust-hamming-compressed-difference-profiles/index.html) · [Overview and history](../../notes/robust-hamming-compressed-difference-profiles/index.html)

Can robust Hamming landmark sets and binary-input adder probes be constructed with leading coefficients smaller than those given by counting all raw difference profiles? Two compression mechanisms improve the leading upper coefficients. Short Boolean blocks have an asymptotically minimal exponential difference alphabet and, with guard probes, make the upper coefficient tend to the entropy lower coefficient as the robust fraction tends to zero. Fixed categorical and weighted slices give a strict improvement over raw-profile bounds at every fixed subcritical positive fraction, and at the critical fraction for Hamming alphabets of size at least four. A weighted slice also improves the random leading upper coefficient of Erdoğan–Maringer–Polyanskii throughout its fixed admissible error range. No exact optimum at fixed positive fraction or efficient algorithm is claimed.

## Scope and reproducibility

Run `python3 -B verify.py` without optimization and compare the integer counts with verification.log. The verifier exhausts length-four and length-six balanced slices for q=4, using the five types proved sufficient in the paper. It does not replace the analytic proof of the profile equivalence classification or the limiting arguments. No exact leading coefficient is claimed for a fixed positive error rate.

Compile paper.tex with the supplied opencombgeo-journal.sty using sh compile.sh and XDG_CACHE_HOME set to a populated Tectonic cache, or use a compatible LaTeX environment. Generate the card preview with python3 -B make_figure.py (Inkscape with DejaVu Sans). Use python3 -B build_reader.py with Pandoc and lxml after compilation for the native MathML reader.

## Review

Two independent AI reviews checked the mathematical argument and searched for prior work. A separate AI review examined the complete manuscript, prior work and reproducibility materials. Literature searches cannot establish absolute priority. No human verification or Lean formalization is claimed.
