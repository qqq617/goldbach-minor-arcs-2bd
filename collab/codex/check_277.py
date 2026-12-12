"""Exact congruences, finite Fourier completion and endpoint checks in note 277."""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd
from cmath import exp, pi

from check_254 import mobius, phi, prime_factors, units
from check_256 import divisors


@lru_cache(None)
def unity(mod, k):
    return exp(2j*pi*(k % mod)/mod)


def at(mod, num):
    return unity(mod, num % mod)


def complete_period():
    # Some q contain one prime from the left.  The centre uses only units.
    A = 30
    us = [s*d for s, d in product((7, 11), (13, 17, 19))]
    pairs = nonunits = 0
    for q in range(2, 257):
        if gcd(q, A) != 1:
            continue
        residues = [j for j in range(q) if gcd(j, q) == 1]
        counts = Counter(u % q for u in us if gcd(u, q) == 1)
        centre = Q(sum(counts.values()), len(residues))
        nonunits += sum(gcd(u, q) != 1 for u in us)
        lhs = sum((sum(m*u % q == A % q for u in us)
                   - (centre if gcd(m, q) == 1 else 0))**2 for m in range(q))
        rhs = sum((counts[j]-centre)**2 for j in residues)
        assert lhs == rhs
        pairs += q
    assert nonunits
    return pairs, nonunits


def reciprocity():
    count = both = exceptional = mixed = 0
    for A, c, u in product((6, 30, 42, 70), range(5, 115), range(4, 110)):
        if gcd(c, u) != 1 or gcd(A, c*u) != 1:
            continue
        for q in divisors(abs(c-u)):
            if q < 2:
                continue
            f = (c-u)//q
            g = abs(f)
            while gcd(g, A) != 1:
                g //= gcd(g, A)
            delta = abs(f)//g
            assert sum(mobius(t) for t in divisors(gcd(q, A))) == int(gcd(q, A) == 1)
            for t in divisors(A):
                assert (q % t == 0) == ((c-u) % (delta*t) == 0 and (c-u) % g == 0)
            for ah in (1, -A, 3*A):
                val = Q(ah*pow(c, -1, q), q)
                real = Q(ah, c*q)
                assert (val-real-Q(ah*f*pow(u, -1, c), c)).denominator == 1
                assert (val-real+Q(ah*pow(q, -1, c), c)).denominator == 1
                count += 1
            both += f < 0
            exceptional += delta > 1 and g > 1
            mixed += gcd(q, A) > 1
    assert 0 < both < count and exceptional and mixed
    return count, both, exceptional, mixed


@lru_cache(None)
def fourier(mod):
    weights = [((5*d+7)**2 % 23)-10+1j*(d % 4) for d in range(mod)]
    hats = [sum(w*at(mod, -j*d) for d, w in enumerate(weights)) for j in range(mod)]
    return weights, hats


def completion(c, g, b, z, k, A):
    # d = c*b mod g.  Do not replace g*c by c or omit the external phase.
    assert gcd(c, g*z) == 1
    mod = g*c
    weights, hats = fourier(mod)
    direct = sum(weights[d]*at(c, A*g*k*pow(z*d, -1, c))
                 for d in range(mod) if (d-c*b) % g == 0 and gcd(c, d) == 1)
    units = [(y, pow(y*z, -1, c)) for y in range(c) if gcd(c, y) == 1]
    kvals = [sum(at(c, A*k*inv+j*y) for y, inv in units) for j in range(c)]
    completed = sum(hats[j]*at(g, j*b)*kvals[j % c] for j in range(mod))/mod
    assert abs(completed-direct) < 2e-9, (c, g, b, z, k, A, completed, direct)


def second_square():
    samples = lines = diag = squares = 0
    ss = (11, 13, 17, 19)
    hs = [i for i in range(-5, 6) if i]
    for g, s, t in product(range(1, 10), ss, ss):
        if (s-t) % g:
            continue
        freq = Counter(h*t-j*s for h, j in product(hs, hs))
        assert freq[0] == len(hs)*int(s == t)
        assert max(freq.values()) <= (len(hs) if s == t else 1)
        diag += freq[0]
        lines += sum(freq.values())
        for c in range(2, 20):
            if gcd(c, g*s*t) > 1:
                continue
            b = pow(s, -1, g)
            for d in range(g):
                assert ((d*s-c) % g == 0 and (d*t-c) % g == 0) == ((d-b*c) % g == 0)
            for k in (2*t+s, t-s, -s-3*t):
                completion(c, g, b, s*t, k, 42)
                samples += 1
                squares += s == t
    assert samples > squares > 0
    return samples, squares, lines, diag


def signed_rows_and_variance():
    # Small integer models, not a sample from the asymptotic exponent windows.
    # All positive and negative e contributions are put back before comparison.
    shifts = (2**16, 2**11*3**4, 2**11*3*5**2)
    us = [s*d for s, d in product((7, 11, 13), (17, 19, 23))]
    ms = range(1, 146)
    es, bs = range(3, 16), range(11, 28)
    positive = negative = shared = 0
    moduli = off = excluded = delta_t = 0
    for A in shifts:
        assert max(ms)*max(us) < A and all(gcd(u, A) == 1 for u in us)
        gamma = {b: 1+(b*b % 5) for b in bs if gcd(b, A) == 1}
        outer = {m: 1+(m % 3) for m in ms if gcd(m, A) == 1}
        direct = 0
        product_centre = Q()
        for m, u, b in product(outer, us, gamma):
            n = m*u
            coeff = outer[m]*gamma[b]
            if (A-n) % b == 0:
                c = (A-n)//b
                for e in divisors(c):
                    if e not in es:
                        continue
                    direct += coeff*mobius(e)
                    positive += mobius(e) > 0
                    negative += mobius(e) < 0
                    shared += gcd(b, e) > 1 and mobius(e) != 0
            if gcd(n, b) == 1:
                for e in es:
                    if gcd(e, A*n) == 1:
                        den = phi(b)
                        for p in prime_factors(e):
                            den *= p-1+int(b % p == 0)
                        product_centre += Q(coeff*mobius(e), den)

        qweights = Counter()
        for b, e in product(gamma, es):
            if gcd(b*e, A) == 1:
                qweights[b*e] += gamma[b]*mobius(e)
        discrepancy = centre = Q()
        for q, w in qweights.items():
            mean = Q(sum(gcd(u, q) == 1 for u in us), phi(q))
            for m, coeff in outer.items():
                row = sum((m*u-A) % q == 0 for u in us)
                projected = mean if gcd(m, q) == 1 else 0
                discrepancy += w*coeff*(row-projected)
                centre += w*coeff*projected
        assert direct == discrepancy+centre and centre == product_centre
        assert discrepancy and centre, (A, direct, discrepancy, centre)

        # Exact finite Fourier inversion for the whole expression (3).
        # The sum over h=1,...,q-1 of e(h*x) with q*x integral is
        # q*1_{x integral} - 1.  Thus no floating-point tolerance is needed.
        weights = {m: 1+(m**3 % 13) for m in ms}
        mass = sum(weights.values())
        for q in range(min(es)*min(bs), max(es)*max(bs)+1):
            assert max(us)-min(us) < 7*q
            valid = gcd(q, A) == 1
            unit_us = [u for u in us if gcd(u, q) == 1]
            mean = Q(len(unit_us), phi(q))
            counts = Counter(u % q for u in unit_us)
            direct_v = sum(w*(sum((m*u-A) % q == 0 for u in us)
                              -mean*int(gcd(m, q) == 1))**2
                           for m, w in weights.items()) if valid else Q()
            rebuilt = Q()
            if valid:
                rebuilt = Q(mass, q)*sum((counts[j]-mean)**2 for j in units(q))
                unit_residual = sum(w for m, w in weights.items() if gcd(m, q) == 1)
                unit_residual -= Q(mass*phi(q), q)
                rebuilt += mean**2*unit_residual
                for c in unit_us:
                    reciprocal = Q(A, c*q)-Q(A*pow(q, -1, c), c)
                    assert (q*reciprocal).denominator == 1
                    residual = sum(w for m, w in weights.items()
                                   if (reciprocal-Q(m, q)).denominator == 1)-Q(mass, q)
                    rebuilt += (1-2*mean)*residual  # diagonal plus both mixed terms
            for c, u in product(us, us):
                if c == u or (c-u) % q or gcd(c, u) != 1:
                    continue
                f = (c-u)//q
                g = abs(f)
                while gcd(g, A) != 1:
                    g //= gcd(g, A)
                delta = abs(f)//g
                reciprocal = Q(A, c*q)+Q(A*f*pow(u, -1, c), c)
                assert (q*reciprocal).denominator == 1
                residual = sum(w for m, w in weights.items()
                               if (reciprocal-Q(m, q)).denominator == 1)-Q(mass, q)
                for t in divisors(A):
                    if (c-u) % (delta*t) or (c-u) % g:
                        continue
                    rebuilt += mobius(t)*residual
                    delta_t += delta > 1 and t > 1 and mobius(t) != 0
                off += 1
                excluded += not valid
            assert direct_v == rebuilt, (A, q, direct_v, rebuilt)
            moduli += 1
    stats = (positive, negative, shared, moduli, off, excluded, delta_t)
    assert all(stats), stats
    return stats


def scales():
    count = 0
    worst = [Q(-1)]*4
    for ss, dd, mm, qq in product((199, 201), (394, 396), (403, 407), (537, 543)):
        s, d, m, q = (Q(x, 1000) for x in (ss, dd, mm, qq))
        f, h = s+d-q, q-m
        assert Q(50, 1000) <= f <= Q(60, 1000)
        assert Q(130, 1000) <= h <= Q(140, 1000)
        for g in (0, f):
            assert h < s and g+h/2 < s and Q(1, 10000)+h < s
            assert Q(7, 32)*(h+s)-h < -Q(55, 1000)
            assert f+h-s == d-m
            n = d+s
            target = 2*d+3*s-g
            assert g+n+d+target == 4*n
            raw = 2*s+(n-g)+(g+s)/2+h-target
            assert raw == h+(g+s)/2-d
            mixed = h+n/2-q
            diag = g+h-s
            spectral = Q(7, 64)*(1+f-g)+raw
            low = 2*h-n
            values = [mixed, diag, spectral, low]
            worst = list(map(max, worst, values))
            count += 1
    assert worst[0] <= -Q(1045, 10000)
    assert worst[1] == -Q(7, 1000)
    assert worst[2] <= -Q(14125, 1000000)
    assert worst[3] <= -Q(313, 1000)
    return count, *(str(w) for w in worst)


if __name__ == "__main__":
    print("complete periods", complete_period())
    print("reciprocity", reciprocity())
    print("Fourier completions", second_square())
    print("signed rows and variance", signed_rows_and_variance())
    print("endpoint bounds", scales())
