"""Note 289. Rebuild the full Lean comparison. Check the rational exponents in 013."""
from fractions import Fraction as Q
from pathlib import Path

from major_bridge import verify


def dispersion_costs():
    theta = Q(7, 64)
    assert 8 * theta - 1 == -Q(1, 8)
    assert Q(64, 1000) * Q(999, 1000) - Q(1, 16) == Q(1436, 10**6)
    # Both affine pieces increase. The breakpoint is 1/8.
    for t, limit in ((Q(1, 8), -Q(1, 64)), (Q(127, 1000), -Q(29, 8000))):
        cost = -1 + theta + 6*t + Q(1, 8) + max(0, Q(1, 4)-2*t)
        assert cost == limit
        print("013 (13), t =", t, "cost =", cost)


def check_lean():
    src = verify.sources()
    for name in ("PrimeRowTransfer", "UnmarkedRows"):
        src[name] = Path(__file__).with_name(name + ".lean").read_text(encoding="utf-8")
    members = verify.ordered(src, ["UnmarkedRows"])
    verify.BUILD.mkdir(parents=True, exist_ok=True)
    cmd, env = verify.environment()
    checked = verify.compile_module("Transfer289", verify.bundle(src, members), members, src, cmd, env)
    for thm in verify.DECL.findall(src["UnmarkedRows"]):
        print(thm, checked[verify.LOCAL + thm])


if __name__ == "__main__":
    dispersion_costs()
    check_lean()
