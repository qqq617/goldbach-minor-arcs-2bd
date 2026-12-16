"""Finite/scale checks for the near-N weighted shifted-character Gram."""
from collections import Counter
from fractions import Fraction as F
from itertools import product
from math import gcd


def residue_log(u):
    for g in range(2, u):
        powers = [pow(g, t, u) for t in range(u - 1)]
        if len(set(powers)) == u - 1:
            return {x: j for j, x in enumerate(powers)}
    raise AssertionError(u)


def centered(x, p):
    return (x + p // 2) % p - p // 2


def character_kernel():
    checked = seen_eq = seen_shared = seen_other = nonunits = 0
    qlist = [a * b * c for a, b, c in product((17, 19), (23, 29), (31, 37))]
    for u, p in product((7, 11, 13), (41, 43)):
        lg = residue_log(u)
        for q, qq in product(qlist, repeat=2):
            overlap = gcd(q, qq) > 1 and q != qq
            for d, r, rp in product(range(-u, u + 1), range(1, 4), range(1, 4)):
                d1, d2 = d + r * p, d + rp * p
                if (d1 * d2) % u == 0:
                    # The character instead of its phase is zero.
                    nonunits += 1
                    continue
                exponent = (lg[q * pow(d1, -1, u) % u] -
                            lg[qq * pow(d2, -1, u) % u]) % (u - 1)
                # The exact multiset of exponents in the full character sum.
                # Nonzero exponents cover a nontrivial roots-of-unity subgroup
                # uniformly, whose sum is zero. Exponent zero gives sum u-1.
                coefs = Counter(k * exponent % (u - 1) for k in range(u - 1))
                assert len(set(coefs.values())) == 1
                n = (u - 1) // gcd(u - 1, exponent)
                assert set(coefs) == set(range(0, u - 1, (u - 1) // n))
                exact_nonprincipal = F(int(n == 1)) - F(1, u - 1)
                lock = (q * d2 - qq * d1) % u == 0
                assert exact_nonprincipal == F(int(lock)) - F(1, u - 1)
                if q != qq and gcd(q, d1) == gcd(qq, d2) == 1:
                    assert q * d2 != qq * d1
                if q % u == qq % u:
                    assert lock == (r == rp)
                    seen_eq += q == qq
                    seen_shared += overlap
                else:
                    target = -p * (q * rp - qq * r) * pow(q - qq, -1, u) % u
                    assert lock == (d % u == target)
                    seen_other += 1
                checked += 1
    assert min(seen_eq, seen_shared, seen_other, nonunits) > 0
    print("exact finite character centers:", checked, "unit cases,", nonunits, "nonunit cases")


def shifted_caps():
    checks = 0
    for right, first in ((17, 41), (19, 43), (23, 41), (29, 43)):
        for d, a, maxshift, window in product(
            range(1, right), range(right), (3, right, right * 2 + 2), (1, 2, 3)
        ):
            v = centered(a * pow(d, -1, right), right)
            ratios = []
            for delta in range(-maxshift + 1, maxshift):
                vv = centered((a + delta * first) * pow(d, -1, right), right)
                if abs(v) <= window and abs(vv) <= window:
                    diff = centered(delta * first * pow(d, -1, right), right)
                    assert abs(diff) <= 2 * window
                    ratios.append(delta)
            assert len(ratios) <= ((2 * maxshift - 1) // right + 1) * (4 * window + 1)
            checks += 1
    print("shared vertical slope windows:", checks)


def shifted_d_caps():
    checks = 0
    for right, first in ((17, 41), (19, 43), (23, 41), (29, 43)):
        for d1, a1, dr, bound, window in product(
            range(1, right), range(right), (-2,-1,0,1,2), (5, right+3), (1,2,3)
        ):
            d2 = d1 + dr * first
            if d2 % right == 0:
                continue
            inv = pow(d2, -1, right)
            hits = sum(abs(centered((a1+ds*first)*inv, right)) <= window
                       for ds in range(-bound+1, bound))
            assert hits <= ((2*bound-1)//right+1)*(2*window+1)
            checks += 1
    print("changed-denominator caps:", checks)


def exponents():
    corners = product(
        map(F, (".28995", ".29005")),
        map(F, (".29989", ".300185")),
        map(F, (".5624", ".5625")),
        map(F, (".2895", ".29010")),
    )
    maxes = {}
    for z, sig, ps, g in corners:
        p = ps - sig
        h = z + sig + ps - 1
        v = sig - h
        v0 = v + F(".0027")
        d = h + 2 * sig - g
        a = 3 * sig - g
        U = d + a
        mu = F(".0108")
        assert d - mu - sig > 0 and a - mu - sig > 0
        assert d - sig < z and sig > g and sig > z
        assert a - mu > sig and v0 < sig
        E = {"same": p / 2 + U - 4 * sig + (v + v0 - d) / 2}
        for j in (1, 2):
            E[f"overlap{j}-lock"] = (p-z)/2 + U - 4*sig + (4-j)*v/2 + (v0-d)/2
            E[f"overlap{j}-principal"] = p/2-z + U - 4*sig + (4-j)*v/2
            E[f"unrestricted-overlap{j}"] = (p-z)/2 + U - 4*sig + (4-j)*v/2 + (v0-sig)/2
        for key, val in E.items():
            maxes[key] = max(maxes.get(key, -10), val)
            if key != "unrestricted-overlap1":
                assert val < F("-.006")
    exact = {
        "same": "-.077875",
        "overlap1-lock": "-.0752",
        "overlap1-principal": "-.0636475",
        "overlap2-lock": "-.149025",
        "overlap2-principal": "-.1374225",
        "unrestricted-overlap1": ".00641",
        "unrestricted-overlap2": "-.067415",
    }
    assert maxes == {key: F(value) for key, value in exact.items()}
    print("worst exponents:", ", ".join(f"{k}={v}" for k, v in exact.items()))


if __name__ == "__main__":
    character_kernel()
    shifted_caps()
    shifted_d_caps()
    exponents()

