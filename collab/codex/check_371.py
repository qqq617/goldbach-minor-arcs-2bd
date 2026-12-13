"""Finite and numerical cross-checks for 371 (1a)–(1h). Requires mpmath 1.3.0."""
from fractions import Fraction
from math import gcd
from mpmath import mp


def spacing():
    """Use exact circle gaps, including the gap through 0, and inverse classes."""
    total = 0
    for q in (1, 2, 3, 4, 6, 9, 12, 15, 25, 30):
        for shift in range(5):
            C = q << shift
            fractions = []
            for c in range(C, 2*C, q):
                units = {d for d in range(c) if gcd(d, c) == 1}
                assert {pow(d, -1, c) for d in units} == units
                fractions.extend(Fraction(d, c) for d in units)
            fractions.sort()
            gaps = [y-x for x, y in zip(fractions, fractions[1:] + [fractions[0]+1])]
            assert min(gaps) >= Fraction(q, 4*C*C)
            total += len(fractions)
    return total


def integral(B, x, shift, r):
    """Real part on a half line, using conjugacy under z -> -conj(z)."""
    def kernel(t):
        z = t-shift*1j
        nu = 2j*z
        j = mp.besselj(nu, x)
        if r:
            j = nu*j - x*mp.besselj(nu+1, x)
        return 2*mp.re(2j*z*mp.exp(-(z/B)**2)*j/mp.cosh(mp.pi*z))
    nodes = [0, mp.mpf("0.5"), 1, 2, 4] + list(range(6, 9*B+1, 2))
    return mp.quadgl(kernel, nodes, maxdegree=7)


def residue():
    """Check the two line integrals directly, without expanding either in residues."""
    mp.dps = 38
    worst = mp.zero
    count = 0
    for B, scale in ((2, "0.125"), (2, "1.0"), (4, "0.5")):
        x = mp.mpf(scale)
        b2 = mp.exp(mp.one/(4*B*B))/mp.pi
        for r in (0, 1):
            original = integral(B, x, 0, r)
            moved = integral(B, x, mp.mpf("0.75"), r)
            j = mp.besselj(1, x)
            if r:
                j -= x*mp.besselj(2, x)
            weight_two = -2*mp.pi*b2*j
            assert abs(weight_two) > mp.mpf("0.01")
            error = abs(original + weight_two - moved)
            worst = max(worst, error)
            assert error < mp.mpf("1e-24"), (B, scale, r, error)
            count += 1
    return count, mp.nstr(worst, 6)


if __name__ == "__main__":
    print("fractions", spacing(), flush=True)
    print("contour comparisons, largest absolute difference", residue())
