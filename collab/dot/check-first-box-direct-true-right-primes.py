from fractions import Fraction as F
from itertools import product
from math import gcd


def check_frame_and_roles():
    bounds = tuple(tuple(map(F, a)) for a in (
        (".14995", ".15005"), (".25995", ".26005"),
        (".199815", ".20006"), (".5624", ".5625"),
    ))
    pi = F(".018")
    rows = []
    for x, y, d, z in product(*bounds):
        n, c = x+y, x+y+d
        f, h = c-z, c+z-1
        assert f-pi < min(x, y, d)
        assert x < d < y and h < y
        assert max(x, d) < F(".280") < x+d
        live = set()
        for ex, ed, cx, cd in product(range(2), repeat=4):
            if ex+cx > 1 or ed+cd > 1:
                continue
            e = ex*x+ed*d
            conductor = cx*x+cd*d
            high = e >= F(".280")
            small = e+3*conductor <= F(".310")
            assert high == (ex == ed == 1)
            if not high:
                assert small == (cx == cd == 0)
            if ex == 0 and cx == 0:
                broad_px_principal = e+3*conductor <= F(".444")
                assert broad_px_principal == (cd == 0)
            prime_missing = (ex, ed, cx, cd) == (0, 0, 1, 0)
            if not (high or small or prime_missing):
                live.add((ex, ed, cx, cd))
        assert live == {(0, 0, 0, 1), (0, 0, 1, 1),
                        (1, 0, 0, 1), (0, 1, 1, 0)}
        main = pi+f+x+2*y+h-3*c/2+(x-d)/2
        assert main == pi+f+h+y/2-2*d
        rows.append(main)
    assert max(rows) == F("-.031775")
    assert F(".011125")-F(".013")*F(57, 64) == F("-.000453125")
    return len(rows), max(rows)


def legendre(a, p):
    return 0 if a % p == 0 else (1 if pow(a % p, (p-1)//2, p) == 1 else -1)


def check_crt_and_exclusions():
    gauss_crt = st_twist = exclusions = 0
    for px, d1, s, t in product((5, 7), (11, 13), (17, 19), (23, 29)):
        M = px*d1
        i1, i2 = pow(d1, -1, px), pow(px, -1, d1)
        for z in range(M):
            assert (d1*i1*(z % px)+px*i2*(z % d1)-z) % M == 0
            U, V = z*i1 % px, z*i2 % d1
            if U and V:
                # Reconstruct the exact coefficient after changing to the two
                # CRT additive variables. The second complete unit sum is -1.
                assert legendre(z, px) == legendre(d1, px)*legendre(U, px)
                gauss_crt += 1
        for j in range(-80, 81):
            if gcd(j, s*t) == 1:
                for r, other in ((s, t), (t, s)):
                    a = j*pow(px*d1*other, -1, r)
                    b = j*pow(px*other, -1, r)
                    assert legendre(a, r) == legendre(d1, r)*legendre(b, r)
                    st_twist += 1
            for p in (11, 13, 31):
                E, F0 = (d1 == p), (j % d1 == 0)
                assert int(not E and not F0) == 1-int(E)-int(F0)+int(E and F0)
                exclusions += 1
    return gauss_crt, st_twist, exclusions


def check_active_partition():
    e = 0
    for g, v, x, s in product(range(1, 6), range(13, 90), (5, 7), (11, 13)):
        dif = v-x*s
        if dif <= 0:
            continue
        actives = [a for a in (2, 3) if dif % (a*g) == 0]
        assert all(dif % a == 0 for a in actives)
        bad = [a for a in actives if g % a == 0]
        ordinary = [a for a in actives if g % a != 0]
        assert len(actives) == len(bad) + len(ordinary)
        e += 1
    return e


if __name__ == "__main__":
    n, m = check_frame_and_roles()
    print(f"{n} exact prime-role corners; prime missing factor normalization {float(m):.6f}")
    print("exact CRT Gauss, mark twists, crossing exclusions:", *check_crt_and_exclusions())
    print(check_active_partition(), "exact active same-mark/singleton samples")
