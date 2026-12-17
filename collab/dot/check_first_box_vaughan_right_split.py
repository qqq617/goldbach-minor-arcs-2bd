#!/usr/bin/env python3
"""Exact Vaughan convolution coefficients and corner gates; not an analytic proof."""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def factors(n):
    out = {}
    for p in range(2, isqrt(n)+1):
        while n % p == 0:
            out[p] = out.get(p, 0)+1
            n //= p
        if n == 1:
            break
    if n != 1:
        out[n] = out.get(n, 0)+1
    return out


def divisors(n):
    return [d for d in range(1, n+1) if n % d == 0]


def moebius(n):
    fs = factors(n)
    return 0 if any(k > 1 for k in fs.values()) else (-1)**len(fs)


def von(n):
    fs = factors(n)
    return {next(iter(fs)): 1} if len(fs) == 1 else {}


def add(out, src, multiplier=1):
    for p, z in src.items():
        out[p] = out.get(p, 0) + multiplier*z
    return out


witnesses = 0
for n, U, V in product(range(1, 161), (1, 3, 8, 30), (1, 5, 11, 42)):
    first = {}
    second = {}
    fourth = {}
    for a in divisors(n):
        if a <= U:
            add(first, factors(n//a), moebius(a))
            for b in divisors(n//a):
                if b <= V:
                    add(second, von(b), moebius(a))
        else:
            for b in divisors(n//a):
                if b > V:
                    add(fourth, von(b), moebius(a))
    ans = add(first, second, -1)
    add(ans, von(n) if n <= V else {})
    add(ans, fourth)
    assert {p: z for p, z in ans.items() if z} == von(n)
    witnesses += 1


frame = {k: tuple(map(F, z)) for k, z in {
    "y": (".25995", ".26005"), "z": (".28995", ".29005"),
    "t": (".29995", ".30005"), "d": (".199815", ".20006"),
    "v": (".29989", ".300185"), "eta": (".06245", ".0625"),
    "q": (".5624", ".5625"),
}.items()}
plans = (
    ("A", ".00045", ".0112", "t", lambda g: g["v"]-g["w"], False),
    ("B", ".0107", ".013", "z", lambda g: g["v"]-g["w"], False),
    ("C", ".0122", ".058", "y", lambda g: g["d"]+g["w"], False),
    ("D", ".050", ".0865", "y", lambda g: g["v"]-g["w"], False),
    ("E", ".085", ".112", "y", lambda g: g["d"], True),
    ("F", ".104", ".1502", "y", lambda g: g["eta"]+g["v"]-g["w"], False),
)
expected = {
    "A": (".000215", "-.00109", "-.19102"),
    "B": (".000465", "-.01929", "-.19562"),
    "C": (".00189", "-.004415", "-.000995"),
    "D": (".009765", "-.00579", "-.00512"),
    "E": (".05989", "-.00295", "-.014715", "-.089295"),
    "F": (".001265", "-.00454", "-.00137"),
}
prev = F(".0005")
corners = 0
for name, start, stop, L, planP, J in plans:
    assert F(start) < prev < F(stop)
    prev = F(stop)
    fr = dict(frame, w=(F(start), F(stop)))
    rows = []
    for values in product(*fr.values()):
        g = dict(zip(fr, values))
        nu = g[L]
        q = g["q"]
        P = planP(g)
        f = nu-P
        h = 2*q+f-1
        sig = q-P
        assert 0 < f < F(".1336") and nu+sig < F(2, 3)
        if J:
            rho = g["eta"]
            lam = g["w"]
            row = f, h+lam+rho-sig, 2*h+rho-sig-lam, 3*h-2*nu-2*rho
        else:
            row = f, 2*h-sig, 3*h-2*nu
        rows.append(row)
        corners += 1
    ext = (min(r[0] for r in rows),)+tuple(max(r[i] for r in rows) for i in range(1, len(rows[0])))
    assert ext == tuple(map(F, expected[name]))
    assert ext[0] > 0 and all(x < 0 for x in ext[1:])
    print(name, " ".join(f"{float(x):.6f}" for x in ext))
assert prev > frame["v"][1]/2
print("Vaughan identities in formal prime-log coefficients:", witnesses)
print("coverage corners:", corners)
