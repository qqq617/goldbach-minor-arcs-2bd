"""Exact finite checks of note 296. No floating point or spectral software."""
from fractions import Fraction as F
from itertools import product
from math import gcd
from pathlib import Path
from major_bridge import verify


def run_lean(number, *modules):
    src = {name: Path(__file__).with_name(name + ".lean").read_text(encoding="utf8")
           for name in modules}
    order = verify.ordered(src, [modules[-1]])
    cmd, env = verify.environment()
    verify.BUILD.mkdir(parents=True, exist_ok=True)
    checked = verify.compile_module("Window" + str(number), verify.bundle(src, order),
                                    order, src, cmd, env)
    for name in verify.DECL.findall(src[modules[-1]]):
        print(name, checked[verify.LOCAL + name])


def signed_reciprocity():
    count = [0, 0, 0]
    for u, v, e1, e2, w, d in product(
            (11, 13, 17), (11, 19), (1, 2, 3, 5, 6, 10), (1, 2, 3, 5, 6, 10),
            (5, 7, 19, 23), (1, 2, 3, 5, 11)):
        g = gcd(e1, e2)
        a, b = e1 // g, e2 // g
        r, s = g*a*b, u*v
        if gcd(r*w, s*d) != 1:
            continue
        for h1, h2 in product((-3, -1, 1, 4), (-3, -2, 1, 5)):
            k = h1*v*b - h2*u*a
            old = (F(h1*pow(e1*w, -1, u*d), u*d)
                   - F(h2*pow(e2*w, -1, v*d), v*d))
            new = F(k*pow(r*w, -1, s*d), s*d)
            reciprocal = F(k, r*w*s*d) - F(k*pow(s*d, -1, r*w), r*w)
            assert (new-old).denominator == (new-reciprocal).denominator == 1
            assert (k == 0) == (h1*v*e2 == h2*u*e1)
            count[0] += 1
            count[1] += (g > 1)
            count[2] += (u == v)
    assert min(count)
    print("signed reciprocity, g>1, u=v:", count)


def reduced_twist():
    count = [0, 0, 0, 0]
    for t1, t2, extra in product((2, 6, 10, 15, 30, 42), (5, 7, 11, 13, 35), (1, 17)):
        if gcd(t1, t2) != 1:
            continue
        q = t1*t2*extra
        for ell in range(-t1, t1+1):
            g = gcd(ell, t1)
            p, w = t1//g, q//(t1//g)
            for v in (1, 19, 23):
                x = (ell//g)*v*pow(t2, -1, t1)
                d = pow(x*w, -1, p)
                b = (x*w*d-1)//p
                assert x*w*d-b*p == 1
                assert (F(x, p)-F(ell*v*pow(t2, -1, t1), t1)).denominator == 1
                assert p*p*w == p*q and gcd(w, p) == 1
                # On the vertical line, the imaginary coordinate is multiplied as in 283 (3).
                for y in (F(1, 3), F(9, 5)):
                    z = 1/(p*p*w*y)
                    assert x*w*(-F(d, p))+b == -F(1, p)
                    assert p*w*z*y == F(1, p)
                    assert (p*w*(-F(d, p))+d*w) == 0
                count[0] += 1
                count[1] += (1 < p < t1)
                count[2] += (p in (6, 10, 15, 30, 42))
                count[3] += (ell != 0 and p == 1)
    assert min(count)
    print("cusp identities, reduced, composite, nonzero trivial denominator:", count)


def power_check():
    n = 0
    t2 = F(7, 32)
    for S in range(1, 11):
        for H, P, B, X in product(range(S+1), range(S+1), range(5), range(21)):
            # Capital letters in this check denote exponents. The dual ratio is A^(-X).
            a = min(max(-X, H-S-B), -X+P-H)
            assert t2*X+a <= 0
            assert t2*X-X+a+P-S <= 0
            n += 1
    print("dual exponents:", n)


if __name__ == "__main__":
    signed_reciprocity()
    reduced_twist()
    power_check()
    run_lean(296, "ShortDualColumn")
