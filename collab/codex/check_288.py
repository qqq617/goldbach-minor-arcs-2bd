"""Note 288. Test the exponents in moments/012 (3), optionally check the Lean transfer."""
import argparse
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path


def costs(nu, sigma, pi, eps, xi, iota):
    rho = eps - xi
    tau = sigma + iota * rho
    f = nu - pi - xi
    t = max(Q(0), Q(1, 4) - tau)
    return (3 * (nu + rho) / 2 - 1,
            2 * f + nu + pi + eps + rho - 1 - tau,
            nu + rho + 3 * tau / 2 - 1
            + min(Q(7, 128) + t / 2, Q(7, 192) + 2 * t / 3))


def prime_examples():
    # Limiting exponents only. These are not solutions of the additive equation.
    pi, eps = Q(480, 1000), Q(60, 1000)
    for xyz, lo, hi, expected in [
        ((218, 261, 321), 572, 586, Q(3, 1000)),
        ((202, 269, 329), 590, 606, Q(371, 24000)),
        ((140, 324, 336), 652, 667, Q(251, 24000)),
    ]:
        x, y, z = xyz
        assert 134 < x < y < z < 344 and 256 < y and 316 < z
        assert lo < y + z < hi and all(not 283 <= v <= 316 for v in xyz)
        assert x + y + z == 800 and 2 * z < 800
        left = [Q(t, 1000) for t in (200, x, y, z)]
        assert sum(sorted(left)[:2]) < pi and sum(sorted(left)[2:]) > Q(514, 1000)
        candidates = []
        for size in (2, 3):
            for slots in combinations(left, size):
                nu = sum(slots)
                for s, j, i in product(slots, (Q(0), eps), (0, 1)):
                    assert nu != pi + j  # no borderline log separation at these points
                    if nu > pi + j:
                        candidates.append((max(costs(nu, s, pi, eps, j, i)), slots, s, j, i))
        best = min(candidates)
        assert best[0] == expected
        print("prime e:", xyz, "best cost, slots, sigma, xi, iota:", best)


def divisor_box():
    # u = a*p3, s = a, iota = 0. Both spectral branches are affine on this box.
    endpoints = [(Q(c - 1, 10000), Q(c + 1, 10000)) for c in (2000, 3210, 4800, 600)]
    rows = []
    for a, z, pi, eps, xi in product(*endpoints, (Q(2, 1000), Q(40, 1000))):
        rows.append((a + z - pi - xi, *costs(a + z, a, pi, eps, xi, 0)))
    f, mix, diag, sp = zip(*rows)
    assert min(f) == Q(7, 10000) and max(diag) == -Q(22, 10000)
    assert max(mix) < 0 and max(sp) < 0
    print("divisor box:", len(rows), "corners, min gap and max costs:",
          min(f), max(mix), max(diag), max(sp))


def check_lean():
    from major_bridge import verify
    src = verify.sources()
    name = "PrimeRowTransfer"
    src[name] = Path(__file__).with_name(name + ".lean").read_text(encoding="utf-8")
    members = verify.ordered(src, ["LogRows", name])
    verify.BUILD.mkdir(parents=True, exist_ok=True)
    cmd, env = verify.environment()
    verify.compile_module("Transfer288", verify.bundle(src, members), members, src, cmd, env)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", action="store_true", help="rebuild the bridge and transfer together")
    args = parser.parse_args()
    prime_examples()
    divisor_box()
    if args.lean:
        check_lean()
