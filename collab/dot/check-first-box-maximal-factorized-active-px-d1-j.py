from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


def check_frame():
    frame = tuple(tuple(map(F, pair)) for pair in (
        (".14995", ".15005"), (".25995", ".26005"),
        (".199815", ".20006"), (".5624", ".5625"),
    ))
    pi = F(".018")
    rows = []
    for x, y, d, q in product(*frame):
        c = x+y+d
        f, h = c-q, c+q-1
        g = f-pi
        assert g < min(x, y, d)
        assert d-x < c and h < y
        assert 2*x > F(".280")
        assert 2*x+y-pi-h > 0  # common #578 aperture V
        e = 2*pi+3*g/2+h+(d-x-c)/2
        assert e == pi/2+3*f/2+h-x-y/2
        rows.append((e, pi+3*y+h-2*c))
    maxima = tuple(map(max, zip(*rows)))
    assert maxima == (F("-.026875"), F("-.249165"))
    return len(rows), maxima


def check_phase_and_class():
    valid = zero = crt = 0
    ds = [*range(-4, 0), *range(1, 5)]
    for px, s, t, a, b, g in product(
        (5, 7, 11), (13, 17, 19), (13, 17, 19),
        (2, 3), (2, 3), (1, 5, 7),
    ):
        if s == t or a == b or gcd(g, a*b*px) > 1:
            continue
        m = a*b*g
        js = [j for j in range(m) if (j-px*s) % (a*g) == 0
                                and (j-px*t) % (b*g) == 0]
        assert len(js) == int((s-t) % g == 0)
        if js:
            assert gcd(js[0], m) == 1
        crt += 1
        cells = {}
        for h, hp in product(ds, repeat=2):
            j = a*h*t-b*hp*s
            assert j and gcd(j, s*t) == 1
            if j % px or j % (px**2) == 0:
                continue
            k, q = j//px, px*s*t
            assert gcd(k, q) == 1 and k not in cells
            cells[k] = h, hp
            for w, c in product((1, 3, 4, 6, 11), (23*29, 13*23, px*29)):
                d1 = px*w
                assert (gcd(c, px*d1*s*t) == 1) == (gcd(c, w) == gcd(c, q) == 1)
                if gcd(c, w*q) > 1:
                    zero += 1
                    continue
                Ag = 41*g
                assert gcd(Ag, c) == 1
                z = Ag*pow(w, -1, c) % c
                assert (Ag*j*pow(px*d1*s*t, -1, c)-z*k*pow(q, -1, c)) % c == 0
                assert Ag*pow(z, -1, c) % c == w
                valid += 1
    return valid, zero, crt


def check_intersections():
    cells = 0
    for px, w, Ag in product((5, 7, 11), range(1, 11), (6, 9, 12)):
        if gcd(px, Ag) > 1:
            continue
        r = px*px*w
        d0 = gcd(r, Ag)
        L = r//d0
        assert L % (px**2) == 0
        for E in range(1, L+1):
            if L % E:
                continue
            E1, E2 = lcm(E, px), lcm(E, px**2)
            assert L % E1 == L % E2 == 0
            for j in range(-20, 21):
                assert gcd(r, Ag*j) == d0*gcd(L, j)
                assert int(j % E == 0)*int(j % px == 0 and j % (px**2) != 0) == (
                    int(j % E1 == 0)-int(j % E2 == 0))
                cells += 1
    return cells


if __name__ == "__main__":
    n, (a, b) = check_frame()
    print(f"{n} rational corners: normalized {float(a):.6f}; capacity {float(b):.6f}")
    v, u, c = check_phase_and_class()
    print(f"{v} phase/sample injections, {u} exact nonunit rejects, {c} CRT classes")
    print(f"{check_intersections()} exact divisor-intersection records")
