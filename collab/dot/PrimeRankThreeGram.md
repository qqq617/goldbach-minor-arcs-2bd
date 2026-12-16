# Exact complete prime Gram of the rank-three kernel

`PrimeRankThreeGram.lean` writes the unnormalized `Kl3` as the additive Fourier transform of the zero-extended function `w ↦ Kl2(w⁻¹)`. The resulting complete affine Gram is
```text
Σ_h Kl3(a h+c) overline(Kl3(b h+d))
 = p Σ_{v≠0} Kl2(v) overline(Kl2((b/a)v)) e_p((c-a d/b)/v).
```
Here `a,b` are nonzero in the prime field. For zero shifts the exact mixed full-period value is `p³ 1_{a=b}−p²−p`; restricting `h` to units subtracts one, because `Kl3(0)=1`. Thus the two pairs `(n,k),(n',k')`, all units, are matched by `n k=n'k'`, not by independent matching of their entries. `tensor_gram` factors the complete Gram after a CRT product decomposition.

Compile in a clean temporary Lean import directory, from the repository's `lean/`:
```sh
src="$(realpath ../collab/dot)"
build="$(mktemp -d)"
deps="$(lake env printenv LEAN_PATH)"
LEAN_PATH="$build:$deps" lake env lean -DwarningAsError=true --root="$src" \
  -o "$build/DoubleCompletionProjection.olean" "$src/DoubleCompletionProjection.lean"
LEAN_PATH="$build:$deps" lake env lean -DwarningAsError=true --root="$src" \
  -o "$build/PrimeRankThreeGram.olean" "$src/PrimeRankThreeGram.lean"
```
All seven audits give only standard Lean/Mathlib axioms. The equal-product diagonal, off-diagonal constants, and CRT tensoring are **complete-period** statements. They do not by themselves bound the actual short `h,n` windows or couple different right-prime pairs. The twist companion records the distinct local correlation after an additive completion.
