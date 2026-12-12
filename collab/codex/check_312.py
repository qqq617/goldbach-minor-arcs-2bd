"""Check the exact mark rearrangement and replay the two finite moment tests."""
from pathlib import Path

from check_294 import centering_sources, verify


def marked_sources():
    src = centering_sources()
    for name in ("MarkedWindows", "MarkedPeak"):
        src[name] = Path(__file__).with_name(name + ".lean").read_text(encoding="utf-8")
    return src


def check_lean():
    src = marked_sources()
    members = verify.ordered(src, ["MarkedPeak"])
    verify.BUILD.mkdir(parents=True, exist_ok=True)
    cmd, env = verify.environment()
    checked = verify.compile_module("Transfer312", verify.bundle(src, members), members, src, cmd, env)
    for name in ("MarkedWindows", "MarkedPeak"):
        thms = verify.DECL.findall(src[name])
        print(name, len(thms))
        for thm in thms:
            print(thm, checked[verify.LOCAL + thm])


if __name__ == "__main__":
    check_lean()
