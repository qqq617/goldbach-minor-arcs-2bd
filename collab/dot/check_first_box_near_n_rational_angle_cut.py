from fractions import Fraction as F
from itertools import product
from math import gcd


def angular(d, a, bmax, eta):
    assert d
    x = F(a, d)
    for b in range(1, bmax+1):
        y = b*x
        n = y.numerator // y.denominator
        for v in (n, n+1):
            if gcd(b, v) == 1 and abs(y-v) <= eta:
                return True
    return False


def direct(d, a, bmax, eta):
    return any(gcd(b, v) == 1 and abs(b*a-v*d) <= eta*abs(d)
               for b in range(1, bmax+1)
               for v in range(-b*abs(a)-1, b*abs(a)+2))


def finite():
    nzone = nshift = ndegen = 0
    for d, a, B, eta in product(range(-12, 13), range(-14, 15),
                                range(1, 5), (F(1, 8), F(1, 5), F(2, 5))):
        if not d:
            continue
        mask = angular(d, a, B, eta)
        assert mask == direct(d, a, B, eta)
        assert angular(-d, -a, B, eta) == mask
        assert angular(3*d, 3*a, B, eta) == mask
        nzone += 1
        for dr, ds, p in product(range(-B, B+1), range(-7, 8), (5, 11)):
            if dr == ds == 0:
                continue
            d2, a2 = d+p*dr, a+p*ds
            det = a*d2-a2*d
            assert det == p*(a*dr-d*ds)
            if det == 0:
                assert mask
                ndegen += 1
            if not mask:
                assert abs(det) > p*eta*abs(d)
            nshift += 1
    assert angular(7, 0, 1, F(1, 5))
    assert angular(-7, 0, 1, F(1, 5))
    return nzone, nshift, ndegen


def corners():
    ee, thin = F('.017'), F('.0162')
    main = []; cap_floor = []; integer_floor = []; floor_huge = []; short_b = []
    for z, s, q, g in product(map(F, ('.28995', '.29005')),
                              map(F, ('.29989', '.300185')),
                              map(F, ('.5624', '.5625')),
                              map(F, ('.2895', '.29010'))):
        h = z+s+q-1; v = s-h; p = q-s; d = h+2*s-g
        b = d-s-ee; eta = s-d
        assert b+eta == -ee
        cap_floor.append(2*s+2*b-2*d+thin)
        integer_floor.append(2*b-d)
        floor_huge.append(eta+d-thin-b)
        short_b.append(b)
        main.append((p/2+2*s-2*g-v-ee, p/2-2*s,
                     p/2+2*s+v-z-2*g-ee))
    m = tuple(max(t) for t in zip(*main))
    assert m == (F('-.0119225'), F('-.468475'), F('-.0068225')), m
    assert max(cap_floor) == F('-.0178')
    assert max(integer_floor) == F('-.170765')
    assert min(floor_huge) == F('.137565') and min(short_b) == F('.14503')
    return tuple(map(float, m)), float(max(cap_floor)), float(max(integer_floor)), float(min(floor_huge))


if __name__ == '__main__':
    print('finite angular/shift masks:', finite())
    print('exact correlated exponent corners:', corners())
