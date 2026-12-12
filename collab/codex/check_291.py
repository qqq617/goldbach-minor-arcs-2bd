"""Rebuild note 291 and all the Lean steps of its integral comparison."""
from pathlib import Path

from major_bridge import verify


def check_lean():
    src = verify.sources()
    extra = ("PrimeRowTransfer", "UnmarkedRows", "MarkedCofactor", "GcdTail")
    for name in extra:
        src[name] = Path(__file__).with_name(name + ".lean").read_text(encoding="utf-8")
    members = verify.ordered(src, ["GcdTail"])
    verify.BUILD.mkdir(parents=True, exist_ok=True)
    cmd, env = verify.environment()
    checked = verify.compile_module("Transfer291", verify.bundle(src, members), members, src, cmd, env)
    for name in extra[-2:]:
        thms = verify.DECL.findall(src[name])
        print(name, len(thms))
        for thm in thms:
            print(thm, checked[verify.LOCAL + thm])


if __name__ == "__main__":
    check_lean()
