"""Finite and numerical checks for 283. Standard library only, no theorem assumed."""
from collections import Counter
from cmath import exp as cexp
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import exp, fsum, gcd, pi

from check_254 import mobius, prime_factors
from check_256 import divisors


def phase(c, n):
    return cexp(2j*pi*(n % c)/c)


def check_difference():
    pairs = short = long = axes = 0
    for s, t in ((17, 23), (23, 17), (19, 31), (31, 19), (29, 37)):
        H = min(s, t)//2
        freq = Counter(h*t-j*s for h, j in product(range(-H, H+1), repeat=2))
        assert max(freq.values()) == 1
        for k in freq:
            if not k:
                continue
            h0 = k*pow(t, -1, s) % s
            h = h0-s if h0 > H else h0
            assert (h*t-k) % s == 0
            j = (h*t-k)//s
            assert abs(j) <= H and abs(h) <= H
            assert (not h or not j) == (gcd(k, s*t) > 1)
            pairs += 1
            for v in divisors(gcd(abs(k), 2**4*3**3*5*7)):
                axes += not (h and j)
                if abs(k)//v <= s:
                    short += 1
                else:
                    long += 1
                if not h:
                    assert j % v == 0
                if not j:
                    assert h % v == 0
    assert short and long and axes
    return pairs, short, long, axes


def check_cusp():
    count = epochs = 0
    for s, t, v in product((7, 11, 13, 17, 23), (5, 7, 11, 19), (1, 2, 3, 4, 9, 15)):
        if s == t or gcd(v, s*t) != 1:
            continue
        q = s*t
        base = None
        for r in range(1-s, s):
            if not r:
                continue
            x = (r*v*pow(t, -1, s)) % s
            d = pow(x*t, -1, s)
            b = (x*d*t-1)//s
            assert x*d*t-b*s == 1 and d == pow(r*v, -1, s)
            if base is None:
                base = x, d, b
            x0, d0, b0 = base
            mat = x*t*d0-b*s, -x*b0+b*x0, q*(d0-d), -s*b0+d*x0*t
            assert mat[0]*mat[3]-mat[1]*mat[2] == 1 and mat[2] % q == 0
            count += 1
            for y in (Q(1, 3), Q(5, 17), Q(77, 109)):
                yprime = 1/(s*q*y)
                # Numerator / denominator on the vertical line in (9).
                real_num = -Q(x*t*d, s)+b
                imag_num = x*t*yprime
                assert real_num == -y*q*yprime
                assert imag_num == Q(x, s)*q*yprime
                epochs += 1
    return count, epochs


def check_divisor_count():
    pairs = represented = exact = 0
    primes = (17, 19, 23, 29, 31, 37, 41, 43, 47)
    modes = [r for r in range(-7, 8) if r]
    for r, t, v in product(modes, modes, (1, 2, 5, 6, 12, 21)):
        if r == t:
            continue
        for ell in range(-9, 10):
            if not ell:
                continue
            integer = ell*v*r*t-(t-r)
            if not integer:
                assert (abs(r) <= 2 or abs(t) <= 2) and abs(ell*v) <= 2
                exact += 1
            prime_set = {p for p in primes
                         if (pow(v*r, -1, p)-pow(v*t, -1, p)-ell) % p == 0}
            assert prime_set == (set(primes).intersection(prime_factors(abs(integer)))
                                 if integer else set(primes))
            represented += len(prime_set)
            pairs += 1
    assert 0 < exact < represented
    return pairs, represented, exact


@cache
def synthetic_hecke(n):
    # Arbitrary local parameters.  Only the Hecke recurrence is tested here.
    val = 1
    for p in prime_factors(n):
        a = p % 7-3
        b, c = 0, 1
        while n % p == 0:
            b, c = c, a*c-b
            n //= p
        val *= c
    return val


def hecke_products():
    pairs = reused = 0
    for q in (5*7, 7*11, 11*17):
        for scale in divisors(q):
            def rho(n):
                return synthetic_hecke(n//scale) if n % scale == 0 else 0
            for b, k in product(range(1, 48), range(1, 65)):
                if gcd(b, q) > 1:
                    continue
                ds = divisors(gcd(b, k))
                assert rho(b*k) == sum(mobius(d)*synthetic_hecke(b//d)*rho(k//d)
                                       for d in ds)
                assert synthetic_hecke(b)*rho(k) == sum(rho(b*k//(d*d)) for d in ds)
                pairs += 1
                reused += len(ds) > 1 and scale > 1 and bool(rho(k))
    return pairs, reused


def delta_coefficients(N):
    # q*d/dq log(Delta)=E2 for Delta=q prod(1-q^m)^24.
    a = [0, 1]
    sigma = [0]+[sum(divisors(n)) for n in range(1, N)]
    for n in range(2, N+1):
        z = -24*sum(sigma[j]*a[n-j] for j in range(1, n))
        assert z % (n-1) == 0
        a.append(z//(n-1))
    assert a[1:7] == [1, -24, 252, -1472, 4830, -6048]
    return tuple(a)


TAU = delta_coefficients(1500)


@cache
def old_coeffs(D, y):
    # Fourier series of D^6 Delta(Dz) with y=Im z.
    return tuple((D*n, D**6*a*exp(-2*pi*D*n*y))
                 for n, a in enumerate(TAU) if n and D*n*y < 58)


@cache
def old_eval(D, y, numerator, denominator):
    vals = [a*phase(denominator, numerator*m) for m, a in old_coeffs(D, y)]
    return complex(fsum(a.real for a in vals), fsum(a.imag for a in vals))


def close(a, b, scale=1.0):
    err = abs(a-b)/max(scale, abs(a), abs(b))
    assert err < 2e-9, (a, b, scale, err)
    return err

def actual_cusp_forms():
    # Non-primitive oldforms at each squarefree level ss'.  First compare
    # individual twists.  Then Poisson and the change of cusp together, with
    # a Gaussian h-weight and exponentially decaying n-weight.  No Kloosterman
    # or Voronoi bound is inferred from these finite numerical identities.
    twists = fricke = combined = 0
    worst = 0.0
    for (s, t), y, v in product(((5, 7), (7, 5), (5, 11), (7, 11)),
                                (0.105, 0.147, 0.212), (-3, -1, 1, 2, 3)):
        q = s*t
        yy = 1/(s*q*y)
        factor = (s*q*y*y)**-6
        for D in divisors(q):
            Dt = D*t//gcd(D, t)**2
            conj = {}
            for r in range(s):
                x = r*v*pow(t, -1, s) % s
                direct = old_eval(D, y, x, s)
                if r:
                    dual = factor*old_eval(Dt, yy, -pow(r*v, -1, s), s)
                    twists += 1
                else:
                    dual = (q*y*y)**-6*old_eval(q//D, 1/(q*y), 0, 1)
                    fricke += 1
                worst = max(worst, close(direct, dual))
                conj[r] = dual
            for H in (1.45, 2.7, 4.2):
                by_h = [sum(exp(-pi*(h/H)**2) for h in range(-48, 49)
                            if (h*t-v*i) % s == 0) for i in range(s)]
                direct = fsum(a*by_h[m % s] for m, a in old_coeffs(D, y))
                dual = H/s*sum(exp(-pi*(r*H/s)**2)*conj[r % s]
                               for r in range(-65, 66))
                worst = max(worst, close(direct, dual))
                combined += 1
    return twists, fricke, combined, worst


def scales():
    count = 0
    for s, h, k, v in product(range(230, 269, 3), range(112, 139, 3),
                              range(0, 411, 4), (0, 1, 4, 11, 50, 101, 105, 149)):
        if k > s+h or k < v:
            continue
        y = k-v
        if y <= s:
            assert y+s <= 2*s
            continue
        u, r = 3*s-y, s-h
        assert s+r <= u <= 2*s
        assert r+s-u == k-v-(h+s)
        for t in (0, u//2, u):
            assert u-t <= 2*s-t
            assert h-s+y-Q(3*s, 2)+Q(t+r, 2) <= h+Q(k-s-h, 2)
            assert h-s+y-Q(3*s, 2)+r <= h+Q(k-s-h, 2)
            count += 1
    return count


if __name__ == "__main__":
    print("frequency pairs, short, long, axes", check_difference())
    print("cusps, vertical points", check_cusp())
    print("inverse pairs, divisible, exact", check_divisor_count())
    print("Hecke products, nonprimitive overlaps", hecke_products())
    print("oldforms, Fricke, combined, normalized error", actual_cusp_forms())
    print("dual scales", scales())
