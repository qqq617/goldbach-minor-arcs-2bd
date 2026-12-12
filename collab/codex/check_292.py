"""Note 292. Check the local exponents and the splitting of a common divisor."""
from fractions import Fraction as Q
from itertools import product
from math import gcd
from pathlib import Path

from major_bridge import verify


def common_part():
    total = shared = nontrivial = 0
    for delta, e, k in product(range(1, 41), range(1, 41), range(1, 41)):
        g = gcd(delta, e)
        d = delta // g
        assert (e*k % delta == 0) == (k % d == 0)
        if k % d == 0:
            assert e*k // delta == (e // g) * (k // d)
            assert delta*(e // g)*(k // d) == e*k
            shared += gcd(e, k) > 1
            nontrivial += 1 < g < delta
        total += 1
    print("gcd tests, shared inputs, nontrivial split:", total, shared, nontrivial)


def coordinates():
    costs = []
    for x, e, b in product((1429, 1431), (609, 610), (4809, 4810)):
        x, e, b = (Q(z, 10000) for z in (x, e, b))
        for t in (Q(0), Q(141, 1000)):
            costs.append(-1 + Q(7,64) + 3*x + 4*e + t + max(0, Q(1,4)-x-e))
    assert max(costs) == Q("-0.030425")
    print("closed test window, maximum spectral cost:", max(costs))
    a, x, y, z, b, e = [Q(t, 10000) for t in (1990, 1408, 3220, 3382, 4810, 610)]
    assert a+x+y+z == 1 and y < z and Q(".656") < y+z < Q(".661")
    assert a+2*x < b and 6*x+2*(b+e) > 2-Q(7,96)
    print("uncovered coordinates, two unbuffered costs:", b-a-2*x, 6*x+2*(b+e)-2+Q(7,96))


def check_lean():
    names = ("CenteredWindows", "InnerDivisor")
    src = {name: Path(__file__).with_name(name + ".lean").read_text(encoding="utf-8")
           for name in names}
    members = verify.ordered(src, ["InnerDivisor"])
    verify.BUILD.mkdir(parents=True, exist_ok=True)
    cmd, env = verify.environment()
    checked = verify.compile_module("Window292", verify.bundle(src, members), members, src, cmd, env)
    for thm in verify.DECL.findall(src["InnerDivisor"]):
        print(thm, checked[verify.LOCAL + thm])


if __name__ == "__main__":
    common_part()
    coordinates()
    check_lean()
