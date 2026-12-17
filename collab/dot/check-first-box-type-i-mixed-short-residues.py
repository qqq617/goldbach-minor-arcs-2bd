#!/usr/bin/env python3
"""Exact finite identities/corner audit; not a proof of an analytic estimate."""
from fractions import Fraction as F
from itertools import chain, product
from math import gcd
from random import Random


def centered(x, u):
    return (x + u // 2) % u - u // 2


def inv(x, u):
    return pow(x, -1, u)


rng = Random(0xD0B1E16)
seen = {}
checks = 0
def samples():
    for _ in range(180_000):
        u = rng.choice((11, 13, 17, 19, 23, 29))
        R = rng.choice((3, 4, 5, 6, 7, 8, 9, 10))
        ss = [s for s in range(20, 41) if gcd(s, u * R) == 1]
        s = rng.sample(ss, 4)
        h = [rng.choice((-3, -2, -1, 1, 2, 3)) for i in range(4)]
        a = rng.choice((-4, -3, -2, -1, 1, 2, 3, 4))
        d = rng.randrange(1, 5)
        if gcd(a, d) == 1:
            yield u, R, s, h, a, d

probes = (
    (11, 7, (20,30,10,12), (2,-3,-5,7), -3,1),
    (11, 7, (20,30,19,13), (2,-3,1,7), -3,2),
)
counterexample = None
for u,R,(s1,s2,s3,s4),(h1,h2,h3,h4),a,d in chain(probes, samples()):
    Q1, Q2 = s1*s2, s3*s4
    k, kp = h1*s2-h2*s1, h3*s4-h4*s3
    B = k*Q2 - kp*Q1
    xi = centered(a*Q1-d*Q2, u)
    eta = centered(a*k-d*kp, u)
    theta = (a*k-eta)*s3 - h3*(a*Q1-xi) + d*h4*s3*s3
    lam = eta*Q1-xi*k
    assert theta % u == 0 and (lam-d*B) % u == 0
    assert (s4 - inv(d*s3, u)*(a*Q1-xi)) % u == 0
    assert (h4 - inv(d*s3, u)*(eta-a*k+d*h3*s4)) % u == 0
    if not theta:
        dividend = h3*(a*Q1-xi)
        assert dividend and dividend % s3 == 0
        num = dividend - (a*k-eta)*s3
        assert num == d*s3*s3*h4
    if not lam and (xi or eta):
        assert xi and F(eta*Q1, xi) == k
    checks += 1
    if not B or B % R:
        continue
    gamma = (B//R)*inv(Q1*Q2, u) % u
    assert (gamma == 0) == (B % u == 0) == (lam % u == 0)
    label = ("N1" if theta else "N0") if gamma else (
        "L1" if lam else (("L01" if theta else "L00") if xi or eta else "origin")
    )
    seen[label] = seen.get(label, 0) + 1
    if not xi and not eta and a*k != d*kp:
        seen["origin_not_integer"] = seen.get("origin_not_integer", 0) + 1
        lam_R = {h*inv(s,R) % R for h,s in zip((h1,h2,h3,h4),(s1,s2,s3,s4))}
        if len(lam_R) == 4 and counterexample is None and k*kp and abs(k) != abs(kp):
            counterexample = (u,R,(s1,s2,s3,s4),(h1,h2,h3,h4),a,d,k,kp,B)

assert set(seen) == {"N1", "N0", "L1", "L01", "L00", "origin", "origin_not_integer"}, seen
assert counterexample is not None
print("Origin extrapolation counterexample:", counterexample)
pairs = 0
for s1,s2 in product(range(4,40), repeat=2):
    M = 6
    g = gcd(s1,s2)
    tab = {}
    for h1,h2 in product(range(-M,M+1),repeat=2):
        v = h1*s2 - h2*s1
        tab[v] = 1 + tab.get(v, 0)
    assert max(tab.values()) <= 1 + 2*M//max(s1//g,s2//g)
    pairs += 1

maxima = [F(-5)]*5
threshold = F(5)
frames = 0
t, x, y = map(F, (".040",".0165",".0165"))
for q,n,p in product((F(".5624"), F(".5625")),
                     (F(".28995"), F(".29005")),
                     (F(".262265"), F(".26306"))):
    s, f, h = q-p, n-p, 2*q+n-p-1
    assert F(0) < h < n < s and 2*s > x and t < n
    assert (h+s) > n  # no accidental THV < N assumption
    for w in (F(0), f):
        base = h-(s+f)/2-2*w
        rows = (
            w+s+2*h-p-3*n/2,
            w+h-p-n/2,
            w+s+h-2*n,
            w+s-2*n,
            w-h-n,
        )
        seq = [base + (r + 2*t+x+y)/2 for r in rows]
        maxima = [max(a,b) for a,b in zip(maxima,seq)]
        threshold = min(threshold, -2*base-rows[0])
        frames += 1
target = list(map(F, ("-.0004925","-.0819775","-.018265",
                      "-.0946075","-.175695")))
assert maxima == target, maxima
assert threshold == F(".113985")
print("Exact checks:", checks, "locked branches:", sorted(seen.items()))
print("Affine pairs:", pairs, "corners:", frames, "maxima:", [float(x) for x in maxima])
print("Maximum sufficient generic witness count exponent:", float(threshold))
