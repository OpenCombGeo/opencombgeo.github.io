# Linear-Size Line-All-Even Completions in Every Dimension

Alexander Tolmachev, 1 January 2027.  
[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

In any dimension at least two, one can add at most 21n + 70 points to any n-point set so that every direction has an even number of occupied parallel lines. This gives the order of growth in [Problem 5.2 of Kalmanovich and Nivasch](https://arxiv.org/abs/2612.11566), not the exact extremal function. It concerns lines, not parallel hyperplanes.

The same construction answers Problem 5.4. For every sufficiently large even cardinality one can approximate the unit ball with optimal spread and optimal order of Hausdorff error simultaneously. The proof chooses nearby rational base points while avoiding collisions among all scaled copies.

For Problem 5.6 we obtain spanning line-all-even sets of every sufficiently large even size n with O(n / log n) odd plane directions. A matching lower bound applies only to our specified model, with the rows fixed and an arbitrary nonempty axis set. Whether a constant suffices in general remains open.

## Replaying the certificate

The [verification archive](https://opencombgeo.github.io/verification/linear-line-all-even-completions.zip) contains verify.py and README.txt. Extract the archive and run the following in its directory with Python 3.10 or later, without optimization. No network or third-party packages are required.

    python3 -B verify.py

The verifier uses exact rational arithmetic to check the specified 48 indices. It tests all 484 ordered pairs of layers, constructs 603 candidates from 57 collision slopes and checks the 373 exceptional slopes. See the paper for the coefficient bound justifying evaluation at 1009, the argument for the other slopes and the geometric proof. The figure illustrates the layers at 2; this is not the parameter for the certificate.

To regenerate the figure in a site checkout, place the extracted verify.py beside make_figure.py.

## Reproduction

Use Python 3 with NumPy, Matplotlib and lxml, Pandoc, and Tectonic. For an offline build, set and export TECTONIC_BUNDLE to the absolute path of a populated local bundle and XDG_CACHE_HOME to the matching populated cache root. Run these commands in the source directory:

    : "${TECTONIC_BUNDLE:?Set the local bundle path}" "${XDG_CACHE_HOME:?Set the local cache root}"
    export TECTONIC_BUNDLE XDG_CACHE_HOME
    export SOURCE_DATE_EPOCH=1798761600 FORCE_SOURCE_DATE=1 MPLCONFIGDIR="$PWD/mpl-cache"
    python3 -B make_figure.py
    sh compile.sh
    sh compile.sh
    python3 -B build_reader.py

Compilation uses --only-cached and --untrusted. Retain paper.aux for the native MathML reader and check its formulas and cross-references against the PDF. Byte identity depends on matching tools, fonts, bundle and cache.

## Online edition

[PDF](../../preprints/linear-line-all-even-completions.pdf) · [HTML](../../reading/linear-line-all-even-completions/index.html) · [Notes](../../notes/linear-line-all-even-completions/index.html)
