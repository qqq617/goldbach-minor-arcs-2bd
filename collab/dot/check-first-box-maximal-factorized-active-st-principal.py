from collections import defaultdict
from fractions import Fraction as F
from itertools import product
from math import gcd


def check_corners():
    bounds = tuple(tuple(map(F, row)) for row in (
        (".14995", ".15005"),
        (".25995", ".26005"),
        (".199815", ".20006"),
        (".5624", ".5625"),
    ))
    pi = F(".018")
    rows = []
    for x, y, d, z in product(*bounds):
        c = x+y+d
        r = x+d
        f = c-z
        h = c+z-1
        single = pi+f+h+3*r/2+y/2-3*c/2
        assert single == pi+f+h-y
        double = pi+f+h+3*r/2-c-y+max(0, pi+h+y-r)/2
        assert double == pi+f+h+r/2-2*y+max(0, pi+h+y-r)/2
        assert h-y < 0 and pi+h-r < 0 and pi+h-y < 0
        rows.append((single, double))
    m = tuple(map(max, zip(*rows)))
    assert m == (F("-.021730"), F("-.056425"))
    return len(rows), m


def check_exact_blocks():
    one_cells = zero_cells = 0
    for a, b, s, t, l in product((2, 3, 5), (2, 3, 5), (11, 13),
                                  (11, 13), range(1, 114)):
        # l is the unreduced quotient R/d0, with arbitrary prime powers.
        if a == b or s == t or gcd(l, s*t) != 1:
            continue
        blocks = defaultdict(list)
        hs = [*range(-4, 0), *range(1, 5)]
        for h, hp in product(hs, repeat=2):
            j = a*h*t-b*hp*s
            assert gcd(j, s*t) == 1
            e = gcd(l, j)
            assert gcd(j//e, l//e) == 1
            blocks[e].append((h, hp, j))

        for e, points in blocks.items():
            rp = l//e
            assert len({j for _, _, j in points}) == len(points)
            for local_prime, keep_first, step in (
                (s, True, l//gcd(l, b)), (t, False, l//gcd(l, a))
            ):
                cells = defaultdict(list)
                for h, hp, j in points:
                    cells[(j//e % rp, j % local_prime)].append((h, hp, j))
                for cell in cells.values():
                    h0, hp0, j0 = cell[0]
                    assert len(cell) <= 1+8//step
                    for h, hp, j in cell:
                        assert (j-j0) % l == 0
                        if keep_first:
                            assert h == h0 and (hp-hp0) % step == 0
                        else:
                            assert hp == hp0 and (h-h0) % step == 0
                        one_cells += 1
                expected = sum(
                    1 for (h, hp, j), (h0, hp0, j0) in product(points, repeat=2)
                    if (j-j0) % l == 0 and
                       (h == h0 if keep_first else hp == hp0))
                assert expected == sum(len(cell)**2 for cell in cells.values())

            cells = defaultdict(list)
            for _, _, j in points:
                cells[j//e % rp].append(j)
            span = max(j for _, _, j in points)-min(j for _, _, j in points)
            for cell in cells.values():
                assert len(cell) <= 1+span//l
                assert all((j-cell[0]) % l == 0 for j in cell)
                zero_cells += len(cell)
    return one_cells, zero_cells


if __name__ == "__main__":
    n, m = check_corners()
    a, b = check_exact_blocks()
    print(f"{n} exact corners; one principal {float(m[0]):.6f}; both {float(m[1]):.6f}")
    print(f"{a} joint one-principal and {b} double-principal fibre records checked")
