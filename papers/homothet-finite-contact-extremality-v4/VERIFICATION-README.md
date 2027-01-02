# Exact computation supplement: planar homothet contact profiles

Run this one command from the directory:

    python3 -B replay.py

Use Python 3.10 or later with assertions enabled. Only the standard library is needed. There are no downloads, input datasets, hidden paths, or floating-point tolerance tests. The program runs the new numerical checks and the inherited ten-member and centrally symmetric certificates.

## Scope of the new checks

The numerical sieve covers 2≤D≤32, positive excess k. For nonregular clusters its capacity is floor(8t/5); the earlier, weaker coarse envelope test is retained as a necessary condition only, not as the cluster-capacity estimate. The analytic large-deficit lemma covers D≥33 and the zero-excess lemma deals separately with k=0. The optional no-seven-core switch uses q≤t. The two-axis bound is floor(t/2).

* integer_sieve.py: produces (h,D,k,r,m,L,w). Here h is the regular three-direction indicator, D the deficit, k the excess bounded face length, r the number of bounded nonquadrilateral faces, m the outer contacts by axis, L the separator counts, and w an **upper bound** on the number of bad edges. For the no-seven-core case the driver finds no initial rows with h=0 and 2≤D≤11.
* postfilters.py: further necessary conditions for every surviving h=0 row with 6≤D≤11. The driver asserts that every such initial row has at least three axes. Additional fields z and V are a lower bound on multiply crossed outer edges and useful-line counts, respectively. Useful lines are partitioned into possible parallel classes; the capacity of an axis pair is computed by parallel-class matching after subtracting the pairs already charged to pentagons. Enumeration of the pentagon sites permits repetition only as allowed by the intersection and incidence constraints.
* ring_check.py: complete finite check for the specified annular cluster words; it tests all binary words up to rotation/reflection, all choices of three inner positions and all nonadjacent first-exit matchings. The geometrically proved forbidden subword IIWII and the common-side condition for the two leaves at consecutive I are both used. All tested cases have no survivors. This includes every possible cyclic word of length ten with six I; it is not restricted to the word with three adjacent I pairs.
* thirteen_witness.py: exact rational support data. It verifies all ten prescribed extrema, strict inequalities at undesignated points, the absence of an off-diagonal absolute half-evaluation on the five pinned axes, all thirteen member-wall assignments, and nineteen anchor contacts. The analytic support-realization and generic avoidance lemmas are separate.
* replay.py: expected counts, coverage checks by (D,k,r), and the combined run of the inherited certificates.

## Residual coverage

For h=1 the initial sieve returns exactly one row:
D=7, k=2, r=1, m=(2,2,2,2,2,2), L=(1,1,1,1,1,1), w≤0.
Its only nonquadrilateral is an all-good hexagon. The three first-exit chords have at least two crossing pairs; consequently at most 13 quadrilateral pairs remain, whereas the violation requires 14. This is a geometric exclusion rather than an assertion of realizability.

For h=0, the positive-excess initial and postfilter counts are:

| D | Initial | Refined |
|---|---:|---:|
|5|1|analytic|
|6|6|5|
|7|29|15|
|8|46|8|
|9|69|8|
|10|25|0|
|11|15|0|

There are exactly 36 postfilter rows, including useful-line count choices. The driver asserts the complete counts by (k,r) as well as the absence of other D in the finite range. It prints each actual row. The following analytic exclusions account for the surviving groups; none is silently discarded in code.

### D=5 (one initial row)

One pentagon with m=(2,2,2,3) and L=(1,1,1,2). Its base and one upper edge are bad and outer, so their common line is not useful. The other top and transverse lines spend one pair. This excludes positive excess. The zero-excess 13-member equality case consequently reduces to the IIWWW cluster, with the ten-member extension followed by the fifth-wall test.

### D=6 (five refined rows)

* (k,r)=(1,1), 2 rows: the one pentagon with two bad outer edges, nonadjacent, splits the quadrilateral clusters and the six-track budget is insufficient.
* (2,1), 3 rows: the hexagon with five separator lines spends at least two line pairs. The remaining repeated-axis row has four outer contacts and three lines on that axis. With at most one bad edge the three lines meet at the sole bad outer contact and are nonparallel, so the odds uniqueness limits the three other singleton axes to at most one partner each. With two bad edges only six tracks remain. A nonregular six-track cluster with nine faces would need a closed six-cycle of three I and three W, forbidden by the no-III and no-IWI conditions on a surrounded large cycle. Multiple clusters and a regular square cannot attain nine.

### D=7 (15 refined rows)

* (2,1), 11 rows: a single hexagon. With one bad edge there are at most seven actual lines, not enough for the eight-track cyclic core that would be needed to obtain twelve quads. A tree with eight tracks has at most eleven faces. With no bad edge all lines are useful, six in total, and the hexagon spends at least two pairs. Thus at most one pair fails to cross in the outer disk. The outer word is a doubled permutation, possibly with one adjacent transposition. An unaffected opposite pair of small boundary vertices in a single nonregular cluster would each be a leaf: a two-sector small fan is reflex, so its consecutive boundary lines cannot meet in the disk when each has only two outer crossings. The two leaves would spend the same line pair twice.
  The split cases require explicit attention. The possible 6+3 split (9+3 faces) is excluded by the six-track nonregular cycle constraints or by the square level limits. The additional 5+4 split (7+5 faces) is **not** discarded by arithmetic. The two clusters need at least five and four distinct lines respectively. There are six lines total, exactly three shared, with two exclusive to one cluster and one to the other. The hexagon's three lines are shared because their chords split quadrilateral tracks and each track in this equality case has a distinct line in its own cluster. Neither pair consisting of one exclusive line from each cluster can be used in a quad or a hexagon. This leaves 13 available pairs, fewer than the required 12+2.
* (2,2), 4 rows: two pentagons with z≥2 imply w≥3. When w=3, there are exactly two bad outer edges and no extra bad incidences. The bad-edge planar dual forces at least two good-edge components containing clusters, and eight tracks cannot attain eleven faces split across them. When w=4 there are seven tracks, insufficient by the refined cluster bound and the small-cycle/holes exclusion.

### D=8 (eight refined rows)

* (2,1), 6 rows: one all-good hexagon, ten tracks, at least sixteen quads. The only possible cluster splits under the track and pair capacities require a four- or five-track cluster above the disk maximum; a hole would need at least six tracks. In the single cluster equality case the split surface is an annulus: the disk alternative would require a surrounded large cycle with too many I. The annulus has inner hexagon and ten-position cyclic word of six I. Its exhaustive corrected replay is in ring_check.py.
* (4,3), 2 rows: m=(2,2,2,2,4), L=(1,1,1,1,4). The four extreme contacts on the repeated axis are all multiple. At least two occur on the hexagon; its 2+2 repeated-axis split spends a crossing of each repeated-axis line with its transverse singleton. The pentagons spend the corresponding remaining crossings at their bases. The four singleton axes can contribute at most six mutual pairs; reaching fourteen requires all to use the same two parallel useful repeated-axis lines. Their spent crossings make this impossible.

### D=9 (eight refined rows)

* (4,2), 5 rows: two hexagons, at most one bad edge. In the seven-singleton case they spend at least four of the 21 potential pairs. Otherwise the three lines on an axis with four outer contacts form a concurrent hub at the only multiple outer contact. They are nonparallel, and the odds restriction allows at most one matched parallel class per other normal. The resulting greedy pair capacities are at most 15 or 14, below the required 19.
* (4,3), 2 rows: two pentagons and one hexagon with w≤3, m=(2,2,2,2,2,4) and L=(1,1,1,1,1,3). One high outer vertex would give a concurrent hub and insufficient pair capacity. Hence there are two high outer vertices and w=3. Both bases are outer and the bad upper steps coincide internally. Their common separator has no other crossings and is nonuseful. The remaining two pentagon pairs and the two hexagon pairs spend four of at most 21 useful pairs, leaving at most 17 instead of 18.
* (4,4), 1 row: four pentagons, z≥4 and w≤6, force at least three clusters. Eleven tracks split into at least three parts of size at least two cannot supply 17 quads: at least one part has at most three tracks and loses at least 9/5 relative to the bound 8t/5 for t tracks.

The checks do not replace the analytical proofs of the track estimates, planar dual and cluster reductions, support geometry, or the absence of other ten- and thirteen-member equality types. In particular the five-profile classification uses the independently established ordering and strict separation of the support conditions. The finite run alone is not a proof of those geometric assertions.

## Inherited computation

The earlier seven modules are unchanged. The one-command driver executes both independent graph certificates for ten members, the fixed-body strict checker, the rational eight-support witness, and the centrally symmetric all-size profile certificate. The cut and witness generation modules are imported by those programs. These computations use exact finite operations and remain part of the proof dependencies.
