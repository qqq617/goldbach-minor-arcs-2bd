# Finite verification of the primitive first-box rank drop

`PrimitiveRankTwoCore.lean` verifies the finite core of
[the primitive rank-two reduction](2026-12-16-first-box-double-rank-two-core.md)
for `Q=d*s*t` with pairwise coprime primes. It uses genuine unit types even over a composite modulus.

* `first_box_primitive_rank_drop` retains arbitrary complex coefficient tables for the two signed variables. For (k=a t-b s), it changes variables to (x=w/(v r)), where (w) is the unit multiplier (in the application (A h n)). The two Fourier factors have phases (-a t x) and (+b s x), and the primitive rank-two parameter remains (w/x). It proves that the zero (a,b) entries may be restored when the sum is projected. These entries are **not** restored in an unprojected identity.
* `prim3_kl3_nonunit_atom` kills any rank-three atom with (k=0) in one CRT component, including the (d)-resonant atoms. `prim3_restore_omitted` restores arbitrary families of atoms killed by the linear projector.
* `prim3_kl2_unit_product` verifies the product of the three local primitive factors. At a prime (p), its local subtraction is exactly (1/(p-1)), since the unnormalized complete unit sum of the local rank-two kernel is 1. The local argument includes the **square** of the inverse complementary modulus; the analogous rank-three factor has the **cube**.
* The projector is the product of mean-zero projectors on the three unit coordinates. A character orthogonal to the local constant is left unchanged, while the constant component is removed. The Lean proofs work directly with the averages rather than assuming a choice of multiplicative character basis.

From the repository's `lean/`, with the pinned Lean and Mathlib:
```sh
src="$(realpath ../collab/dot)"
build="$(mktemp -d)"
deps="$(lake env printenv LEAN_PATH)"
LEAN_PATH="$build:$deps" lake env lean -DwarningAsError=true --root="$src" \
  -o "$build/DoubleCompletionProjection.olean" "$src/DoubleCompletionProjection.lean"
LEAN_PATH="$build:$deps" lake env lean -DwarningAsError=true --root="$src" \
  -o "$build/PrimitiveRankTwoCore.olean" "$src/PrimitiveRankTwoCore.lean"
```
All 15 axiom audits report only `propext`, `Classical.choice`, and `Quot.sound`. This is the exact finite identity before Poisson and short-coordinate localization; it does not prove the signed contribution from varying right-prime pairs is small.
