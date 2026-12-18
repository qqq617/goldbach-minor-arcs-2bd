from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


def check_frame():
    bounds = tuple(tuple(map(F, v)) for v in (
        (".14995", ".15005"), (".25995", ".26005"),
        (".199815", ".20006"), (".5624", ".5625"),
    ))
    pi, d0 = F(".018"), F(".098")
    rows = []
    for x, y, d, z in product(*bounds):
        n, c = x+y, x+y+d
        f, h = c-z, c+z-1
        g = f-pi
        assert h-x > F(".022") and d-d0 < c
        assert g+2*pi < min(x, y)
        norm = 2*pi+3*g/2+h+(d-d0-c)/2
        assert norm == pi/2+3*f/2+h-(n+d0)/2
        rows.append((norm, x+h-2*pi-f-y, 2*h-2*x-d0,
                     pi+3*y+h-x-2*c, d-x-d0))
    maxima = tuple(map(max, zip(*rows)))
    assert maxima == tuple(map(F, ("-.000850", "-.020900", "-.052780",
                                  "-.399115", "-.047890")))
    return len(rows), maxima


def check_weighted_fibres():
    prime_x = (5, 7, 11, 13, 17, 19, 23, 29, 31)
    primes_st = (37, 41, 43)
    ds = [*range(-17, 0), *range(1, 18)]
    offdiag = diag = zero_L = nonzero_L = class_checks = 0
    for a, b, s, t, g in product((2, 3), (2, 3), primes_st, primes_st, (1, 5)):
        if a == b or s == t or (s-t) % g:
            continue
        m = a*b*g
        tables = {}
        for px in prime_x:
            if gcd(px, m) != 1:
                continue
            j, = [v for v in range(m) if (v-px*s) % (a*g) == 0
                                      and (v-px*t) % (b*g) == 0]
            for h, hp in product(ds, repeat=2):
                J = a*h*t-b*hp*s
                assert J and gcd(J, s*t) == 1
                if J % px == 0:
                    k = J//px
                    assert gcd(k, s*t) == 1
                    tables.setdefault((j, k), []).append((px, h, hp))
            for q in range(1, 3*m+2):
                ok0 = ((px*q-px*s) % (a*g) == 0 and
                       (px*q-px*t) % (b*g) == 0)
                ok1 = ((q-s) % (a*g) == 0 and (q-t) % (b*g) == 0)
                assert ok0 == ok1
                class_checks += 1
        for (_, k), records in tables.items():
            for (px, h, hp), (py, H, Hp) in product(records, repeat=2):
                if px == py:
                    assert (h, hp) == (H, Hp)
                    diag += 1
                    continue
                assert (px-py) % m == 0
                assert (py*h-px*H) % (b*s) == 0
                L = (py*h-px*H)//(b*s)
                assert py*hp-px*Hp == a*t*L
                assert h % px == (b*s*L*pow(py, -1, px)) % px
                assert hp % px == (a*t*L*pow(py, -1, px)) % px
                offdiag += 1
                zero_L += L == 0
                nonzero_L += L != 0
    assert offdiag > 0 and zero_L > 0 and nonzero_L > 0
    return diag, offdiag, zero_L, nonzero_L, class_checks


def check_quotients():
    n = 0
    for px, g, w, d0, c, s, t, k in product((5, 7), (1, 2, 3), (1, 2, 3),
                                             (1, 2, 3, 6), (41, 43),
                                             (11, 13), (17, 19), range(1, 12)):
        Ag = 30*g
        r = px*d0*w
        if gcd(px, Ag) > 1 or gcd(r, Ag) != d0 or gcd(c, r*s*t*Ag) > 1:
            continue
        J = px*k
        z = Ag//d0*pow(w, -1, c) % c
        assert (Ag*J*pow(r*s*t, -1, c)-z*k*pow(s*t, -1, c)) % c == 0
        assert c > w and Ag//d0*pow(z, -1, c) % c == w
        e = gcd(r//d0, J)
        assert (e % px == 0) == (J % px == 0)
        for E in range(1, r//d0+1):
            if (r//d0) % E == 0:
                q = lcm(E, px)
                assert (r//d0) % q == 0
                assert ((J % E == 0) and (J % px == 0)) == (J % q == 0)
                n += 1
    return n


if __name__ == "__main__":
    k, m = check_frame()
    print(k, "exact corners:", ", ".join(f"{float(x):.6f}" for x in m))
    result = check_weighted_fibres()
    print("diagonal, offdiagonal, zero L, nonzero L, collision-class:", *result)
    print(check_quotients(), "exact reduced-phase, sample and merged-divisor records")
