"""Replay the centering comparison, including both frozen type checks."""
from pathlib import Path

from major_bridge import verify


def centering_sources():
    src = verify.sources()
    for name in ("PrimeRowTransfer", "UnmarkedRows", "MarkedCofactor", "GcdTail",
                 "TotientCenter", "CenteredCut"):
        src[name] = Path(__file__).with_name(name + ".lean").read_text(encoding="utf-8")
    return src


def check_lean():
    src = centering_sources()
    members = verify.ordered(src, ["CenteredCut"])
    verify.BUILD.mkdir(parents=True, exist_ok=True)
    cmd, env = verify.environment()
    checked = verify.compile_module("Transfer294", verify.bundle(src, members), members, src, cmd, env)
    for name in ("TotientCenter", "CenteredCut"):
        thms = verify.DECL.findall(src[name])
        print(name, len(thms))
        for thm in thms:
            print(thm, checked[verify.LOCAL + thm])


if __name__ == "__main__":
    check_lean()
