# The maximum sphericity of a graph and Maehara's conjecture

Alexander Tolmachev, 2 January 2027.

[OpenCombGeo: AI-Assisted Mathematical Research in Combinatorial Geometry](https://opencombgeo.github.io/)

[PDF](../../preprints/sphericity-complete-bipartite-graphs.pdf) · [Read online](../../reading/sphericity-complete-bipartite-graphs/index.html) · [Overview](../../notes/sphericity-complete-bipartite-graphs/index.html)

For every $N\ge3$, the maximum sphericity among graphs on $N$ vertices is

$$D(N)=N-\left\lfloor\frac{N+1}{4}\right\rfloor-1.$$

The balanced complete bipartite graph attains the maximum. For all sufficiently large $N$, it is the unique maximizer up to isomorphism exactly when $N$ is one or two modulo four. The pandichotomic spherical dimension of the complete graph is $D(N)$ except at orders five and six, when it is $D(N)-1$.

The proof pairs vertices on coordinate axes for the upper bound. For the lower bound it proves Maehara's conjecture: for $a\ge b\ge1$, the sphericity and contact dimension of $K_{a,b}$ both equal $b-1+k(a,b)$, where $k(a,b)$ is the least dimension admitting $a$ unit vectors with pairwise inner products strictly below $1/(b+1)$. The contact formula is due to Maehara (1985). The proof also shows that among $2d+1$ unit vectors in dimension $d$ some two have inner product at least $1/(2d+1)$.

## Arithmetic checks

[Verification archive](../../verification/sphericity-complete-bipartite-graphs.zip) · [Instructions](VERIFICATION-README.md)

From this directory, run the exact checks for Section 4 with Python 3.9 or later, without optimization:

    python3 -I -B verify.py > actual.txt
    diff -u verification.txt actual.txt

To recreate the standalone verification archive, run the following command in a copy of the directory without verification.zip:

    python3 -I -B build_verification.py

## Reproduction

The build used Python 3.12.16, ReportLab 4.4.10, PyMuPDF 1.26.6, lxml 6.1.1, Pillow 13.0.0, Pandoc 3.1.11.1 and Tectonic 0.17.0. Use this paper directory from the public checkout for the article and reader. To reproduce the complete editorial preview and checksum manifest as well, use the full source package with the preview scripts. Export TECTONIC_BUNDLE as the absolute path of a populated local bundle (its SHA256SUM file contains `088715c8a9f6f6e4b7c1ff00d43949d9966cf1d9e31c4ef1b334789b53e3ef11`) and XDG_CACHE_HOME as an empty writable cache directory. To generate the article and reader:

    unset SOURCE_DATE_EPOCH FORCE_SOURCE_DATE
    python3 -B make_figure.py
    sh compile.sh
    python3 -B build_reader.py

For the presentation data and single-article preview, set SITE to the absolute path of a clean OpenCombGeo/opencombgeo.github.io export of commit bb69cfdc0408130bcb7609dba7e1a46b0301f00e (without .git). Keep the original ZIP outside the extracted directory. Run:

    python3 -B build_integration.py "$SITE/tools"

In the full source package only, continue with:

    python3 -B author_fixture.py "$SITE"
    sha256sum -c SHA256SUMS.txt
    python3 -B freeze_package.py

Compare the regenerated ZIP with the original. Byte identity depends on matching tools, fonts, bundle, cache and compression libraries.
