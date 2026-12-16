"""Finite checks for the whole signed-g smooth direction cut."""
from fractions import Fraction as F
from itertools import product
from math import gcd


def test_orientation():
    count = 0
    for J, y in product(range(-31, 32), repeat=2):
        if not J or not y:
            continue
        g = gcd(J, y) * (1 if y > 0 else -1)
        a, d = J // g, y // g
        assert d > 0 and gcd(a, d) == 1 and (g*a, g*d) == (J, y)
        for p in (37, 41, 43, 47):
            assert J * pow(y, -1, p) % p == a * pow(d, -1, p) % p
        count += 1
    return count


def test_gap():
    A, D = 59, 37*41*43*47
    good = axes = 0
    for u, ell, d in product(range(5, 31), range(-7, 8), range(1, 35)):
        if gcd(ell*D*A, u) != 1:
            continue
        theta = A*d*pow(ell*D, -1, u) % u
        if d % u == 0:
            assert theta == 0
            axes += 1
        else:
            assert theta
            for a, b in product(range(-8, 9, 4), repeat=2):
                eta = F(a, 64*u) + F(b, 64*u)
                assert abs(eta) <= F(1, 4*u)
                assert (F(theta, u) + eta).denominator != 1
            good += 1
    return good, axes


def test_delete_prime():
    ps, A = (37, 41, 43, 47), 59
    D = 37*41*43*47
    count = 0
    for u, ell, p, m, d in product(range(6, 24), (-3,-1,1,2,3), ps,
                                    (-5, -2, -1, 1, 2, 5), range(1, 8)):
        if gcd(ell*A*D, u) != 1:
            continue
        g, B = p*m, D//p
        assert F(g*7, D) == F(m*7, B)
        assert F(g*d, D) == F(m*d, B)
        assert (A*g*d*pow(ell*D, -1, u)
                - A*m*d*pow(ell*B, -1, u)) % u == 0
        count += 1
    return count


def test_moment_matrix():
    # Finite exact Gram model, not the smooth bump used in the proof.
    def mu(j):
        return 2*(F(1, 2*j+1)-F(2, 2*j+3)+F(1, 2*j+5))
    n = 5
    a = [[mu(i+j) for j in range(n)] + [F(i == 0)] for i in range(n)]
    for j in range(n):
        assert a[j][j] != 0
        a[j] = [x/a[j][j] for x in a[j]]
        for i in range(n):
            if i != j:
                a[i] = [x-a[i][j]*y for x,y in zip(a[i], a[j])]
    cs = [row[-1] for row in a]
    assert all(sum(cs[j]*mu(i+j) for j in range(n)) == (i == 0)
               for i in range(n))


def test_corners():
    eta = F('.0001')
    rows = []
    for z, s, q in product(map(F, ('.28995', '.29005')),
                           map(F, ('.29989', '.300185')),
                           map(F, ('.5624', '.5625'))):
        rows.append((eta+q+s-3*z, eta+1-2*z-F('.427'),
                     eta+F('.5')-z-q/2,
                     eta+F('.0025')+(q-2*z)/2))
    maxima = [max(c) for c in zip(*rows)]
    assert maxima == list(map(F, ('-.007065', '-.0068', '-.07105', '-.0061')))
    return [format(float(x), '.6f') for x in maxima]


if __name__ == "__main__":
    print('orientation:', test_orientation(), 'gap/axes:', test_gap(),
          'prime restoration:', test_delete_prime(), 'corners:', test_corners())
    test_moment_matrix()
    print('moment matrix: 5 exact moments')
