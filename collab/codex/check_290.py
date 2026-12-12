"""Note 290. Check the exponent certificates, independently of the analytic inputs."""
from fractions import Fraction as Q
from itertools import combinations, product
from pathlib import Path

from check_288 import costs
from major_bridge import verify


def last_example():
    # Limiting coordinates. No assertion that the additive equation has a solution here.
    a, x, y, z, b, e = [Q(t, 1000) for t in (199, 143, 321, 337, 481, 61)]
    assert a+x+y+z == 1 and Q(656, 1000) < y+z < Q(661, 1000)
    assert b-a-x == Q(139, 1000) and a-e-Q(4, 10000) == Q(1376, 10000)
    assert -2+Q(7, 96)+2*(b+e)+6*x == Q(179, 12000)
    choices = []
    for size in (2, 3):
        for slots in combinations((a, x, y, z), size):
            for s, j, i in product(slots, (Q(0), e), (0, 1)):
                assert sum(slots) != b+j
                if sum(slots) > b+j:
                    choices.append((max(costs(sum(slots), s, b, e, j, i)), slots, s, j, i))
    assert min(choices) == (Q(1, 500), (a, y), a, Q(0), 0)
    print("Remaining central example, best moments/012 cost:", min(choices))


def check_lean():
    name = "CenteredWindows"
    src = {name: Path(__file__).with_name(name + ".lean").read_text(encoding="utf-8")}
    members = verify.ordered(src, [name])
    verify.BUILD.mkdir(parents=True, exist_ok=True)
    cmd, env = verify.environment()
    checked = verify.compile_module(name, verify.bundle(src, members), members, src, cmd, env)
    for thm, dependencies in checked.items():
        print(thm, dependencies)


if __name__ == "__main__":
    last_example()
    check_lean()
