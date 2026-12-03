"""Replay the archived reduction with GRH as an explicit argument."""

from pathlib import Path
import re
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]
ARCHIVE = ROOT / "handoff" / "verified" / "Task2BDMidIntegratedReceipt.lean"
THEOREM = "goldbachCut2BDFromWideRemainingLargeRows"
PERMITTED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}


def conditional_source() -> str:
    source = ARCHIVE.read_text(encoding="utf-8")
    substitutions = (
        ("import Main\n", ""),
        ("private theorem task2BDPinnedGRH : Goldbach.GRH := LFunction_eq_zero_re\n\n", ""),
        (f"theorem {THEOREM} (h :", f"theorem {THEOREM} (hGRH : Goldbach.GRH)\n    (h :"),
        ("receipt_of_wide_remaining_large_prime_shift_bound task2BDPinnedGRH h",
         "receipt_of_wide_remaining_large_prime_shift_bound hGRH h"),
    )
    for original, replacement in substitutions:
        if source.count(original) != 1:
            raise ValueError(f"Expected one archived occurrence of {original.strip()!r}.")
        source = source.replace(original, replacement)
    return f"{source}\n#print axioms {THEOREM}\n"


def main() -> int:
    result = subprocess.run(
        ["lake", "env", "lean", "--stdin"],
        cwd=ROOT / "lean",
        input=conditional_source().encode("utf-8"),
        stdout=subprocess.PIPE,
        stderr=subprocess.STDOUT,
        check=False,
    )
    sys.stdout.buffer.write(result.stdout)
    if result.returncode:
        return result.returncode
    audit = re.search(rf"'{THEOREM}' depends on axioms: \[([^]]*)\]", result.stdout.decode("utf-8"))
    if audit is None or set(audit[1].replace(",", " ").split()) - PERMITTED_AXIOMS:
        print("The reduction did not return the expected Lean axiom audit.", file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
