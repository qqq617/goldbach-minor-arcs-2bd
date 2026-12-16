"""Finite checks only: two-scale Poisson, graph inclusion-exclusion, and exponent budget."""

from cmath import exp
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd, pi, prod
from random import Random

rng = Random(20261216)
edges = tuple(combinations(range(4), 2))
ps = (7, 11, 13, 17)
D = prod(ps)
colors = ((7, 11), (13, 17), (19, 23), (29, 31))

# A Gaussian supplies its own exact Fourier formula, with an arbitrary complex
# translation modulating each term; same value at a=0 in the two caps.
poisson = locks = 0
for p, z, H, H0, beta in product(ps, range(17), (2.0, 3.0), (0.6, 1.25), (0.0, 0.13)):
    z %= p
    ordinary = lambda a: (
        exp(-pi*(a/H)**2+2j*pi*beta*a/H)
        - exp(-pi*(a/H0)**2+2j*pi*beta*a/H0)
    )
    assert ordinary(0) == 0
    al = sum(ordinary(a)*exp(-2j*pi*z*a/p) for a in range(-40, 41))/p
    ar = sum(
        (H*exp(-pi*(H*(v/p)-beta)**2) - H0*exp(-pi*(H0*(v/p)-beta)**2))/p
        for v in (z+l*p for l in range(-40, 41))
    )
    assert abs(al-ar) < 5e-13
    poisson += 1

for p, t in combinations(ps, 2):
    for u, r, A, ell in ((2, 4, 3, 1), (3, 6, 2, 2), (4, 6, 1, 3)):
        assert gcd(u, r) > 1 and gcd(u*r*A, p*t) == 1 and gcd(ell*A, u) == 1
        for v, w in product(range(-5, 6), repeat=2):
            wpt = (v + p*((w-v)*pow(p, -1, t) % t)) % (p*t)
            assert wpt % p == v % p and wpt % t == w % t
            for Z in range(-160, 161):
                if (ell*Z+A) % u:
                    continue
                x, y = Z-u*r*v, Z-u*r*w
                assert x != 0 and y != 0
                assert ((x % p == 0) and (y % t == 0)) == ((Z-u*r*wpt) % (p*t) == 0)
                locks += 1

def components(E):
    parent = list(range(4))
    def root(i):
        while parent[i] != i:
            i = parent[i]
        return i
    for i, j in E:
        parent[root(i)] = root(j)
    return tuple(tuple(i for i in range(4) if root(i) == j) for j in range(4) if root(j) == j)

# Integer Gaussian coefficients: no floating comparison on weighted masks.
graph_counts = {k: 0 for k in ((1,1,2), (2,2), (1,3), (4,))}
tests = 0
for iteration in range(12):
    delta = iteration % 3
    opts = [tuple((v, complex(rng.randrange(-4, 5), rng.randrange(-4, 5)))
                  for v in range(-2, 3) for p in cc if rng.randrange(3) != 0) for cc in colors]
    def graph_sum(J, E):
        return sum(prod(x for _,x in v)
                   for v in product(*(opts[j] for j in J))
                   if all(abs(v[J.index(i)][0]-v[J.index(j)][0]) <= delta for i,j in E))
    direct = sum(prod(x for _, x in v)
                 for v in product(*opts)
                 if any(abs(v[i][0]-v[j][0]) <= delta for i,j in edges))
    reconstructed = 0j
    for n in range(1, 7):
        for E in combinations(edges, n):
            sets = components(E)
            graph_counts[tuple(sorted(map(len, sets)))] += 1
            pieces = prod(graph_sum(J, tuple(e for e in E if e[0] in J)) for J in sets)
            assert pieces == graph_sum(tuple(range(4)), E)
            reconstructed += (-1)**(n+1)*pieces
            tests += 1
    assert direct == reconstructed

corners = product((F(".28995"), F(".29005")),
                  (F(".29989"), F(".300185")), (F(".5624"), F(".5625")))
max_budget = [F(-10)]*4
d = F(".0025")
for z, s, q in corners:
    f, h, v = z+s-q, z+s+q-1, 1-z-q
    assert s-h == v and s > z
    assert h-s/2-F(".0027") <= F("-.0000575")
    assert z+s+v+F(".0027") < 3*s
    assert h+2*s+s+4*(h-s)+2*(z+s)+3*v == 2*z+4*s+2*h
    budget = (d+(s-z-f)/2, 2*d-f, 2*d-(v+f)/2, 3*d-v-f)
    assert budget[0] == d+(q-2*z)/2
    assert all(b <= F("-.0062") for b in budget)
    max_budget = [max(a,b) for a,b in zip(max_budget, budget)]
assert max_budget[0] == F("-.0062")
print(f"{poisson} two-scale Poisson checks; {locks} CRT/nonzero-lock checks; {tests} weighted graph checks")
print("Worst exponents: " + ", ".join(str(float(x)) for x in max_budget))
