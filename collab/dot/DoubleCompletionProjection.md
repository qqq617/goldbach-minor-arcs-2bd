# Finite verification of the two completed variables

`DoubleCompletionProjection.lean` gives finite interfaces for the first-box double completion and the large-`gcd(h,g)` projection. It is independent of the frozen theorem.

* `left_projection`, `right_projection`, `double_projection`: for a prime `p`, extend the unit-unit table `e_p(k/(u r))` by zero. Averaging over one coordinate gives `1_{k=0}-1/p` if the other coordinate remains a unit, and zero otherwise. Averaging over both gives `(1-1/p)(1_{k=0}-1/p)`. These statements include `k=0` and all zero rows/columns.
* `center_mask`, `centered_localTable`: subtract both conditional averages and add their joint average. The exact two-frequency additive transform is the original one if both frequencies are units, and zero otherwise. `both_unit` gives the pointwise rank-three kernel by scaling its two unit variables, while `one_frequency_zero` separately verifies the complete zero-frequency boundary.
* `crt_phase`, `crt_unit_phase`: the additive phase factors with the inverse multipliers on the two CRT sides; this also applies to the inverse-product phase. Each CRT side may be composite.
* `release_bijective`, `release_residue`: for `Q=D W`, `g=m g'`, and coprime `D,W` and `m,W`, the map from `(ell mod Q,j)` to `(ell mod D,m ell.val + W j)`, with `j` ranging over all integers, is a bijection with target `(ell mod D, integer)`. Also `d+g'*(m ell.val+W j)=d+g*ell.val mod W`. Thus changing the outer congruence from `g` to `g/m` preserves the physical residue on the complementary CRT side and keeps exactly the coordinate to average on the `D` side.

From the repository's `lean/` with the pinned Lean and Mathlib:
```sh
lake env lean -DwarningAsError=true ../collab/dot/DoubleCompletionProjection.lean
```
14 declarations are audited with `#print axioms`, yielding only `propext`, `Classical.choice`, and `Quot.sound` where needed. This verifies finite identities and the physical residue bijection; Poisson summation, the original weight passage, the signed estimate, and the final theorem are not formalized here.
