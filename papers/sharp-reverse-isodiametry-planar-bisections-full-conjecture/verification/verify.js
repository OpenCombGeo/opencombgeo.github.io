/*
Exact verifier for the finite cap-envelope inequality in the affine
Behrend bisection proof. Run: node verify.js certificate.json
No floating optimization or approximate comparison is used.
*/
'use strict';

function verify(entries) {
  function require(ok, reason) {
    if (!ok) throw Error(reason);
  }

  const den = 1000000n; // Each listed intercept is an integer divided by den.
  const table = new Map();
  let maxDepth = 0;
  let testedBoxes = 0, nearTriangle = 0, impossible = 0, pointTests = 0;

  require(Array.isArray(entries) && entries.length > 0, "Empty certificate");
  for (const entry of entries) {
    require(Array.isArray(entry) && (entry.length === 1 || entry.length === 2),
      "Malformed entry");
    const [box, candidate] = entry;
    require(box.length === 4 && box.every(Number.isSafeInteger), "Malformed box");
    const [x,y,z,k] = box;
    require(k >= 0 && k <= 20 && x >= 0 && x <= y && y <= z && z < 2 ** k,
      "Box outside the ordered cube tree");
    require(!table.has(box.join(',')), "Duplicate box");
    if (candidate !== undefined) {
      require(Array.isArray(candidate) && candidate.length === 6 &&
        candidate.every(Number.isSafeInteger), "Malformed assignment");
      const [axis, coordinate] = candidate;
      require(axis >= 0 && axis < 3 && (coordinate === 0 || coordinate === 1),
        "Invalid cut frame");
    }
    maxDepth = Math.max(maxDepth, k);
    table.set(box.join(','), entry);
  }

  // At integer coordinates divided by L; the cyclic order repeats a
  // vertex on a degenerate edge. All nonconstant slopes are +/-1.
  function maxSquared(a,b,c,L,q,coordinate,U,V,W) {
    const P = [
      [-2n*a, 0n], [2n*b, 0n], [L+b, L-b], [L-c, L+c],
      [c-L, L+c], [-L-a, L-a]
    ];
    const sides = [[], []];
    for (let j = 0; j < P.length; ++j) {
      const p = P[j], r = P[(j+1) % P.length];
      const e = p[coordinate]-q, f = r[coordinate]-q;
      if (e >= 0n) sides[0].push(p);
      if (e <= 0n) sides[1].push(p);
      if (e*f < 0n) {
        const d = e-f;
        const ratios = [e*(r[0]-p[0]), e*(r[1]-p[1])];
        require(ratios.every(x => x % d === 0n), "Unexpected intersection denominator");
        const intersection = [p[0]+ratios[0]/d, p[1]+ratios[1]/d];
        require(intersection[coordinate] === q, "Wrong intersection");
        sides[0].push(intersection);
        sides[1].push(intersection);
      }
    }
    let highest = 0n;
    for (const side of sides) {
      for (let j = 0; j < side.length; ++j) {
        for (let k = 0; k < j; ++k) {
          const X = side[j][0]-side[k][0], Y = side[j][1]-side[k][1];
          const value = U*X*X+2n*V*X*Y+W*Y*Y;
          if (value > highest) highest = value;
        }
      }
    }
    return highest;
  }

  function verifyBox(box, candidate) {
    const [x,y,z,k] = box;
    const power = 2n ** BigInt(k);
    if (candidate === undefined) {
      if (100n*BigInt(x+y+z+3) <= power) {
        ++nearTriangle; // The separately proved local analytic inequality.
        return;
      }
      require(3n*BigInt(x) >= 2n*power, "Unproved analytic box "+box);
      ++impossible; // All cap depths >=2/3 are impossible.
      return;
    }
    const [axis, coordinate, intercept, u,v,w] = candidate;
    const [U,V,W] = [u,v,w].map(BigInt);
    const det = U*W-V*V;
    require(U > 0n && det > 0n, "Nonpositive metric "+box);
    const L = 2n*den*power, q = 2n*power*BigInt(intercept);

    // Every parameter threshold where the vertex/half incidence can change.
    const thresholds = (coordinate === 1) ?
      [[L-q], [L-q], [q-L]] :
      [[-q/2n,-L-q], [q/2n,q-L], [L-q,L+q]];
    const d = [x,y,z];
    const p = [d[(axis+1)%3], d[(axis+2)%3], d[axis]];
    const nodes = p.map((j,m) => {
      const low = 2n*den*BigInt(j), high = low+2n*den;
      return [low, high, ...thresholds[m].filter(t => low < t && t < high)];
    });
    for (const a of nodes[0]) for (const b of nodes[1]) for (const c of nodes[2]) {
      const M = maxSquared(a,b,c,L,q,coordinate,U,V,W);
      const S = L+a+b+c;
      require(27n*S*S*L*L*det > 16n*M*M, "Failed strict check "+box);
      ++pointTests;
    }
    ++testedBoxes;
  }

  // A sorted point has nondecreasing canonical dyadic indices. Closed
  // boxes include all relevant boundaries, including parameter value 1.
  function checkCover(x,y,z,k) {
    if (x > y || y > z) return;
    const key = [x,y,z,k].join(',');
    if (table.has(key)) {
      verifyBox(...table.get(key));
      table.delete(key);
      return;
    }
    require(k < maxDepth, "Missing ordered leaf "+key);
    for (let i=0;i<2;++i) for (let j=0;j<2;++j) for (let l=0;l<2;++l) {
      checkCover(2*x+i,2*y+j,2*z+l,k+1);
    }
  }

  checkCover(0,0,0,0);
  require(table.size === 0, "Unused or conflicting leaf");
  return { leaves:entries.length, maxDepth, testedBoxes, nearTriangle,
    impossible, pointTests };
}

if (typeof require !== 'undefined' && typeof process !== 'undefined') {
  const fs = require('node:fs');
  if (process.argv.length !== 3) throw Error("Usage: node verify.js certificate.json");
  console.log(JSON.stringify(verify(JSON.parse(fs.readFileSync(process.argv[2], 'utf8')))));
}
