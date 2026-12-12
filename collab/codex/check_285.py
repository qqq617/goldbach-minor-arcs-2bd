"""Note 285. Check the oldform expansion, both inversions, and length normalization."""
from collections import Counter
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import gcd, prod

from check_254 import mobius, prime_factors
from check_256 import divisors


def vp(n, p):
    a = 0
    while n % p == 0:
        n //= p
        a += 1
    return a


@cache
def power(t, eps, a):
    if a < 0:
        return 0
    if a == 0:
        return 1
    return t*power(t, eps, a-1)-eps*power(t, eps, a-2)


def local():
    checks = 0
    for t, eps, a, x, y in product((-2, 0, 1, 3), (0, 1), range(7), range(11), range(11)):
        if a:
            terms = [(i, a-i, 1) for i in range(a+1)]
            terms += [(i, a+1-i, -t) for i in range(1, a+1)]
            terms += [(i, a+2-i, eps) for i in range(2, a+1)]
        else:
            terms = [(0, 0, 1), (1, 1, -eps)]
        predicted = sum(c*power(t, eps, x-i)*power(t, eps, y-j) for i, j, c in terms)
        assert predicted == power(t, eps, x+y-a)
        checks += 1
    return checks


@cache
def lam(C, n):
    # Integral test parameters, using distinct good- and bad-prime recurrences.
    return prod(power(p % 5-2, int(C % p != 0), vp(n, p)) for p in prime_factors(n))


@cache
def choices(C, D):
    terms = [(1, 1, 1, 1)]
    for p in prime_factors(D):
        a = vp(D, p)
        new = []
        for j, m, k, h in terms:
            new += [(j*p**i, m*p**(a-i), k, h) for i in range(a+1)]
            new += [(j*p**i, m*p**(a+1-i), k*p, h) for i in range(1, a+1)]
            if C % p:
                new += [(j*p**i, m*p**(a+2-i), k, h*p) for i in range(2, a+1)]
        terms = new
    for j, m, k, h in terms:
        assert D % j == D % m == j % k == m % k == 0
        assert j*m == D*k*h*h and gcd(k, h) == 1
    return terms


def shifted():
    count = nonzero = bad = high = 0
    for C, D in product((1, 4, 5, 9, 12, 25, 45), (1, 2, 4, 6, 8, 12, 25, 36, 60)):
        terms = choices(C, D)
        for j, m in product(range(1, 38), range(1, 38)):
            # Record the actual argument of the twist rather than using its norm.
            l = Counter()
            if j*m % D == 0:
                l[m] = lam(C, j*m//D)
            h = Counter()
            for b1, b2, k, k2 in terms:
                if j % b1 or m % b2:
                    continue
                for a in divisors(gcd(j//b1, m//b2)):
                    if gcd(a, C*D) != 1:
                        continue
                    x, y = j//(b1*a), m//(b2*a)
                    h[b2*a*y] += mobius(k)*lam(C, k)*mobius(a)*lam(C, x)*lam(C, y)
                    high += k2 > 1
            assert all(l[i] == h[i] for i in l.keys() | h.keys())
            count += 1
            nonzero += l[m] != 0
            bad += l[m] != 0 and gcd(C, D) > 1
    assert high and bad
    return count, nonzero, bad, high


def ratios():
    models = twists = 0
    for s, U, R in product((7, 11, 23, 41), (1, 3, 7, 11), (1, 3, 5)):
        pairs = [(a, r) for a in range(U, 2*U) if a % s
                 for r in range(-R, R+1) if r % s]
        left = Counter((a*pow(r, -1, s)) % s for a, r in pairs)
        right = Counter((r*pow(a, -1, s)) % s for a, r in pairs)
        direct = sum((a*t-b*r) % s == 0 for (a, r), (b, t) in product(pairs, repeat=2))
        assert direct == sum(n*n for n in left.values()) == sum(n*n for n in right.values())
        assert direct <= len(pairs)*(1+4*U*R//s)*max(len(divisors(i)) for i in range(1, 2*U*R+1))
        models += 1
        for C, (a, r), b in product((1, 3, s, 5*s), pairs, (1, 2, 3)):
            w = 5
            x = w*b*a*pow(r, -1, s)
            W = C//gcd(s, C)
            assert (pow(x*W, -1, s)-pow(w*b*W, -1, s)*r*pow(a, -1, s)) % s == 0
            twists += 1
    return models, twists


def scales():
    checks = 0
    for s, l, V, U in product((13, 19, 23), (1, 4, 12, 15), (1, 2, 9), (1, 2, 4)):
        X, Y = s, s*s
        P = s*l
        omega = Q(V*V*s*s*l, X*Y)
        for C in divisors(P):
            kappa = 1 if C % s == 0 else s
            D0 = P//C
            for D in divisors(D0):
                for b1, b2, k, k2 in choices(C, D):
                    B = b1*b2
                    I, T = Q(X, b1*U), Q(Y, b2*U)
                    assert I*T/(C*V*V) == s*D0/(omega*B*U**2)
                    I1, T1 = C*V*V/I, C*V*V/T
                    if b2 % s:
                        T1 *= s*kappa
                        Dstar = D0//kappa
                        assert I1*T1/(C*V*V) == omega*B*U*U/Dstar
                        assert s/T1 == Dstar*s/(X*b2*U*omega)
                        assert Dstar % k == 0
                    else:
                        assert D0 % s == 0
                        assert I1*T1/(C*V*V) == omega*B*U*U/(s*D0)
                    checks += 1
    return checks


if __name__ == "__main__":
    print("local coefficients", local())
    print("global, nonzero, bad prime, k2>1", shifted())
    print("ratio collisions, dual twists", ratios())
    print("direct and dual lengths", scales())
