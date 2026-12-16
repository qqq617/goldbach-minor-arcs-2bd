# Lean check of the triple-centered physical transform

This checks the finite rank-two transform from
[the triple-centered hyperbola reduction](2026-12-16-first-box-triple-centered-hyperbola.md)
at e751bc2 / 47ba2c1; it does not claim a new analytic estimate.

For prime \(p\) and unit \(\mu\), both additive transforms are unnormalized. The exact forward transform of the primitive table
\[
  1_{hn\ne0}\bigl(\operatorname{Kl}_{2,p}(\mu h n)-1/(p-1)\bigr)
\]
is
\[
 p^2 1_{ab\ne0}\bigl(1_{ab=\mu}-1/(p-1)\bigr).
\]
transform_centeredCurve proves the reverse finite formula by parametrizing the unit hyperbola with one unit. freq_involution proves two-axis Fourier inversion with its \(p^2\) normalization. transform_formula gives the forward formula above, with exact zeros on both axes. The proofs include \(p=2\).

local_crt_resonance checks that with the two arguments \(-v q,-w q\), the equality to \(A x^{-1} q^2\) is exactly \(x v w=A\), for units \(x,q\). physical_rescale then checks \(u=g v,r=w\) turns it into \(xur=Ag\) over any commutative ring, in particular on a composite residue ring when \(g\) is a unit. Analytic Poisson, the short-quotient weight passage, and the needed signed asymptotic are not formalized here.

Use the two clean local-import commands in [PrimeRankThreeGram.md](PrimeRankThreeGram.md), then run in the same shell:

    LEAN_PATH="$build:$deps" lake env lean -DwarningAsError=true --root="$src" \
      -o "$build/TripleCenteredHyperbola.olean" "$src/TripleCenteredHyperbola.lean"

All eight #print axioms audits show only standard Lean/Mathlib axioms.
