"""Offline checks for shift_gram, invoked from any directory with python -B."""
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
LEAN = ROOT / "lean"
TASK = "2bd15430729e9a2871658f33"
FROZEN = "3ec14b8982fffac262e2a4881fb61eafe37b483f5cbd72d8da82f6041e637ade"
DECL = "e4e6e9256ddc160875760bb0ffdf16662b835f2fdcd2711bffb2d9d10d2b9e5d"
MATHLIB = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
COMMIT = "611c117bfaf7b7ae1cfcf246ce6fba31e8f509e9"
ALLOWED = {"propext", "Classical.choice", "Quot.sound"}


def require(valid, details):
    if not valid:
        raise ValueError(details)


def run(args, cwd=HERE, env=None):
    result = subprocess.run(args, cwd=cwd, env=env, encoding="utf-8",
                            errors="replace", stdout=subprocess.PIPE,
                            stderr=subprocess.STDOUT)
    require(result.returncode == 0, f"exit {result.returncode} {args}\n{result.stdout}")
    return result.stdout.strip()


def lock():
    data = (ROOT / "handoff/frozen-statement.txt").read_bytes()
    decl = (LEAN / f"Conjectures/Cuts/Task{TASK}.lean").read_bytes().splitlines()[2]
    require(sha256(data).hexdigest() == FROZEN, "frozen type differs from docs/reproduce")
    require(sha256(decl).hexdigest() == DECL, "declaration differs from docs/reproduce")
    require(sha256(b"goldbach\n" + data).hexdigest()[:24] == TASK, "task ID mismatch")
    print(f"Task{TASK} frozen type and declaration verified", flush=True)
    manifest = json.loads((LEAN / "lake-manifest.json").read_text(encoding="utf-8"))
    require(next(p["rev"] for p in manifest["packages"] if p["name"] == "mathlib")
            == MATHLIB, "Mathlib lock mismatch")
    env = os.environ.copy()
    sibling = ROOT.parent / "goldbach-work/lean/.lake/packages"
    exe = ROOT.parent / "goldbach-local/lean-verified/lean-4.36.0-windows/bin/lean.exe"
    if os.name == "nt" and exe.is_file() and (sibling / "mathlib").is_dir():
        packages = sibling
        cmd = [str(exe)]
        env["LEAN_PATH"] = os.pathsep.join(
            str(p / ".lake/build/lib/lean") for p in sorted(packages.iterdir()) if p.is_dir()
        )
    else:
        packages = LEAN / ".lake/packages"
        cmd = ["lake", "env", "lean"]
    revision = run(["git", "-C", str(packages / "mathlib"), "rev-parse", "HEAD"])
    require(revision == MATHLIB, "Mathlib checkout mismatch")
    version = run([*cmd, "--version"], cwd=LEAN, env=env)
    require(re.search(r"\bversion 4\.36\.0\b", version) and COMMIT in version, version)
    print(version, "\nMathlib", revision, flush=True)
    return cmd, env


def audit(filename, cmd, env):
    text = filename.read_text(encoding="utf-8")
    names = re.findall(r"^(?:theorem|lemma) (\w+)\b", text, re.M)
    printed = re.findall(r"^#print axioms (\w+)$", text, re.M)
    require(names and sorted(names) == sorted(printed), f"missing axiom checks {filename}")
    output = run([*cmd, str(filename)], cwd=LEAN, env=env)
    require(not re.search(r"\b(?:error|warning)(?:\(|:)|sorryAx", output), output)
    rows = re.findall(r"'([^']+)' depends on axioms:\s*\[([^\]]*)\]", output)
    require([s.rsplit(".", 1)[-1] for s, _ in rows] == printed, output)
    for name, axioms in rows:
        require({x.strip() for x in axioms.split(",")} <= ALLOWED, (name, axioms))
    print(f"{filename.name} OK, {len(rows)} axiom reports", flush=True)
    return len(rows)


def links():
    local = set()
    for md in HERE.glob("*.md"):
        for target in re.findall(r"\]\(([^)\s]+)\)", md.read_text(encoding="utf-8")):
            if not target.startswith(("https:", "http:", "#")):
                local.add((HERE / target.split("#", 1)[0]).resolve())
    require(all(p.is_file() for p in local), [str(p) for p in local if not p.is_file()])
    print(f"Local link targets verified: {len(local)}", flush=True)


if __name__ == "__main__":
    command, environment = lock()
    links()
    for script in sorted(HERE.glob("check_*.py")):
        print(script.name, flush=True)
        print(run([sys.executable, "-X", "utf8", "-B", str(script)]), flush=True)
    total = sum(audit(file, command, environment) for file in sorted(HERE.glob("*.lean")))
    require(total > 0, "no local Lean files")
    print(f"OK, {total} local lemmas checked. Analytic estimates remain on paper.")
