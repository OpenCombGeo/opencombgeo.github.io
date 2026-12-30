# Ordinary colorings of prime cyclotomic unit-distance modules

Alexander Tolmachev, December 30, 2026. Part of [OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/).

The paper determines the exact unit directions at each denominator height for prime cyclotomic modules, reduces ordinary three-colorability to a ternary Legendre-matrix criterion, proves an analytic split-prime family, and gives exact ordinary chromatic numbers for selected primes. The root-only result, Gauss-sum valuation and Paley matrix are classical or prior results, and the index-six word construction is explicitly credited to the earlier OpenCombGeo article. The exact finite lower certificate for primes 13 and 19 and explicit three- and four-color witnesses are implemented using Python standard-library integer and finite-field arithmetic.

## Reproduction
With Python 3, Matplotlib, lxml, Pandoc (native MathML) and Tectonic:
    
    export SOURCE_DATE_EPOCH=1798588800 FORCE_SOURCE_DATE=1
    export XDG_CACHE_HOME=/path/to/your/normal/tectonic/cache
    export MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py
    python3 -B make_verification.py
    python3 -B code/verify_prime_chromatic.py
    python3 -B code/independent_checks.py

Tectonic 0.17.0 may need its standard public TeX bundle on the first run. The native MathML reader uses actual auxiliary labels. The verification archive has a separate README and checksums. No human verification or Lean formalization is claimed.

The separate presentation utility build_integration.py takes the current public tools directory as its argument and prepares reviewed formula spans and excerpts. The archive-only author_fixture.py and notes-preview.html are isolated one-article review aids, not public source requirements, proof dependencies or a release plan. To recreate the full author review archive, run the presentation utilities with the genuine current site fixture and then freeze_package.py.
