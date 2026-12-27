"""Extract and verify the leading tensor invariants of the seven (5,5) APN classes.

Source of the seven value tables: M. Brinkmann and G. Leander,
Des. Codes Cryptogr. 49 (2008), 273-288, Theorem 5 and Table 3.
DOI: 10.1007/s10623-008-9194-6. All arithmetic is over F_2.
No new complete APN classification is attempted.
"""
TABLES = [[0,0,0,1,0,2,4,7,0,4,8,13,16,22,28,27,0,8,16,25,5,15,17,26,22,26,14,3,3,13,31,16],[0,0,0,1,0,2,4,7,0,4,8,13,16,22,28,27,0,8,16,25,5,15,17,26,27,23,3,14,14,0,18,29],[0,0,0,1,0,2,4,7,0,4,8,13,16,22,29,26,0,8,16,25,5,15,19,24,7,11,27,22,26,20,1,14],[0,0,0,1,0,2,4,7,0,4,8,13,16,22,29,26,0,8,16,25,5,15,19,24,10,6,22,27,23,25,12,3],[0,0,0,1,0,2,4,8,0,3,6,12,7,16,25,23,0,7,3,22,28,19,9,0,19,8,15,28,21,9,29,2],[0,0,0,1,0,2,4,8,0,3,6,16,8,21,26,29,0,5,12,27,20,6,31,16,7,31,8,22,9,26,17,11],[0,0,0,1,0,2,4,8,0,3,6,16,8,21,26,29,0,6,15,24,18,3,17,30,2,29,14,20,25,13,9,23]]

def mobius(f):
    a = f.copy()
    for i in range(5):
        for j in range(32):
            if j & (1 << i):
                a[j] ^= a[j ^ (1 << i)]
    return a

def rank(rows):
    a = rows.copy()
    r = 0
    for bit in range(4, -1, -1):
        p = next((i for i in range(r, len(a)) if (a[i] >> bit) & 1), None)
        if p is None:
            continue
        a[r], a[p] = a[p], a[r]
        for j in range(r+1, len(a)):
            if (a[j] >> bit) & 1:
                a[j] ^= a[r]
        r += 1
    return r

for no, f in enumerate(TABLES, 1):
    for x in range(1,32):
        assert len({f[y]^f[y^x] for y in range(32)}) == 16
    c = mobius(f)
    d = max(m.bit_count() for m in range(32) if c[m])
    assert d == [2,2,3,3,4,3,3][no-1]
    if d == 3:
        counts = {}
        for ell in range(1,32):
            rows = [0]*5
            for i in range(5):
                for j in range(i+1,5):
                    m = 31 ^ (1 << i) ^ (1 << j)
                    if (ell & c[m]).bit_count() & 1:
                        rows[i] ^= 1 << j
                        rows[j] ^= 1 << i
            r = rank(rows)
            counts[r] = counts.get(r,0) + 1
        if no in (3,4):
            assert counts == {0:1, 2:30}
            assert [(m,c[m]) for m in range(32) if m.bit_count()==3 and c[m]] == [(14,1),(22,2),(26,4),(28,8)]
            assert [c[m] for m in (3,5,9,17)] == [1,2,4,8]
        else:
            assert counts == {4:31}
        print(f"class {no}: degree {d}; scalar dual ranks {counts}")
    elif no == 5:
        top = [c[m] for m in (15,23,27,29,30)]
        assert top == [31,27,18,25,30] and rank(top)==5
        print(f"class {no}: degree {d}; top rank 5")
    else:
        print(f"class {no}: degree {d}")
print("All leading tensor invariants verified.")

