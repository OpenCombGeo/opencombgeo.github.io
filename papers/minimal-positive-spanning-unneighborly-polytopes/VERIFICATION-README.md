# Verification supplement: the exact homogeneous three-fold spanning maximum

This supplement reproduces the finite computations and scalar inequalities used in the proof of
$$
M_r(3)=\max\{6r,F(r)\},\qquad
F(r)=\max_{2\le m\le r+2}\left[m+(r+2-m)\binom{m}{2}\right].
$$
Here $M_r(3)$ is the largest cardinality of an inclusion-minimal family of linear forms on an $r$-dimensional real vector space with at least three positive evaluations at every nonzero vector. The geometric reduction, the rank ledger for witnesses and the constructions are mathematical parts of the accompanying paper, not simulated here.

## Replay

From this directory run:

```sh
python3 verify.py
```

Requirements: Python 3.8 or later (standard library only; `math.comb` requires Python 3.8), with assertions enabled, and GNU `g++` with libstdc++ supporting C++17, GNU bit-count intrinsics and a 32-bit signed `int`. No network or data downloads, randomness, optimization packages, or precomputed case tables are required. Executables are built with `-std=c++17 -O3` in a fresh system temporary directory, removed when the driver exits. Each subprocess must return zero and each Python check must pass before the final `ALL CHECKS PASSED` line is emitted. Use ordinary Python execution, not `python -O`, which disables assertions. The computations are deterministic. Runtime depends on compiler and CPU; the principal sparse scan has taken roughly 40 CPU seconds, and the complete replay includes compiler startup and the smaller graph scans.

## External mathematical dependencies

The external set-pair theorem used in the paper is XunDi Bai, *Tuza's conjecture on intersecting set-pair systems*, December 2026. Specifically, the pinned repository

<https://github.com/Gtorens/tuza-set-pair-lean/tree/a18b8cc2a4fca632410e3b5d38baa046d12ca637>

states the all-rank right-size-two ground-set bound (`ground_le_two`, also `tuza_two` and `tuzaSize_eq_M_iff`) for left rank at least two. The weighted inequality used by the filter is documented in README step 8 as equation (6), and its individual weighted bound for large ranks in step 9. These statements are external theorem inputs; this supplement does not replay the Lean formalization. The usual Bollobás set-pairs inequality, conic Carathéodory theorem and elementary linear algebra are also used in the proof. The code checks only the remaining arithmetic and graph-enumeration assertions, not those external theorems.

## Correspondence with the proof

### 1. Scalar checks (verify.py)

For rank at least 16 the paper uses the individual weighted estimate with a bonus of 1, 1, 1 and 1/2 for padding values 0, 1, 2 and 3. Concavity in the right-ground cardinality reduces this to two endpoints. For each congruence class modulo three, set (r=r_0+3t), (r_0=16,17,18). After multiplying by positive denominators the required inequalities are polynomials of degree at most six. Seven exact rational evaluations determine the Newton forward-difference coefficients; each is nonnegative, so the polynomial is nonnegative at all integers (t\ge0). The same method checks the first differences of $F$ and its comparison with $8r$. In particular, $F(16)=408$, $F(17)=481$ and $F(15)=342$, so the boundary increments are checked directly before the polynomial covers the remaining progression.

For ranks 4 through 15, the driver checks the bounds for few supports, the cutoffs for the rare-omission case, and the scalar bonus inequalities for every integer group parameter in the required ranges. It verifies the analytic remaining rank-nine case using the number of adjacent pairs of missing edges.

### 2. Rare omission (rare.cpp)

Used when the minimum number (s) of supports omitting one label is two or three. The geometric reduction gives a simple bipartite graph on (N\le8) vertices for (s=2), or a tripartite graph with (N+\tau\le11) for (s=3), where (\tau) is its vertex-cover number. These are sufficient supersets of the actual graphs. For (s=2) the program enumerates each possible smaller shore size and every subset of crossing edges. For (s=3) it places a cover inside the first (\min(N-1,11-N)) vertices and enumerates every graph with edges incident to that set, testing three-colorability recursively. It skips isolates. The independent-set recursion branches on whether a chosen vertex belongs to the set; it gives (\tau=N-\alpha(G)).

For each opposite edge (e=uv), the minimum number of vertices needed to hit all other edges while avoiding both endpoints is
$$
N-2-\alpha(G-N[\{u,v\}]).
$$
All neighbors of the endpoints other than those endpoints are forced, and remaining omitted vertices must be independent. The program inserts these exact lower bounds into the rare-omission rank ledger at every relevant rank. A positive excess causes failure. The largest edge list contains 18 entries; bit masks and all arithmetic fit signed 32-bit integers.

### 3. Weighted LP filter (verify.py)

The filter treats the enlarged graph of selected right pairs. Its parameters are (N), number of vertices, and (L), number of edges. For ranks 4 through 15, the complete search ranges are
$$
r\le N\le r+1+\lfloor(r+2)^2/4\rfloor,\qquad
\max(6,N-r-1)\le L\le\min\{\binom N2,\binom{r+2}2\}.
$$
The case (N<r) is handled directly by the set-pair ground bound in the paper. For each possible total trimmed left-plus-right size (m), let (x=N-m), (p=\min(m-2,L-1-x)). Bai's weight is bounded below using a dynamic program over (m-2) left vertices. At each vertex choose (j=0,1) (use the weaker (j=1) if the actual value is 2) and (0\le k\le r+1-j). Minimize the sum of rounded-down contributions (\phi_j(m,k)), subject to at most (p) positive (j)'s and total (k\ge x). These inequalities follow by counting distinct edges and outside vertices. Arithmetic is exact rational before downward rounding at scale (10^9); downward rounding can only weaken the resulting constraint. The second division by the binomial coefficient is rounded down again. Impossible DP states have a sentinel safely above all feasible sums.

For each of seven multipliers the proof's group ledger gives a linear inequality in the possible weights and paddings. A convex combination of the associated two-dimensional cost points has maximal permitted ordinate at a single point or at a combination of two points meeting the weight bound. Integer cross multiplication tests these possibilities. A candidate is discarded only if an exact upper bound contradicts (n\ge\max(6r,F(r))+1).

The surviving case counts are 65 at rank six, 54 at rank seven, one at rank nine, and zero otherwise. The program recomputes these rather than reading a table. It asserts that every survivor belongs to exactly one of three classes: dense cases, sparse cases, or the analytic rank-nine case ((r,N,L)=(9,9,28)). For rank-seven sparse cases the filter with an added cover-number lower bound of seven rules out all such large cover numbers. At rank six, cover number seven implies zero padding at every edge and hence cannot produce a counterexample by the coarse group ledger.

### 4. Dense survivor graphs (dense.cpp)

For every surviving rank-six or rank-seven case with (N\le13), build graphs vertex by vertex, in the reverse order of repeatedly deleting a current minimum-degree vertex. On insertion, try every neighbor subset consistent with that degree. Every graph has such an insertion order. Suppress isomorphic intermediate graphs only after an exact adjacency-preserving bijection has been found by recursive search. The 64-bit unsigned color hash is merely a candidate filter: collisions cannot cause incorrect rejection.

For an edge (e), or a group of selected edges with vertex union (S), write
$$
q(S)=r-N+|S|+\alpha(G-N[S]).
$$
This is the maximum padding for a left set disjoint from (S) hitting every edge not contained in (S). Set (z(e)=q(e)). Negative padding is impossible. The coarse bound from the proof is (n\le N+\sum_e z(e)+2(r-3)). In an intermediate graph the existing edges' maximum padding cannot increase upon extension. Every later edge needs an opposite left covering all existing edges, so its padding is at most (r-\tau) of the intermediate graph. These monotone bounds allow early rejection. At full order, when the coarse bound is insufficient, enumerate groups of two or three edges whose union induces exactly those edges. For a group with (h) bad blocks the extra contribution is at most (q(S)+h-\sum_{e\text{ in group}}z(e)) and requires (q(S)\ge h). An unbounded integer knapsack with total cost at most (r-3) bounds all groups even without imposing their disjointness. The two-type exceptions are already paid in the proof.

### 5. Sparse survivor graphs (sparse.cpp)

This checks a superset of every remaining rank-six and rank-seven candidate: (14\le N\le23), (\max(11,N-3)\le L\le17) for rank six and (\max(14,N-3)\le L\le20) for rank seven. A minimum vertex cover (Y) has size (1\le t\le6), as certified above. Independently enumerate every graph on (Y) up to permutations, then every sorted list of nonempty neighbor masks in (Y) for the independent complement. Retain at least every lexicographically minimal list modulo automorphisms of (Y). The prefix test rejects only when the smallest moved mask rank has strictly increased multiplicity under an automorphism. This suffices for safe pruning because a smaller transformed prefix also makes the complete sorted transformed list smaller. The test can retain additional, nonminimal representatives.

To compute the maximum padding for an edge, enumerate the subset (S\subseteq Y) omitted from the opposite left. For an edge inside (Y), (S) must induce just that edge, and the minimum left size for that choice is (t-|S|+|N_{\mathrm{out}}(S)|). For a crossing edge from (Y) to (j\notin Y), (S) must be independent and meet the neighbor mask of (j) exactly in the edge's endpoint; subtract one from that same left-size formula. At intermediate stages current padding can only decrease and future padding is at most (r-t+1), since a left plus one opposite endpoint is a cover. Reserve at least one edge per additional vertex. With these bounds, prune whenever the coarse group ledger cannot exceed the claimed maximum. At full order an additional minimum-cover test is available, but all surviving parameter ranges are eliminated by the coarse bound itself.

All graph masks fit signed 32-bit integers, graph sums are small, and iteration counts are stored in signed 64-bit integers. The driver invokes every cover size from 1 to 6 at both ranks, checks process status, and verifies all coverage constraints from the filter.

## Reading the result

The output gives the size of the LP survivor sets and the counts allocated to each verification method. Graph programs emit counts of generated graphs or unpruned insertions; these counts do not necessarily count distinct unlabeled graphs. The final PASS indicates that all included computational lemmas were verified, conditional on the mathematical reductions in the paper and the external set-pair theorems above.
