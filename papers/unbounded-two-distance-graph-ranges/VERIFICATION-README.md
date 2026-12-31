# Reproduce the exact finite check

Run `python3 -B check_anchor.py` (Python 3 standard library only). It enumerates the 374 retained triangles, the 222 lattice vertices, the 597 elementary edges, and their triangle-dual adjacency. It checks all required frame vertices and the midpoint witnesses, the squared lengths of the saturated path, the 3-by-3 nonconcyclic/non-two-line patch, and the added unit edge. Expected output:

```
triangles, vertices, elementary edges, dual reachable: 374 222 597 374
required points, midpoint witnesses, path saturation, patch, pq added: PASS
anchor edges after pq: 598
```

All finite checks use integer arithmetic on triangular-lattice coordinates. The analytic path avoidance, grid, switch, state transport, union operation and range classification are proved in the manuscript. The finite code does not test numerical instances of variable (d) and does not purport to substitute for the full proof.

The deterministic archive contains this README, the checker, and its SHA-256 manifest. The same checker is also included in the manuscript source directory.
