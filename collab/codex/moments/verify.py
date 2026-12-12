"""Reproduce the local a19f checks offline, using the locked Lean and Mathlib."""
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PROJECT = ROOT / "lean"
MATHLIB = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
TASK = "a19faddad0588bddb9af2f0e"
SHA = "e8815acaea842fa451f96bcec55ec193a85d5a070df1924c5c12860df992fe17"
STANDARD = {"propext", "Classical.choice", "Quot.sound"}


def require(condition, text):
    if not condition:
        raise RuntimeError(text)


def run(args, **kw):
    result = subprocess.run(args, stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                            encoding="utf-8", errors="replace", **kw)
    require(result.returncode == 0, f"{args} returned {result.returncode}\n{result.stdout}")
    return result.stdout.strip()


def check_statement():
    source = (HERE / "A19ExactSplit.lean").read_text(encoding="utf-8")
    (typ,) = re.findall(r"^  have x1 : .+$", source, flags=re.MULTILINE)
    data = typ.strip().encode()
    require(hashlib.sha256(data).hexdigest() == SHA, "a19f task text changed")
    require(hashlib.sha256(b"goldbach\n" + data).hexdigest()[:24] == TASK,
            "a19f task ID mismatch")
    print(f"a19f SHA-256 {SHA}", flush=True)


def toolchain():
    manifest = json.loads((PROJECT / "lake-manifest.json").read_text(encoding="utf-8"))
    require(next(p["rev"] for p in manifest["packages"] if p["name"] == "mathlib")
            == MATHLIB, "unexpected Mathlib lock")
    # Prefer the already built sibling package tree when both local paths exist.
    local = ROOT.parent / "goldbach-local/lean-verified/lean-4.36.0-windows/bin/lean.exe"
    packages = ROOT.parent / "goldbach-work/lean/.lake/packages"
    env = os.environ.copy()
    if os.name == "nt" and local.is_file() and (packages / "mathlib").is_dir():
        env["LEAN_PATH"] = os.pathsep.join(str(p / ".lake/build/lib/lean")
                                           for p in sorted(packages.iterdir()) if p.is_dir())
        cmd = [str(local)]
    else:
        packages = PROJECT / ".lake/packages"
        cmd = ["lake", "env", "lean"]
    actual = run(["git", "-C", str(packages / "mathlib"), "rev-parse", "HEAD"])
    require(actual == MATHLIB, "wrong Mathlib checkout")
    version = run([*cmd, "--version"], cwd=PROJECT, env=env)
    require(re.search(r"\bversion 4\.36\.0\b", version), f"unexpected version {version}")
    print(version, "Mathlib", actual, flush=True)
    return cmd, env


def check_lean(file, cmd, env):
    src = file.read_text(encoding="utf-8")
    claimed = re.findall(r"^#print axioms (\w+)$", src, flags=re.MULTILINE)
    declared = re.findall(r"^(?:theorem|lemma) (\w+)\b", src, flags=re.MULTILINE)
    require(claimed and sorted(claimed) == sorted(declared),
            f"not all theorems audited in {file}")
    out = run([*cmd, str(file)], cwd=PROJECT, env=env)
    require(not re.search(r"warning:|error:|sorryAx", out), out)
    printed = re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", out)
    require([s.rsplit(".", 1)[-1] for s, _ in printed] == claimed,
            f"incomplete axiom report for {file}\n{out}")
    for name, dependencies in printed:
        require({ax.strip() for ax in dependencies.split(",")} <= STANDARD,
                f"unexpected axioms for {name}: {dependencies}")
    print(f"{file.name} passed, {len(printed)} axiom reports checked", flush=True)


if __name__ == "__main__":
    check_statement()
    for script in ("check_moments.py", "check_long.py", "check_level.py", "check_odd.py",
                   "check_switch.py"):
        print(run([sys.executable, "-B", str(HERE / script)]), flush=True)
    lean, environment = toolchain()
    for filename in ("MixedMoment.lean", "A19ExactSplit.lean", "LongFactor.lean",
                     "SixFactors.lean", "LevelPower.lean", "OddDivisors.lean",
                     "RangeBounds.lean", "SwitchBounds.lean"):
        check_lean(HERE / filename, lean, environment)
