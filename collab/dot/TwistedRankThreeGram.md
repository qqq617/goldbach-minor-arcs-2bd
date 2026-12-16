# Additively twisted prime Gram, with unit holes

For a prime `p`, nonzero `b`, and arbitrary `a,c,d,ω` in `F_p`, `TwistedRankThreeGram.lean` verifies the exact unnormalized formula
```text
Σ_h e_p(ω h) Kl3(a h+c) overline(Kl3(b h+d))
 = p Σ_{v≠0, a+ωv≠0}
     Kl2(v) overline(Kl2(b v/(a+ωv)))
       e_p((c−a d/b)/v−d ω/b).
```
Expansion and additive orthogonality impose `b y=a x+ω`, where `x,y` are the two Fourier variables. Inverting `x` identifies the two genuine omitted poles and produces the displayed Möbius argument. The underlying `twisted_fourier_gram` works for arbitrary finite Fourier input functions. `two_affine_unit_omissions`, when both slopes are nonzero, removes the exact zero roots by inclusion-exclusion, including coincident roots.

After the two commands in [PrimeRankThreeGram.md](PrimeRankThreeGram.md), use the same shell variables to check this file:
```sh
LEAN_PATH="$build:$deps" lake env lean -DwarningAsError=true --root="$src" \
  -o "$build/TwistedRankThreeGram.olean" "$src/TwistedRankThreeGram.lean"
```
All three audits report only standard Lean/Mathlib axioms. This verifies the complete frequency identity needed *after* forming a shifted short-window correlation, not a short-window estimate. In particular the actual fixed-right-residue progression `h=h0+B j` has `j`-length `G`, well below the square-root length of the prime `d`; even a square-root estimate on the complete underlying rank-two correlation followed by ordinary completion would not save here.
