"""Finite arithmetic check only, not a proof of the analytic fourth moment."""
from collections import Counter, defaultdict
from cmath import exp, pi
from fractions import Fraction as Q
from itertools import product
from math import gcd, isclose, isqrt


def primes(lo, hi):
    return [p for p in range(lo, hi + 1)
            if all(p % d for d in range(2, isqrt(p) + 1))]


def check():
    A, F, P, L = 30, 3, 23, 3
    us, ds, rs = primes(53, 79), primes(37, 101), primes(103, 131)
    assert 4*L*F < min(ds) and 2*P < min(us)
    counts = Counter()
    # A model T only: frequencies -2,-1,1,2 and fixed coefficients.
    for u, r in product(us, rs):
        c = u*r
        labels = [(l, g, u-l*g) for l in range(-P, P+1) if l
                  for g in range(1, F+1) if u-l*g in ds]
        x = [g*pow(d, -1, c) % c for l, g, d in labels]
        val = [Q(g, d) for l, g, d in labels]
        recip = [Q(1, l) for l, g, d in labels]
        assert len(set(x)) == len(x)
        for z, (l, g, d) in zip(x, labels):
            assert (z*l+1) % u == 0 and (z*d-g) % r == 0
        ks = [(a*A*pow(s, -1, c) % c, complex((a+s) % 3-1, a/4))
              for s in (103, 107, 109, 113) if c % s
              for a in (-2, -1, 1, 2)]
        def w(y):
            return abs(sum(b*exp(2j*pi*((h*y) % c)/c) for h, b in ks))**2
        bins = defaultdict(list)
        lhs = 0.0
        counts["moduli"] += 1
        for i, j in product(range(len(x)), repeat=2):
            if i == j:
                continue
            counts["pairs"] += 1
            score, k, y = max((w(t*(x[i]-x[j]) % c), t, t*(x[i]-x[j]) % c)
                              for t in range(1, L+1))
            assert y and gcd(c, A*k) == 1
            l, g, d = labels[i]
            m, h, e = labels[j]
            assert (y % u == 0) == (l == m)
            assert (y % r == 0) == ((g*e-h*d) % r == 0)
            if not y % u:
                counts["nonunit_u"] += 1
            if not y % r:
                counts["nonunit_r"] += 1
            bins[y].append((i, j, k, k*(val[i]-val[j]), k*(recip[i]-recip[j])))
            if gcd(c, y) == 1:
                lhs += score
        energy = sum(len(b)**2 for b in bins.values())
        counts["energy"] += energy
        rhs1 = sum(len(b)*w(y) for y, b in bins.items() if gcd(c, y) == 1)
        assert isclose(lhs, rhs1, rel_tol=1e-10)
        m4_sub = sum(w(y)**2 for y in bins if gcd(c, y) == 1)
        assert lhs**2 <= (1+1e-10)*energy*m4_sub
        for b in bins.values():
            for (i,j,k,v,t),(a,b2,h,v2,t2) in product(b, repeat=2):
                D, E = v-v2, t-t2
                assert D.numerator % r == 0 and E.numerator % u == 0
                if D:
                    counts["D_nonzero_E_zero" if not E else "both_nonzero"] += 1
                else:
                    d1, d2, d3, d4 = (labels[z][2] for z in (i,j,a,b2))
                    assert d1 == d3 and d2 == d4
                    if d1 == d2:
                        counts["all_equal"] += 1
                        if (i,j) != (a,b2):
                            counts["all_equal_nontrivial"] += 1
                    else:
                        counts["paired_distinct"] += 1
                        assert k*labels[i][1] == h*labels[a][1]
                        assert k*labels[j][1] == h*labels[b2][1]
    assert counts["energy"] == sum(counts[z] for z in
        ("D_nonzero_E_zero", "both_nonzero", "all_equal", "paired_distinct"))
    assert min(counts[key] for key in ("all_equal_nontrivial","nonunit_u",
           "nonunit_r","both_nonzero","D_nonzero_E_zero")) > 0
    print(dict(sorted(counts.items())))
    n = Counter(Q(1,i)-Q(1,j) for i,j in product(range(-P,P+1), repeat=2) if i*j)
    for k,h in product(range(1,L+1), repeat=2):
        assert sum(a*n[Q(k,h)*t] for t,a in n.items()) <= sum(a*a for a in n.values())
    # Exact corner arithmetic, in millionths before division by 2.
    corners = list(product((289950,290050),(299890,300185),(562400,562500)))
    for z,s,q in corners:
        f,h = z+s-q, z+s+q-1000000
        assert 147000+f < z and 2*f < z and z < s
        assert 2*h-z-s <= -284765 and h-s <= -147450
        for Lexp, bound in ((140000,-7450),(147000,-450)):
            assert max(Q(2*h-z-s,2),Lexp+h-s,-z,s-q,-s) <= bound
    print("8 exponent corners; all checks passed")


if __name__ == "__main__":
    check()

