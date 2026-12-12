"""Replay the exact low-modulus argument with the pinned imports, entirely locally."""

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
LEAN = ROOT / "lean"
ARCHIVE = ROOT / "handoff"
CACHE = LEAN / ".lake" / "low-moduli" / "replay"
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT / "scripts"))
from check_reduction import conditional_source, PERMITTED_AXIOMS

MATHLIB = "fc4f59e577feb1a4956671bc04ac18aaaf8cd842"
FROZEN = "3ec14b8982fffac262e2a4881fb61eafe37b483f5cbd72d8da82f6041e637ade"
TASK = "2bd15430729e9a2871658f33"
FINAL = "goldbachCut2BDFromArithmeticRows"
ORDER = """
LowGrowth LowWindows LowRows LowReduction
LowDual LowCollision LowModes LowEnergy LowInterval LowCompletion
LowShortBound LowShortRows LowCombined LowTailSieve LowTailGeometry
LowTailReindex LowTailBlock LowTailFinal LowUniform LowAbsolute
LowScales LowBounds LowConclusion
LowFree LowSpectral LowProjection LowSparse LowFrequency LowRamanujan LowArithmetic LowSupport
LowItem LowTransfer LowFrozen
""".split()


def require(ok, message):
    if not ok:
        raise RuntimeError(message)


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read(path):
    return path.read_text(encoding="utf-8")


def write(path, text):
    path.write_bytes(text.encode("utf-8"))


def verify_sources():
    for line in read(ARCHIVE / "SHA256SUMS.txt").splitlines():
        expected, name = line.split(maxsplit=1)
        require(digest((ARCHIVE / name).read_bytes()) == expected, "Archive mismatch in " + name)
    frozen = (ARCHIVE / "frozen-statement.txt").read_bytes()
    require(digest(frozen) == FROZEN, "Wrong frozen proposition")
    require(digest(b"goldbach\n" + frozen)[:24] == TASK, "Wrong task identifier")
    task_source = read(LEAN / "Conjectures" / "Cuts" / ("Task" + TASK + ".lean"))
    require(digest(task_source.splitlines()[2].encode()) ==
            "e4e6e9256ddc160875760bb0ffdf16662b835f2fdcd2711bffb2d9d10d2b9e5d",
            "Wrong frozen task declaration")
    base = (conditional_source() + "\n" +
            read(ARCHIVE / "verified" / "prime-product-frequencies.lean.inc") +
            "\n#print axioms GoldbachB13Mid.norm_longPrimeShiftPrefixDispersion_sq_le\n")
    sources = {"LowBase": base}
    bundle = ["import LowBase\n"]
    for name in ORDER:
        code = read(HERE / (name + ".lean"))
        deps = re.findall(r"^import (\S+)$", code, re.M)
        require(deps and set(deps) <= sources.keys(), "Invalid module order for " + name)
        require(not re.search(r"\b(sorry|admit|sorryAx|axiom|native_decide)\b", code),
                "Unexpected proof placeholder or trust extension in " + name)
        stripped = re.sub(r"^import \S+\n", "", code, flags=re.M)
        section = "Part" + name
        bundle.append(f"\nsection {section}\n{stripped}\nend {section}\n")
        sources[name] = code
    require(sources["LowFrozen"].count(f"\n    {frozen.decode()} := by\n") == 3,
            "Frozen conclusion is not copied literally")
    require(FINAL in sources["LowFrozen"], "Missing final theorem")
    return sources, "".join(bundle)


def run_text(args):
    return subprocess.check_output(args, cwd=LEAN, encoding="utf-8").strip()


def settings(args, sources):
    packages = args.packages.resolve()
    upstream = args.upstream.resolve()
    exe = args.lean if args.lean == "lean" else str(Path(args.lean).resolve())
    manifest = json.loads(read(LEAN / "lake-manifest.json"))
    revs = {p["name"]: p["rev"] for p in manifest["packages"]}
    require(revs["mathlib"] == MATHLIB, "Manifest no longer pins the expected mathlib")
    require(read(LEAN / "lean-toolchain").strip() == "leanprover/lean4:v4.36.0", "Unexpected toolchain")
    version = run_text([exe, "--version"])
    require("version 4.36.0," in version, "Need Lean 4.36.0, found " + version)
    actual = run_text(["git", "-C", str(packages / "mathlib"), "rev-parse", "HEAD"])
    require(actual == MATHLIB, "Unexpected mathlib checkout " + actual)
    imports = re.findall(r"^import (Conjectures\.\S+)", sources["LowBase"], re.M)
    require(len(imports) == 9, "Unexpected dependency list")
    inputs = {}
    for module in imports:
        suffix = Path(*module.split("."))
        obj = (upstream / suffix).with_suffix(".olean")
        require(obj.is_file(), "Missing upstream module " + str(obj))
        inputs[module] = digest((LEAN / suffix).with_suffix(".lean").read_bytes())
    libs = [packages / p / ".lake" / "build" / "lib" / "lean" for p in revs]
    require((packages / "mathlib" / ".lake/build/lib/lean/Mathlib.olean").is_file(),
            "Restore the locked Mathlib cache first")
    env = os.environ.copy()
    env["LEAN_PATH"] = os.pathsep.join(map(str, [CACHE, upstream, *libs]))
    print(version, "\nmathlib " + actual, flush=True)
    return exe, version, env, inputs


def audit(name, code, log, results):
    require("sorryAx" not in log and not re.search(r"declaration uses .*sorry", log),
            "Incomplete declaration in " + name)
    if name != "LowBase":
        require("warning:" not in log, f"Local warning in {name}.log")
    for decl in re.findall(r"^#print axioms (\S+)", code, re.M):
        match = re.search(rf"'{re.escape(decl)}' depends on axioms:\s*\[([^\]]*)\]", log)
        require(match, "Missing audit output for " + decl)
        axioms = set(match[1].replace(",", " ").split())
        require(axioms <= PERMITTED_AXIOMS, "Unexpected axiom in " + decl)
        results[decl] = sorted(axioms)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--lean", default="lean", help="path to the lean executable")
    parser.add_argument("--packages", type=Path, default=LEAN / ".lake/packages")
    parser.add_argument("--upstream", type=Path, default=LEAN / ".lake/build/lib/lean")
    parser.add_argument("--jobs", type=int, default=2)
    parser.add_argument("--sources-only", action="store_true", help="check inputs without invoking Lean")
    parser.add_argument("--separate", action="store_true", help="build each module independently")
    parser.add_argument("--reuse-base", action="store_true", help="reuse a previously audited conditional base")
    parser.add_argument("--resume", action="store_true", help="reuse individually checked modules with matching hashes")
    args = parser.parse_args()
    sources, bundle = verify_sources()
    print(f"Checked the archive, task ID, literal conclusion and {len(ORDER)} local sources.", flush=True)
    if args.sources_only:
        return
    exe, version, env, inputs = settings(args, sources)
    CACHE.mkdir(parents=True, exist_ok=True)
    audits = {}
    builds = sources if args.separate else {"LowBase": sources["LowBase"], "LowBundle": bundle}
    fingerprint = {"version": version, "mathlib": MATHLIB, "upstream_sources": inputs,
                   "base": digest(sources["LowBase"].encode())}
    stamps = {}
    for module, code in builds.items():
        obj = CACHE / (module + ".olean")
        path = CACHE / (module + ".lean")
        log = CACHE / (module + ".log")
        stamp = CACHE / ("base.json" if module == "LowBase" else module + ".verified.json")
        reuse = args.resume or (module == "LowBase" and args.reuse_base)
        key = dict(fingerprint)
        if module != "LowBase":
            deps = re.findall(r"^import (Low\w+)$", code, re.M)
            key.update(source=digest(code.encode()), imports={dep: stamps[dep] for dep in deps})
        if reuse and stamp.is_file() and obj.is_file() and log.is_file() and path.is_file() and read(path) == code:
            current = {**key, "object": digest(obj.read_bytes()), "log": digest(log.read_bytes())}
            if current == json.loads(read(stamp)):
                audit(module, code, read(log), audits)
                stamps[module] = digest(stamp.read_bytes())
                print(f"Reusing the audited {module}.olean.", flush=True)
                continue
        write(path, code)
        print("Checking " + path.name, flush=True)
        cmd = [exe, "-j", str(args.jobs), "-o", obj.name, path.name]
        with log.open("wb") as out:
            run = subprocess.run(cmd, env=env, cwd=CACHE, stdout=out, stderr=subprocess.STDOUT)
        transcript = read(log)
        if run.returncode:
            sys.stdout.buffer.write(transcript[-12000:].encode("utf-8"))
            raise SystemExit(f"Lean rejected {path.name}. Full log in {log}")
        audit(module, code, transcript, audits)
        write(stamp, json.dumps({**key, "object": digest(obj.read_bytes()),
                                 "log": digest(log.read_bytes())}, sort_keys=True) + "\n")
        stamps[module] = digest(stamp.read_bytes())
    require(FINAL in audits, "Missing frozen-conclusion audit")
    for key in ("rowMass_power_saving", "rowMass_moving_le", "rowMass_moving_saving",
                "movingCap_dominates", "wideRemainingRows_small_iff_movingHigh",
                "modeCap_dominates", "movingHighRows_sub_frequency_le",
                "wideRemainingRows_small_iff_highFrequency", "weighted_gcd_rows",
                "Low.highWave_arithmetic", "Low.effective_support", "wideRemainingRows_small_iff_arithmetic",
                "wideRemainingRows_sub_arithmetic_le", "row_replacement_saving", "weighted_replacement_saving"):
        require("GoldbachB13Mid." + key in audits, "Missing target " + key)
    report = {"task": "Conjectures.Cuts.Task" + TASK, "frozen_sha256": FROZEN,
              "mode": "separate" if args.separate else "bundle", **fingerprint,
              "source_sha256_lf": {name: digest(code.encode()) for name, code in sources.items()},
              "bundle_sha256": digest(bundle.encode()), "axioms": audits}
    target = CACHE / ("separate.json" if args.separate else "bundle.json")
    write(target, json.dumps(report, indent=2, sort_keys=True) + "\n")
    print(f"Passed {len(audits)} axiom audits. Report in {target}", flush=True)


if __name__ == "__main__":
    main()
