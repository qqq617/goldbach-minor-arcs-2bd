"""Exact checks of (4)-(7) in note 273; no asymptotic claim from sampling."""
from fractions import Fraction as Q
from itertools import combinations, permutations, product
from math import comb, factorial, gcd, prod

from check_254 import mobius, phi, prime_factors


def marker_sum(i, j):
    return sum((-1)**(h+k+1)*(1-k)*comb(i, h)*comb(j, k)
               for h in range(i+1) for k in range(j+1) if h+k)


def test_markers():
    checks = cases = 0
    for i, j in product(range(12), repeat=2):
        assert marker_sum(i, j) == int(i >= 1 or j >= 2)
        checks += 1
    # On a squarefree e verify the actual selected ordered slots and the
    # cofactor sign, not just the coefficients on the count variables.
    big = (29, 31, 37)
    small = (3, 5, 7, 11)
    for i, j in product(range(len(big)+1), range(len(small)+1)):
        for ls in combinations(big, i):
            for ss in combinations(small, j):
                e = 13*prod(ls)*prod(ss)
                total = Q(0)
                for h, k in product(range(i+1), range(j+1)):
                    if not h+k or k == 1:
                        continue
                    for first, second in product(permutations(ls, h), permutations(ss, k)):
                        D = prod(first)*prod(second)
                        d = first[0] if h else prod(second[:2])
                        assert d > 1 and D % d == 0
                        assert (d*101)*103*(e//d) == e*101*103
                        weight = Q((-1)**(h+k+1)*(1-k), factorial(h)*factorial(k))
                        total += weight*(-1)**(h+k)*mobius(e//D)
                assert total == mobius(e)*int(i >= 1 or j >= 2)
                cases += 1
    return checks, cases


def check_conditions(n, q1, q2, q3):
    a, b, c, d = (Q(x, 100000) for x in (n, q1, q2, q3))
    assert b < a and 2*a+c+2*d < 1
    assert 2*(a+d-c) <= 1
    margin = 2-(Q(7, 32)+a+b+5*c+2*d)
    assert margin > 0
    return margin


def test_ranges():
    # The independent upper bound on b is used in the third test.
    worst = [Q(1)]*4
    count = 0
    for b, t1, e in product((47900, 48100), (22900, 23100), (5900, 6100)):
        t2 = b-t1
        if not 24900 <= t2 <= 25100:
            continue
        for n in (25200, 25400, 31300, 31500):
            col = int(n >= 31300)
            margin = check_conditions(n, t2+e*col, t1, e*(1-col))
            worst[col] = min(worst[col], margin)
            count += 1
        for n, d in product((26500, 26700), (1280, 1385)):
            worst[2] = min(worst[2], check_conditions(n, t2+d, t1, e-d))
            count += 1
        for n, d in product((26620, 26800), (1385, 1470)):
            worst[3] = min(worst[3], check_conditions(n, t2+d, t1, e-d))
            count += 1
    assert worst == [Q(1, 4000), Q(1, 4000), Q(1, 20000), Q(1, 10000)]
    for h, k in product(range(6), range(11)):
        if h*1360+k*680 <= 6100:
            assert 2*h+k <= 8 and 5900-h*1470-k*735 >= 20
    assert 5*1280 > 6100 and 5900-4*1470 == 20
    return count, *(str(m) for m in worst)


def test_center():
    labels = repeated = 0
    for b, D, t in product((13, 17), (1, 9, 15, 25, 45, 77), (2, 8, 19)):
        m = b*D
        assert gcd(m, t) == 1
        direct = weighted = Q(0)
        for r in range(5, 82):
            if gcd(r, t) != 1:
                continue
            direct += Q(mobius(r), phi(m*r))
            denominator = prod(p-1+(m % p == 0) for p in prime_factors(r))
            weighted += Q(mobius(r), denominator)
            labels += 1
            repeated += bool(mobius(r) and gcd(r, D) > 1)
        assert direct*phi(m) == weighted
    assert repeated
    return labels, repeated


if __name__ == "__main__":
    print("Count identities and signed ordered selections:", *test_markers())
    print("Corners and worst margins:", *test_ranges())
    print("Center labels, repeated factors:", *test_center())
