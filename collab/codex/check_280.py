"""Checks for note 280, in exact units of 1/1000 or 1/10000."""
from fractions import Fraction as Q
from itertools import product
from math import gcd


def choose(xs):
    b = sum(xs)
    assert b-xs[-1] > 135
    if xs[-1] > 241:
        return b-xs[-1]
    if xs[-1] >= 135:
        return xs[-1]
    x = 0
    for item in xs:
        x += item
        if x >= 135:
            return x if x <= 241 else b-x
    raise AssertionError("empty")


def divisor_shapes():
    # Besides the analytic argument, enumerate every two- and three-slot shape
    # at this resolution and a grid of longer shapes.
    n = varied = 0
    for b in (479, 480, 481):
        for x in range(1, b//2+1):
            if x > 135:
                assert 135 <= choose([x, b-x]) <= 241
                n += 1
            for y in range(x, (b-x)//2+1):
                if x+y <= 135:
                    continue
                assert 135 <= choose([x, y, b-x-y]) <= 241
                n += 1
        for x, y, z in product(range(1, 135, 5), repeat=3):
            w = b-x-y-z
            if x <= y <= z <= w and x+y+z > 135:
                assert 135 <= choose([x, y, z, w]) <= 241
                n += 1
        for width in range(1, 135):
            xs = [width]*(b//width)
            if b % width:
                xs.insert(0, b % width)
            assert 135 <= choose(xs) <= 241
            varied += 1
    return n, varied


def left_shapes():
    count = 0
    for a in (199, 200, 201):
        v = 1000-a
        for z in range(151, 174):
            for t in range(z, 174):
                for w in range(t, 348-t):
                    xy = v-z-t-w
                    for x in range(max(135, xy-z), xy//2+1):
                        y = xy-x
                        assert x <= y <= z <= t <= w
                        assert 349 <= a+z <= 375
                        assert 3330 <= 10*(a+x) <= 3612
                        assert 3595 <= 10*(y+z+59) and 10*(y+z+61) <= 3945
                        count += 1
    assert count > 0
    return count


def boxes():
    rows = [(3490, 3750, 1940, 2310), (3330, 3612, 2290, 2440),
            (3595, 3945, 1830, 2100), (3330, 3612, 2100, 2410)]
    checks = [(1000, 19000, 30625), (20000, 33600, 5425),
              (500, 1000, 74125), (1000, 36600, 14425)]
    for (a, b, c, d), expected in zip(rows, checks):
        worst = [Q(2)]*3
        for i, j in product((a, b), (c, d)):
            x, y = Q(i, 10000), Q(j, 10000)
            gains = (x+y-Q(542, 1000), 1-2*x-y,
                     2-Q(7, 64)-x-Q(542, 1000)-4*y-max(0, Q(1, 4)-y))
            worst = list(map(min, worst, gains))
        assert [w*10**6 for w in worst] == list(expected)
    return len(rows), min(min(v) for v in checks)


def small_gcd():
    ok = 0
    for x, y in product((13, 17, 19, 13*17, 17*19), repeat=2):
        for e, f in product(range(1, 30), repeat=2):
            delta = gcd(x*e, y*f)
            if delta <= 11:
                assert e % delta == f % delta == 0
                assert gcd(x*(e//delta), y*(f//delta)) == 1
                ok += 1
    return ok


if __name__ == "__main__":
    print("right labels", divisor_shapes())
    print("left labels", left_shapes())
    print("margins in millionths", boxes())
    print("small gcd", small_gcd())
