"""Independent finite checks of the counts and normalizations in 361–363."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm
from check_296 import run_lean


def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


def original_pairs():
    ans = Counter()
    U, R = 28, 17
    tau = max(len(divisors(i)) for i in range(1, U*R+1))
    for s, D, b1, b2 in product((12, 30, 35, 77, 105), (1, 2, 5, 10),
                                 (1, 2, 3), (1, 3, 7)):
        rr = [r for r in range(1, R+1) if gcd(r, s) == 1]
        for d in divisors(s):
            A = U//d
            p1, p2 = (s//d//gcd(s//d, D*b) for b in (b1, b2))
            raw, reduced = Counter(), Counter()
            for a in range(1, A+1):
                if gcd(a, s//d) != 1:
                    continue
                for r, t in product(rr, repeat=2):
                    raw[(D*b1*d*a*pow(r, -1, s) % s, D*b2*d*a*pow(t, -1, s) % s)] += 1
                    reduced[(a*pow(r, -1, p1) % p1, a*pow(t, -1, p2) % p2)] += 1
            assert Counter(raw.values()) == Counter(reduced.values())
            count = sum(n*n for n in raw.values())
            assert count <= A*R**2*(1+A*R//p1)*(1+R//p2)*tau
            ans["triples"] += raw.total()
            ans["ordered collisions"] += count
            ans["nonunit u"] += raw.total()*(d > 1)
    return ans


def dual_counts():
    ans = Counter()
    s, C, U, M = 77, 2**4*3**2*5**2, 45, 34
    for v, D in product((1, 2, 6, 10, 15, 30), (1, 2, 6, 9, 10, 24, 75)):
        by_phase = defaultdict(list)
        for u, r in product(range(1, U+1), range(1, M+1)):
            if gcd(v*r, s) > 1:
                continue
            g = gcd(D*u, v*r)
            k = v*r//g
            w = 1
            for power in (16, 9, 25):
                part = gcd(power, k)
                if part < power:
                    w *= part
            k0 = k//w
            c0 = gcd(k0, C)
            assert gcd(k0, C//c0*w) == 1
            x = (D*u//g)*pow(s, -1, k0) % k0
            y = pow(x*pow(w, -1, k0)*(C//c0), -1, k0)
            phase = F(y % k0, k0)
            assert phase.denominator == k0
            vp = v//gcd(D*u, v)
            assert k % vp == 0
            G = 1 << (g.bit_length()-1)
            g0 = gcd(g, D)
            g1 = g//g0
            assert u % g1 == 0 and (D//g0)*(u//g1) == D*u//g
            by_phase[w, c0, G, phase].append((u, r, g0, g1))
            ans["dual tags"] += 1
            ans["partial prime powers"] += w > 1
            ans["unit denominator"] += k0 == 1
        for (_, _, G, phase), items in by_phase.items():
            k0 = phase.denominator
            classes = defaultdict(set)
            for u, r, g0, g1 in items:
                assert gcd(D//g0, k0) == 1
                classes[g0].add((u//g1) % k0)
            assert all(len(vals) == 1 for vals in classes.values())
            sizes = Counter((g0, g1) for _, _, g0, g1 in items)
            assert sum(sizes.values()) == len(items)
            for (g0, g1), n in sizes.items():
                assert G <= g0*g1 < 2*G and n <= 1+U//(k0*g1)
            assert len(items) <= len(divisors(D))*(2*G+2*U//k0)
            assert len({(u, g0*g1) for u, _, g0, g1 in items}) == len(items)
            ans["repeated phases"] += len(items) > 1
            ans["distinct gcd for one phase"] += len(sizes) > 1
    return ans


def poles():
    ans = Counter()
    for m, v in product((1, 2, 10, 30, 35, 77, 105), (1, 2, 3, 5, 11, 13, 42)):
        if gcd(m, v) > 1:
            continue
        for d in range(1, 165):
            step = d*d//gcd(d, m)
            assert step == d*d//gcd(d*d, m)
            for a in divisors(gcd(d, m)):
                for c in divisors(gcd(d, v)):
                    assert d % (a*c) == 0
            for j in range(1, 10):
                k = j*lcm(d, v)
                assert k % d == k % v == 0
                assert F(d**3*v, lcm(d, v)**2) == F(d*gcd(d, v)**2, v)
                assert (m*(j*step)) % (d*d) == 0
                ans["pole divisibilities"] += 1
                ans["extra denominator"] += k > j*d
    for S, W, l, Z, R, V in product((21, 30, 35), (30, 44), range(1, 18),
                                      (1, 2, 3, 7, 11), (4, 6, 11), (1, 2, 4, 8)):
        L0, P = l*Z, S*l
        if L0 > R*R:
            continue
        Y2 = S*W*L0
        E = F(Y2, P*R*R)
        assert E == F(W*Z, R*R)
        assert E*l <= W and E*l*F(V*V, Z) <= W*F(V*V, Z)
        ans["kernel scales"] += 1
        ans["reject old Z"] += E > F(W, Z*R*R)
    return ans


if __name__ == "__main__":
    for check in (original_pairs, dual_counts, poles):
        vals = check()
        print(dict(vals), flush=True)
        assert min(vals.values()) > 0
    run_lean(363, "DualFrequencies")
