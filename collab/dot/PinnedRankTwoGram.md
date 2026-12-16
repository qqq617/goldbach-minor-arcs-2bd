# Exact pinned right-prime transform

PinnedRankTwoGram.lean verifies the **individually fixed** \(w,w'\) transform used in §4 of
[the right-kernel Gram handoff](2026-12-16-first-box-double-dg-right-gram.md)
at ae99ac6. It deliberately does not sum over a common \(w\)-coordinate.

For prime \(p\), units \(\alpha,\beta\) and nonzero additive twist \(\Omega\),
\[
 \sum_m e_p(\Omega m)\mathrm{Kl}_{2,p}(\alpha m)
     \overline{\mathrm{Kl}_{2,p}(\beta m)}
 =p\left(e_p(-(\alpha+\beta)/\Omega)
             \mathrm{Kl}_{2,p}(\alpha\beta/\Omega^2)-1\right).
\]
pinned_nonzero_twist verifies this by exact additive orthogonality, inversion and affine reindexing; the omitted point is exactly the \(-1\). pinned_zero_twist gives \(p^2 1_{\alpha=\beta}-p\), including \(m=0\). single_complete verifies the individual Fourier coefficient, and the three principal theorems give the exact one- or two-sided corrections when a pinned coordinate is the constant \(1/(p-1)\).

Use the two clean local-import commands in [PrimeRankThreeGram.md](PrimeRankThreeGram.md), and the additional command in [TwistedRankThreeGram.md](TwistedRankThreeGram.md). Then, in the same shell:

    LEAN_PATH="$build:$deps" lake env lean -DwarningAsError=true --root="$src" \
      -o "$build/PinnedRankTwoGram.olean" "$src/PinnedRankTwoGram.lean"

Six axiom audits report only standard Lean/Mathlib axioms. The analytic short windows, right-pair count and remaining signed bound are not formalized.
