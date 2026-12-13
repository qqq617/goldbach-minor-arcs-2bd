"""Finite checks for 345–347. Run from the repository root."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import gcd

from check_295 import cyclotomic, divide, divisors, mu, phases
from check_296 import run_lean


def check_descent():
    ans = Counter()
    for c, r, a in product(range(1, 31), (1, 2, 3, 5), (1, 2, 4, 6, 10, 12)):
        if gcd(c*a, r) > 1:
            continue
        for k, j, sign in product((1, 2, 3, 4, 6, 8), (1, 2, 3, 6, 8, 12), (-1, 1)):
            p = [0]*c
            for v in phases(c, a*k*pow(r, -1, c) % c, sign*j % c):
                p[v] += 1
            for d in divisors(gcd(c, gcd(j, a*k))):
                dA = gcd(d, a)
                d0 = d//dA
                assert k % d0 == 0
                for z in divisors(gcd(c//d, a//dA)):
                    if mu(z) == 0:
                        continue
                    c1 = c//(d*z)
                    av = a//(dA*z)
                    for zj in divisors(gcd(z, j//d)):
                        zk = z//zj
                        if k % (d0*zk):
                            continue
                        for h in divisors(gcd(zk, j//(d*zj))):
                            i = j//(d*zj*h)
                            m = k//(d0*zk)
                            assert (d*z)**2*av*h*i*m == a*k*j
                            for w in phases(c1, av*pow(r, -1, c1) % c1, sign*h*i*m % c1):
                                p[w*d*z] -= d*z*mu(z)*mu(h)
                            ans["h > 1"] += h > 1
                            ans["d0 > 1 and h > 1"] += d0 > 1 and h > 1
            assert not any(divide(p, cyclotomic(c))[1])
            ans["exact descents"] += 1
    return ans


def check_lift():
    ans = Counter()
    A = 2*19
    for f, v0, c0, s, t in product(range(1, 28), (1, 3, 5, 9, 15, 25, 27),
                                   (2, 3, 6, 11, 14, 21), (11, 13, 17), (11, 13, 17)):
        if (s-t) % f or gcd(c0*s*t, f) > 1 or gcd(s*t, c0*v0) > 1:
            continue
        b = gcd(f, v0)
        g, v = f//b, v0//b
        c = c0*v
        lam = pow(s*v, -1, g)
        for u in (1, 5, 7, 11, 25):
            if gcd(u, c0*v0) > 1:
                continue
            for i in range(5):
                d = c0*pow(s, -1, f) % f + i*f
                if not d or gcd(d, c0*v0) > 1:
                    continue
                z, rem = divmod(d-c*lam, g)
                assert not rem and gcd(z, c) == 1 and (c0-d*t) % f == 0
                for h1, h2 in ((1, -1), (3, 2), (-4, -4)):
                    r1 = pow(d*s*u, -1, c0*v0)
                    r2 = pow(d*t*u, -1, c0*v0)
                    orig = A*f*(h1*r1-h2*r2)
                    k = h1*t-h2*s
                    short = A*k*pow(z*s*t*u, -1, c)
                    assert (orig-b*short) % (c*b) == 0
                    for j in (-2, 0, 3):
                        assert (g*orig+b*j*d-b*g*(short+j*z)-b*c*j*lam) % (b*g*c) == 0
                        ans["phase and completion"] += 1
                        ans["negative z"] += z < 0
                        ans["nontrivial cancellation"] += b > 1 and g > 1 and v > 1
                        ans["cross factor"] += gcd(u, s*t)>1 or gcd(c0, v0)>1
                        ans["d = 1"] += d == 1
    return ans


def check_sparse():
    ans = Counter()
    for H, (s, t) in product(range(2, 9), ((17, 19), (23, 29), (31, 37), (41, 43))):
        S = s
        diffs = Counter(h*t-hh*s for h in range(-H, H+1) for hh in range(-H, H+1)
                        if h*hh and 0 < h*t-hh*s)
        assert set(diffs.values()) == {1}
        for i in range(max(diffs).bit_length()):
            K = 2**i
            vec = [v for v in diffs if K <= v < 2*K]
            if not vec:
                continue
            A1 = Counter(d for v in vec for d in divisors(v))
            B1 = max(d*n*n for d, n in A1.items())
            assert B1 <= 16*H*H*(H*H+S)*Q(S+K, H*S)
            for m, h in product(range(1, 11), range(1, 6)):
                selected = [v//m*h for v in vec if v % m == 0]
                if selected:
                    A2 = Counter(d for v in selected for d in divisors(v))
                    assert m*max(d*n*n for d, n in A2.items()) <= h*B1
                    ans["multiples"] += 1
    return ans


def conditions(q, n, s, r):
    f = n+r-q
    h = f+2*q-1
    E = q+f/2+3*s/2+2*r-1
    assert E == r+h+(f+s)/2-(n-s)
    cost = max(0, (f+h-2*r)/2, f+h-3*r/2, (f+2*h-s-r)/2, (f-r)/2)
    same = f-s+h/2+max(0, f+h-r)/2
    ok = (q >= Q("0.529") and q <= Q(9, 16) and f > 0 and f+h < s
          and q+f < Q(2, 3) and 2*h < q+f and 2*(s+r) > Q(1, 2)
          and 7*(h+s) < 32*h and E+max(cost, same) < 0)
    return ok, E, cost, 2*f+h-s


def examples():
    assert conditions(*map(Q, (".529", ".499", ".18", ".071"))) == (
        True, Q("-.0385"), Q(".0335"), Q(".001"))
    ok, E, _, _ = conditions(*map(Q, (".5625", ".41", ".26", ".20")))
    assert not ok and E == Q(".37625")
    print("positive and excluded examples OK")


if __name__ == "__main__":
    for test in (check_descent, check_lift, check_sparse):
        counts = test()
        print(dict(counts), flush=True)
        assert min(counts.values()) > 0
    examples()
    run_lean(347, "OuterPeriod")
