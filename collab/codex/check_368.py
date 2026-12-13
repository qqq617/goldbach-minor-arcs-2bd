"""Finite checks for notes 365–368. Run from the repository root."""
from collections import Counter
from cmath import exp
from fractions import Fraction as F
from functools import lru_cache
from itertools import product
from math import gcd, lcm, pi
from check_296 import run_lean


def exp1(j, n):
    return exp((2j*pi/n)*(j % n))


@lru_cache(None)
def primes(n):
    return tuple(p for p in range(2, n+1) if n % p == 0 and not any(
        p % d == 0 for d in range(2, p)))


def part(n, m):
    s = gcd(n, m)
    while gcd(n//s, m) > 1:
        s *= gcd(n//s, m)
    return s


@lru_cache(None)
def chars(n, primitive=False):
    # The units at 2^a use the two generators -1 and 5 (when a>=3).
    if n == 1:
        return [(1+0j,)]
    if len(primes(n)) > 1:
        a = part(n, primes(n)[0])
        b = n//a
        return [tuple(x[j % a]*y[j % b] for j in range(n))
                for x in chars(a, primitive) for y in chars(b, primitive)]
    p = primes(n)[0]
    phi = n-n//p
    if p == 2 and n >= 8:
        gs = [(n-1, 2), (5, phi//2)]
    else:
        g = next(t for t in range(1, n) if gcd(t, n) == 1 and
                 len({pow(t, i, n) for i in range(phi)}) == phi)
        gs = [(g, phi)]
    coords = list(product(*(range(order) for _, order in gs)))
    ids = []
    for exps in coords:
        j = 1
        for e, (g, _) in zip(exps, gs):
            j = j*pow(g, e, n) % n
        ids.append(j)
    assert len(set(ids)) == phi
    out = []
    for freqs in coords:
        value = [0j]*n
        for j, xs in zip(ids, coords):
            lam = 1
            for f, x, (_, order) in zip(freqs, xs, gs):
                lam *= exp1(f*x, order)
            value[j] = lam
        if primitive and all(abs(value[j]-1) < 1e-8 for j in ids if (j-1) % (n//p) == 0):
            continue
        out.append(tuple(value))
    return out


def fourier():
    ans = Counter()
    for q in range(1, 37):
        group = chars(q)
        assert len(group) == sum(gcd(j, q) == 1 for j in range(q))
        for tag in range(9):
            cy = [((3*j+2*tag) % 11-5) + 1j*((j*j-tag) % 7-3)
                  if gcd(j, q) == 1 else 0j for j in range(q)]
            z = [sum(a*exp1(j*m, q) for j, a in enumerate(cy)) for m in range(q)]
            A = [sum(a*b.conjugate() for a, b in zip(z, chi))/len(group) for chi in group]
            mass = sum(abs(a)**2 for a in A)
            avg = sum(abs(z[j])**2 for j in range(q) if gcd(j, q) == 1)/len(group)
            assert abs(mass-avg) < 1e-8
            assert mass <= q/len(group)*sum(abs(a)**2 for a in cy)+1e-8
            for j in range(q):
                if gcd(j, q) == 1:
                    assert abs(sum(a*chi[j] for a, chi in zip(A, group))-z[j]) < 1e-8
                    ans["reconstructed units"] += 1
            ans["Parseval"] += 1
    return ans


def pole_count():
    ans = Counter()
    for d, w in product((1, 3, 4, 5, 7, 8, 9, 12, 15, 16, 20, 21, 24),
                         (1, 2, 3, 4, 5, 6, 8, 9, 10, 12, 15)):
        di = part(d, w)
        do = d//di
        for psi in chars(w):
            k = do  # k is coprime to w, and this choice allows a pole.
            m = lcm(w, d, k)
            count = 0
            for chi in chars(d, True):
                hit = False
                for inv in (0, 1):
                    x = [a.conjugate() if inv else a for a in chi]
                    a0 = sum(x[j % d]*psi[j % w]*exp1(j, k) for j in range(m))/m
                    local = all(abs(x[j % d]*psi[j % w]-1) < 1e-8
                                for j in range(m) if (j-1) % do == 0 and gcd(j, m) == 1)
                    assert (abs(a0) > 1e-8) == local
                    if local:
                        assert di <= w and w % di == 0
                        assert abs(abs(a0)-len(chars(w))/w/do**0.5) < 1e-8
                        hit = True
                    ans["means"] += 1
                count += hit
            assert count <= 2*do
            ans["character sets"] += 1
            ans["nonempty shared"] += int(di > 1 and count > 0)
    return ans


def first_phases():
    ans = Counter()
    for v, D, E, L in product((1, 2, 3, 6), (1, 3, 4, 7, 15), (1, 5, 7),
                               (4, 9, 18, 36, 72, 144, 400, 864)):
        for r in range(1, 42):
            g = gcd(D, v*r)
            k = v*r//g
            if gcd(E, v*r) > 1:
                continue
            w = 1
            for p in primes(k):
                a = part(k, p)
                if a < part(L, p):
                    w *= a
            m = k//w
            c = gcd(L, m)
            assert gcd(m, w) == gcd(m, L//c) == 1
            for adjusted in (L, L//part(L, w), lcm(L, w*w)):
                J = adjusted//c
                for e in sorted(set((1, w, w*w))):
                    predicted = D//g*e*pow(w*E, -1, m)*J % m
                    assert gcd(predicted, m) == 1
                    considered = 0
                    for y in (11, 13, 15, 17, 19, 21):
                        s = E*y
                        if gcd(y, E*v*r) > 1:
                            continue
                        x = D//g*pow(s, -1, k) % k
                        W = J*y
                        assert gcd(m, W) == 1
                        a = x*e*pow(w, -1, m) % m
                        assert (a*W-predicted) % m == 0
                        assert pow(a*W, -1, m) == pow(predicted, -1, m)
                        assert F(W, s) == F(J, E)
                        f0 = pow(W, -1, c)
                        b0 = (W*f0-1)//c
                        f1 = pow(a*W, -1, m)
                        b1 = (a*W*f1-1)//m
                        assert W*f0-b0*c == a*W*f1-b1*m == 1
                        assert W*(m*f0-f1*c) % (c*W) == 0
                        assert (-m*b0+f1*W-m//c) % W == 0
                        assert (x*s-D//g) % w == 0
                        considered += 1
                        ans["phase and matrix"] += 1
                        ans["partial and exact"] += int(w > 1 and c > 1)
                        ans["common variable and fixed level"] += int(gcd(y, L) > 1)
                    assert considered > 1
    return ans


def scales():
    ans = Counter()
    # Exponents of base S in units of 1/3400; include R*=6/17 and U=4/17.
    S = 3400
    for R, U, v, ds, b, j, Ygap, om in product(
            (980, 1099, 1200, 1201, 1450, 1700), (0, 1, 210, 600, 800),
            (0, 5, 201, 500, 1200, 1800), (0, 50, 300), (0, 37, 330),
            (0, 250), (0, 15, 400), (-100, 0, 21)):
        x = v+R
        r = min(R, 1200)
        vs = x-r
        d = ds+b+j
        Y = S+x-d-Ygap
        W = S+2*vs
        L0 = 2*Y-S-W
        if x > S or L0 < 0:
            continue
        T = 2*x+Y+b+U-W+om
        Y20 = S+W-b-L0-ds
        Ltimes = S+W
        assert 2*x+2*T-Ltimes-Y20 <= 2*om
        assert 2*x+2*R-Ltimes <= 0
        assert x+T-Ltimes <= om
        assert 2*T-2*R-Ltimes <= 2*om
        ans["scales"] += 1
        ans["equality in first bound"] += int(2*x+2*T-Ltimes-Y20 == 2*om)
    return ans


if __name__ == "__main__":
    for check in (fourier, pole_count, first_phases, scales):
        vals = check()
        print(dict(vals), flush=True)
        assert min(vals.values()) > 0
    run_lean(368, "DualFrequencies", "DoubleSwitch")
