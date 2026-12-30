# Negative type of subdivided graph metrics: a sharp cactus characterization

Alexander Tolmachev, December 29, 2026.

This author manuscript includes the complete TeX source, compiled PDF,
native-MathML reading edition, schematic figure and exact finite verification
package. The current scientific result has been checked through independent
AI-based proof reviews. No human verification or Lean formalization is claimed.
Publication follows a separate independent final review and approved
add-only collection update. 

## Mathematical scope

The main theorem identifies the shortest-path metrics of uniform
subdivisions of finite connected simple graphs, for every integer
replacement length at least four, which have negative type: precisely
the cacti. These metrics are also isometrically embeddable in
finite-dimensional ell-one space. The threshold is sharp for this
block characterization. The corresponding sharp threshold in the
literal complete bipartite minor class remains unresolved between
replacement lengths three and four.

The argument is analytic except for 38 small integer quadratic-form
checks, whose complete pattern and witness tables also appear in the
manuscript. The underlying minimal-theta and midpoint methods and the
positive cactus implication are credited to the earlier literature.
The reference to Tomar's closely related 2026 article uses the
verified author, aiXiv identifier, version, date, and Section 10; the
exact bibliographic title is not asserted.

## Portable build

The original source is `paper.tex`, with the public journal style
`opencombgeo-journal.sty`. Figure 1 is a schematic, not coordinate
data for an experiment or a proof certificate. It can be regenerated
with Python 3, Matplotlib and NumPy:

```sh
SOURCE_DATE_EPOCH=1798502400 python3 make_figure.py
```

With a normally installed TeX distribution having the standard
article class, Latin Modern and the packages listed in the style file,
run LaTeX twice (or until references stabilize), with the original
source and the figure in the same directory. For example, a functioning
ordinary Tectonic installation supports:

```sh
SOURCE_DATE_EPOCH=1798502400 tectonic --keep-logs --keep-intermediates --untrusted paper.tex
```

The authored PDF was compiled with a functioning ordinary Tectonic 0.17.0
installation. The fresh isolated replay reproduced the PDF byte-for-byte;
all seven pages, reference links and mathematical displays were checked.

The native web reading edition is generated from the same TeX source
using Python 3, lxml and Pandoc 3.1.11.1:

```sh
python3 build_reader.py
```

To regenerate the card math-span and Notes excerpt proposals using a
current verified copy of the public website's tools, execute:

```sh
python3 build_sidecars.py /path/to/verified-public-tools
```

The supplied proposals were checked against this manuscript's source,
native MathML and card. The single-article author preview uses the normal verified public metadata
base, and is separate from the independent reviewed add-only release
procedure. All old article files are outside this package.

## Exact verification

See `verification.zip` or `VERIFICATION-README.md`. The latter
describes the finite reduction, enumeration and expected output in
detail. The checker uses only Python's standard library.

```sh
python3 subdivision-odd-length-exact-certificate.py > replay.txt
diff -u verification.txt replay.txt
```

No numerical or optimization solver, special-purpose proof software,
or network access is needed for the certificate. No human verification
or Lean formalization is claimed.
