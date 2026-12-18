from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd, lcm


def check_frame():
    frame = [tuple(map(F, row)) for row in (
        (".14995", ".15005"), (".25995", ".26005"),
        (".199815", ".20006"), (".5624", ".5625"),
    )]
    pi = F(".018")
    rows = []
    for x, y, d, z in product(*frame):
        c = x+y+d
        f, h = c-z, c+z-1
        assert h-x > F(".022") and h < y and d-x < c
        assert 2*x+y-pi-h > 0
        shape = pi+2*x+3*y+h-2*c
        main = pi/2+3*f/2+h-x-y/2+max(0, shape)/2
        rows.append((main, main+F(".003")/2, shape))
    maxima = tuple(map(max, zip(*rows)))
    assert maxima == tuple(map(F, ("-.001630", "-.000130", ".050835")))
    return len(rows), maxima


def check_sample_and_primitive():
    yes = no = rect = 0
    for px, s, t, a, b in product((5, 7), (17, 19, 23), (17, 19, 23),
                                   (2, 3), (2, 3)):
        if s == t or a == b:
            continue
        hs = [*range(-8, 0), *range(1, 9)]
        dfl = defaultdict(int)
        Q = px*px*s*t
        for h, hp in product(hs, repeat=2):
            J = a*h*t-b*hp*s
            assert gcd(J, s*t) == 1
            dfl[h % px, hp % px] += 1
            if J % px == 0:
                assert gcd(J, Q) > 1
                no += 1
                continue
            assert gcd(J, Q) == 1
            assert not (h % px == hp % px == 0)
            for c, w in product((29, 31, 37), (1, 2, 3)):
                A = 11
                if gcd(w*Q, c) == 1:
                    z = A*pow(w, -1, c) % c
                    assert (z*J*pow(Q, -1, c) -
                            A*J*pow(px*(px*w)*s*t, -1, c)) % c == 0
                    assert A*pow(z, -1, c) % c == w
                    yes += 1
        for k in range(px):
            cells = [(u, (3*u+k) % px) for u in range(px)]
            assert sum(dfl[cell] for cell in cells) <= px*(1+16//px)**2
            rect += 1
    return yes, no, rect


def grouped(xs, ys, E, mode):
    left, right = defaultdict(int), defaultdict(int)
    for rows, out in ((xs, left), (ys, right)):
        for a, s, h, coeff in rows:
            z = (a*h*pow(s, -1, E)) % E
            key = (z, a if mode&1 else 0, s if mode&2 else 0)
            out[key] += coeff
    return sum(x*right[k] for k, x in left.items())


def check_axis_polarizations():
    count = 0
    for px, w in product((5, 7), (1, 2, 3, 4)):
        R = px*px*w
        rows = [(a, s, h, (a+h+2*s)%7-3)
                for a, s, h in product((2, 3), (17, 19, 23), range(-8, 9))
                if h]
        restricted = [row for row in rows if row[2] % px == 0]
        for E in range(1, R+1):
            if R % E:
                continue
            M = lcm(E, px)
            assert R % M == 0
            value = 0
            for (a, s, h, b1), (b, t, hp, b2) in product(restricted, rows):
                J = a*h*t-b*hp*s
                if a != b and s != t and J % E == 0 and J % px != 0:
                    value += b1*b2
            result = sum(((-1)**mode.bit_count()) *
                         (grouped(restricted, rows, E, mode) -
                          grouped(restricted, rows, M, mode))
                         for mode in range(4))
            assert result == value
            count += 1
    return count


if __name__ == "__main__":
    n, m = check_frame()
    print(f"{n} exact corners: {', '.join(f'{float(x):.6f}' for x in m)}")
    print("primitive phases, nonprimitive rejects, affine cell checks:",
          *check_sample_and_primitive())
    print(check_axis_polarizations(), "exact LCM/polarized axis checks")
