from fractions import Fraction as F
from itertools import product
from math import gcd


def fractions_and_pullback():
    ps = (5, 7, 11, 13, 17)
    n_freq = n_pull = 0
    for g, k in product(range(1, 12), repeat=2):
        out = {}
        for p in ps:
            if g*k % p == 0:
                continue
            ip = pow(g*k, -1, p)
            for b in range(1, p):
                t = F((b*ip) % p, p)
                assert t.denominator == p and t not in out
                out[t] = p
            for a in range(p):
                if gcd(g, a) == 1 and gcd(k, a) == 1:
                    assert gcd(g*k, a) == 1
                assert (a*pow(g, -1, p)*pow(k, -1, p)) % p == (a*ip) % p
                n_pull += 1
        for x, y in zip(sorted(out), sorted(out)[1:]+[1+min(out)]):
            assert y-x >= F(1, 17**2)
            n_freq += 1
    return n_freq, n_pull


def shell_and_integer_axis():
    nshell = naxis = na = 0
    for seed in range(1, 15):
        ds = [d for d in range(-12, 13) if d]
        z = {d: complex((7*d*seed)%11-5, (5*d+seed)%7-3) for d in ds}
        for T in (1, 2, 4, 8):
            raw = sum(z[d]*z[e].conjugate()
                      for d, e in product(ds, repeat=2) if T <= gcd(d, e) < 2*T)
            major = 0
            for g in range(T, 2*T):
                ks = [d//g for d in ds if d%g == 0]
                for k, l in product(ks, repeat=2):
                    if gcd(k, l) == 1:
                        major += (abs(z[g*k])**2 + abs(z[g*l])**2)/2
                        nshell += 1
            assert abs(raw) <= major+1e-7
    for d, e, a, c in product(range(-12, 13), repeat=4):
        if not d or not e or gcd(d, a) != 1 or gcd(e, c) != 1:
            continue
        na += 1
        if (F(a, d)-F(c, e)).denominator == 1:
            assert abs(d) == abs(e)
            assert (a*e-c*d) % (d*e) == 0
            naxis += 1
    return nshell, na, naxis


def corners():
    rows = []; ratios = []
    for z, s, q, g in product(map(F, ('.28995', '.29005')),
                              map(F, ('.29989', '.300185')),
                              map(F, ('.5624', '.5625')),
                              map(F, ('.2895', '.29010'))):
        h = z+s+q-1; v = s-h; p = q-s
        d = h+2*s-g; a = 3*s-g; U = d+a
        def norm(E):
            return z+(p+z+s+E)/2-(2*z+4*s+2*v)
        assert norm(2*U+6*v-h)==F('.5')+F('1.5')*s-2*g-z
        rows.append((norm(2*U+6*v-h), norm(2*U+6*v-h-F('.175')),
                     norm(z+s+U+7*v), norm(2*U+7*v-2*s), norm(z+2*U+7*v-3*s),
                     norm(2*U+5*v-h), norm(2*U+5*v-h-F('.0285'))))
        ratios.append((a-2*s, 2*v-z))
    m = tuple(max(col) for col in zip(*rows))
    assert m == tuple(map(F, ('.0813275', '-.0061725', '-.010595', '-.068765',
                              '-.0738825', '.0075525', '-.0066975'))), m
    low = tuple(min(col) for col in zip(*ratios))
    assert low == (F('.00979'), F('.00485')), low
    return tuple(map(float, m)), tuple(map(float, low))


if __name__ == '__main__':
    print('reduced frequency/pullbacks:', fractions_and_pullback())
    print('gcd shell/axis tests:', shell_and_integer_axis())
    print('normalized correlated corners:', corners())
