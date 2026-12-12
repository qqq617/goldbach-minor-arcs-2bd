"""Rebuild the fixed-endpoint reduction from the two frozen definitions."""
from pathlib import Path

from check_312 import marked_sources, verify


EXTRA = ("MarkedGrid", "MarkedEnergy", "MarkedFixed")


def fixed_sources():
    src = marked_sources()
    for name in EXTRA:
        src[name] = Path(__file__).with_name(name + ".lean").read_text(encoding="utf-8")
    return src


def check_lean():
    src = fixed_sources()
    members = verify.ordered(src, ["MarkedFixed"])
    verify.BUILD.mkdir(parents=True, exist_ok=True)
    cmd, env = verify.environment()
    checked = verify.compile_module("Transfer313", verify.bundle(src, members), members, src, cmd, env)
    for name in EXTRA:
        thms = verify.DECL.findall(src[name])
        print(name, len(thms))
        for thm in thms:
            print(thm, checked[verify.LOCAL + thm])


if __name__ == "__main__":
    check_lean()
