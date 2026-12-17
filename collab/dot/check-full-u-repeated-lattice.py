"""Finite CRT/lattice/layout checks for the true one-axis repeated patterns."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product
from math import gcd

primes = (11, 13, 17, 19, 23, 29, 31)
composite_checks = grid_checks = 0
for R in (6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 25, 27, 30):
    for p, q in combinations(primes, 2):
        if gcd(p*q, R) != 1:
            continue
        for a, b in product(range(-12, 13), repeat=2):
            if (a, b) == (0, 0) or (a*q-b*p) % R:
                continue
            m = gcd(a, b)
            d = gcd(m, R)
            v = R//d
            aa, bb = a//m, b//m
            assert gcd(aa, v) == gcd(bb, v) == 1
            assert (aa*q-bb*p) % v == 0
            if v > 1:
                assert p*pow(q, -1, v) % v == aa*pow(bb, -1, v) % v
            composite_checks += 1
        for x in range(R):
            for h in range(-2, 3):
                # Grid offsets at fixed coordinate are arbitrary and
                # become one affine coset, rather than a new slope.
                w1 = (pow(p, -1, R)*x+h) % R
                w2 = (pow(q, -1, R)*x+2*h) % R
                assert (p*w1-q*w2 - h*(p-2*q)) % R == 0
                grid_checks += 1

edges = list(combinations(range(4), 2))
kinds = Counter()
for eds in combinations_with_replacement(edges, 3):
    deg = sorted(Counter(v for e in eds for v in e).values())
    if deg[-1] > 2:
        continue
    if len(set(eds)) == 2:
        assert deg == [1, 1, 2, 2] and len(set.union(*map(set, eds))) == 4
        kinds["double+single"] += 1
    elif len(deg) == 3:
        assert deg == [2, 2, 2] and len(set(eds)) == 3
        kinds["triangle+isolated"] += 1
    else:
        assert deg == [1, 1, 2, 2] and len(set(eds)) == 3
        kinds["path"] += 1
assert kinds == {"path": 12, "triangle+isolated": 4, "double+single": 6}

corners = product(map(F, ('.28995', '.29005')),
                  map(F, ('.29989', '.300185')),
                  map(F, ('.5624', '.5625')))
ratios = [[], [], []]
for z, s, q in corners:
    h = z+s+q-1
    assert 2*h > s > z
    for j in range(3):
        ratios[j].append(2*h-s+F(j, 2)*(s-z))
assert tuple(map(max, ratios)) == tuple(map(F, ('.005285', '.0103525', '.015420')))
assert max(ratios[-1]) < F('.016')
print(composite_checks, "composite short directions;", grid_checks,
      "affine grid checks;", dict(kinds), "and exact endpoint costs pass")
