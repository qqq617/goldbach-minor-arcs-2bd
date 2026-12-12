"""Exact finite checks for notes 001 and 002. Run with python -B.
No numerical test is used as an asymptotic argument.
"""
from collections import Counter
from fractions import Fraction as Q
from functools import lru_cache
from itertools import product
from math import gcd, isqrt, lcm, prod
from random import Random


@lru_cache(None)
def factors(n):
    assert n > 0
    fs = []
    for p in range(2, isqrt(n) + 1):
        if p * p > n:
            break
        if n % p == 0:
            k = 0
            while n % p == 0:
                n //= p
                k += 1
            fs.append((p, k))
    if n > 1:
        fs.append((n, 1))
    return tuple(fs)


def prime(n):
    return n > 1 and factors(n) == ((n, 1),)


@lru_cache(None)
def divs(n):
    return tuple(prod(t) for t in product(*([p**i for i in range(k+1)]
                                            for p, k in factors(n))))


def mu(n):
    return prod(-1 if k == 1 else 0 for _, k in factors(n))


def bad_part(n, q):
    return prod(p**k for p, k in factors(n) if not q % p)


@lru_cache(None)
def hecke(n, seed):
    """Synthetic normalized Hecke eigenvalues at good primes."""
    result = 1
    for p, k in factors(n):
        x = (seed*p+2*seed+1) % 5 - 2
        a, b = 1, x
        for _ in range(k):
            a, b = b, x*b-a
        result *= a
    return result


def fourier(n, q, seed):
    h = bad_part(n, q)
    # The bad coefficients can vanish at h=1, as for old vectors.
    w = (h*seed+2) % 7-3
    return w * hecke(n//h, seed)


def matrix_mult(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e+b*g, a*f+b*h, c*e+d*g, c*f+d*h)


def spectral_identities(ct):
    for r, s in product(range(1, 20), repeat=2):
        if gcd(r, s) != 1:
            continue
        q = r*s
        d = pow(r, -1, s)
        k = (1-r*d)//s
        W, Wi = (r, -k, q, r*d), (r*d, k, -q, r)
        assert matrix_mult(W, Wi) == (r, 0, 0, r)
        for a, b, t, h in product((-2, 1, 3), (0, 5), (-2, 1), (1, 4)):
            mat = (a, b, q*t, h)
            exact = matrix_mult(matrix_mult(Wi, mat), W)
            claimed = (d*(r*a+q*b)+k*(q*t+s*h),
                       -k*d*a+r*d*d*b-k*k*s*t+k*d*h,
                       q*(-a-s*b+r*t+h), s*k*a-q*d*b-k*q*t+r*d*h)
            assert exact == tuple(r*x for x in claimed)
            assert claimed[2] % q == 0
            ct["cusp conjugations"] += 1
    for q, seed in product((6, 20, 27, 35, 72, 175), (1, 2, 5)):
        for a in range(1, 47):
            if gcd(a, q) != 1:
                continue
            for n in range(1, 85):
                ds = divs(gcd(a, n))
                assert hecke(a, seed)*fourier(n, q, seed) == sum(
                    fourier(a*n//(d*d), q, seed) for d in ds)
                assert fourier(a*n, q, seed) == sum(
                    mu(d)*hecke(a//d, seed)*fourier(n//d, q, seed) for d in ds)
                ct["Hecke relations and inversions"] += 1
                ct["inversions with gcd(a,n)>1"] += len(ds)>1
        for h in (x for x in range(1, 25) if bad_part(x, q) == x):
            Y = 20
            good = [x for x in range(1, Y+1) if gcd(x, q) == 1]
            wt = {x: (x*x+seed) % 3-1 for x in good}
            c = Counter()
            for i, j in product(good, repeat=2):
                for d in divs(gcd(i, j)):
                    c[i*j//(d*d)] += wt[i]*wt[j]
            P = sum(wt[t]*hecke(t, seed) for t in good)
            assert fourier(h, q, seed)*P**2 == sum(
                v*fourier(h*j, q, seed) for j, v in c.items())
            assert all(v*v*j <= Y*Y*len(divs(j))**2 for j, v in c.items())
            ct["Hecke squares with bad part"] += 1


def crt_and_dft(ct):
    A = 102
    for b, b2 in product((29, 31), (37, 41)):
        for l, j, j2 in [(u, 1, 1) for u in (1, 5, 7, 11)] + [
                (1, u, v) for u, v in product((1, 5, 7, 11, 13, 35), repeat=2)]:
            q1, q2 = l*b*j, l*b2*j2
            d, period = gcd(q1, q2), lcm(q1, q2)
            delta = d//l
            for p, p2 in product((5, 7, 11, 13, 19, 23, 43, 47, 53), repeat=2):
                if p == p2 or (p-p2)%d or gcd(p, q1)*gcd(p2, q2) != 1:
                    continue
                u = A*pow(p, -1, q1) % q1
                v = A*pow(p2, -1, q2) % q2
                root = u+q1*((v-u)//d*pow(q1//d, -1, q2//d) % (q2//d))
                assert root % q2 == v
                R, S, f = p2*(j//delta), p*(j2//delta), (p-p2)//d
                phase = Q(A, p*period)+Q(A*f*pow(R*b, -1, S*b2), S*b2)
                assert (phase-Q(root, period)).denominator == 1
                ct["CRT phases"] += 1
                ct["CRT phases with shared l>1"] += l>1
    # Evaluate the finite Fourier inversion in the free variable in
    # Z[X]/(X^C-1). Test every translate against the Ramanujan sum modulo C.
    for r, s, t in product(range(1, 9), range(2, 9), range(1, 5)):
        C = s*t
        if gcd(r, C) != 1:
            continue
        for y in (-5, 2, 7):
            z = A*y*pow(r, -1, C)
            weights = [k*k%5-2 for k in range(C)]
            diff = [0]*C
            for j in range(1, C):
                if gcd(j, C) != 1:
                    continue
                exponent = z*pow(j, -1, C) % C
                diff[exponent] -= C*weights[j]
                for k, coeff in enumerate(weights):
                    for m in range(C):
                        diff[(exponent+m*(j-k))%C] += coeff
            # For composite C the vanishing polynomials are sums of
            # full rational cosets of all possible lengths.
            for j in range(C):
                assert sum(diff[i]*sum(d*mu(C//d) for d in divs(gcd(C, i-j)))
                           for i in range(C)) == 0
            ct["finite Poisson identities"] += 1


def small_differences(ct):
    rng = Random(899)
    for shared in (False, True):
        cases = []
        for p1, p2 in product((11, 13, 17, 19, 23, 29, 31), repeat=2):
            if p1 == p2:
                continue
            for l in ((2, 3, 5, 7) if shared else (1,)):
                if (p1-p2)%l:
                    continue
                for j, j2 in ([(1, 1)] if shared else product((2, 3, 5, 7), repeat=2)):
                    if gcd(p1*j2, p2*j) == 1:
                        f = (p1-p2)//l
                        X = p1*p2*j*j2
                        assert (X//gcd(X, f)) % (p1*p2) == 0
                        cases.append((X, f))
        H = 7
        hs = [i for i in range(-H, H+1) if i]
        for _ in range(1500):
            x1, f1 = rng.choice(cases)
            x2, f2 = rng.choice(cases)
            y = Counter(f1*h1*x2-f2*h2*x1 for h1, h2 in product(hs, repeat=2))
            d1, d2 = x1//gcd(x1, f1), x2//gcd(x2, f2)
            assert y[0]*max(d1, d2) <= 2*H*gcd(d1, d2)
            g = gcd(x1, x2)
            assert max(y.values()) <= 1 + (2*H*abs(f1)*g)//x1
            for K in (1, 37, 503, 1901, 30000):
                count = sum(w for v, w in y.items() if 0 < abs(v) <= K)
                assert count <= 2*H*(1+2*K//(abs(f2)*x1))
                ct["small-frequency interval counts"] += 1
            ct["nonempty diagonals"] += y[0] != 0
            ct["line multiplicities and diagonals"] += 1


def scaled_rows(ct):
    # Deliberately scaled prime cuts which make both signs visible.
    # These are tests of row identities, not a test of the big-O estimates.
    U, z, I, J, X = 11, 3, 13, 19, 340
    assert z**2 < U < 5**2 and J**2 > X
    bset = [b for b in range(41, 160) if prime(b)]
    for A in (17682, 38104, 79100):
        primes = [p for p in range(13, A//12+1) if prime(p) and A%p]
        for a in range(U+1, X+1):
            ps = [p for p, _ in factors(a)]
            if min(ps) <= z or gcd(a, A) != 1:
                continue
            if min(ps) > J:
                assert prime(a)
                ct["surviving prime a"] += 1
                continue
            left = sum(mu(d) for d in divs(a) if d <= U)
            assert left == 1-sum(p<=U for p in ps)
            eligible = [p for p in ps if p<=I] or [p for p in ps if p<=J]
            if any(k > 1 for p,k in factors(a)):
                continue
            marked = Q(0)
            for p in eligible:
                ps0 = [d for d, _ in factors(a//p)]
                den = 1+sum((x<=I if p<=I else I<x<=J) for x in ps0)
                marked += Q(1-int(p<=U)-sum(x<=U for x in ps0), den)
            assert marked == left
            for v in primes:
                n = a*v
                if not 79 < n < A-79:
                    continue
                for b in bset:
                    if (A-n)%b or A%b == 0:
                        continue
                    c = (A-n)//b
                    original = sum(mu(e) for e in divs(c) if e<=U)
                    swapped = sum(mu(e) for e in range(1,U+1)
                                  if gcd(e*b,A)==1 and (A-n)%(b*e)==0)
                    assert left*original == marked*swapped
                    ct["scaled rows"] += 1
                    ct["negative left rows with nonzero right weight"] += int(left<0 and original!=0)
                    ct["positive left rows with nonzero right weight"] += int(left>0 and original!=0)


def budgets(ct):
    for mode in (0,1):
        for n in ((Q(1,32), Q(1,16), Q(64,1000)) if not mode else
                  (Q(64,1000), Q(1,8), Q(127,1000))):
            for f in (Q(0), Q(1,16)):
                for b in (Q(111,256), Q(7,16), Q(49,100), Q(1,2)):
                    p, j = (f, Q(0)) if mode else (Q(0), f)
                    t, E = n+j, 2*b-1
                    H, Z = E+n+p+2*j, 2*t
                    k = H+n-p+Z
                    theta = Q(7,64)
                    assert k == E+4*t and H == E+t+f
                    loss = theta+max(0,Q(1,4)-2*t)
                    hi = 2*b+4*Z+loss+2*(H+Z)-2*(2*b+4*t)
                    lo = hi+2*theta*k-H
                    assert max(hi, lo) <= -Q(29,8000)
                    assert H-2*t <= -Q(3,2000)
                    assert 2*H-b <= -Q(1,20)
                    assert k+2*t+1 == 6*t+2*b
                    ct["rational parameter corners"] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("These checks require enabled assertions")
    counts = Counter()
    for run in (spectral_identities, crt_and_dft, small_differences, scaled_rows, budgets):
        run(counts)
    for name, total in counts.items():
        assert total>0, name
        print(f"{name}: {total}")
