# First-box Type I: the zero left Poisson mode after the high-pass projection

Status: short annex to the independent translated-cap rerun [b7478997](2026-12-17-first-box-type-i-highpass-left-axis.md). After paying its complete additive left axis, also pay the integer \(j=0\) mode of the smooth short-\(\ell\) Poisson completion. This is before the optional further determinant/product masks, not a bound on \(j=0\) under an arbitrary signed submask. The actual nonzero-\(j\), nonzero-left-frequency term is open.

Fix a frozen mode and its real/color expansion. At fixed \(u,R\), let \(F_u(z)\) be the full right-average signed function after the distinct original denominators, distinct right residues and exact rational-zero deletion, but before the near-determinant, large raw gcd and short-product-ratio cuts. Write its finite additive expansion
\[
                 F_u(z)=\sum_{\gamma\bmod u}C_\gamma e_u(z\gamma).
\]
The complete additive projection in b7478997 pays \(C_0\) with weight \(L_u=\sum_\ell\omega(\ell/P)\). The remaining exact \(\ell\) weighting for \(\gamma\ne0\) is, with the original \(a=-A\overline{\delta\rho}\) a unit at \(u\),
\[
 \sum_\ell\omega(\ell/P)e_u(a\gamma\bar\ell)
  =\frac Pu\sum_{j\in\mathbb Z}\widehat\omega(jP/u)S_u(j,a\gamma).
\]
The support of \(\omega(\ell/P)\) is in \(0<\ell<u\) on the frame, and the Fourier convention here is the one of ecff2cf2. At \(j=0\) the unit Ramanujan sum is \(-1\) for every \(\gamma\ne0\). Thus the **whole signed** zero Poisson mode is exactly
\[
             \frac Pu\,\widehat\omega(0)\,[C_0-F_u(0)] .
\]
This is a different zero from the already removed additive left frequency \(\gamma=0\); it does not assert \(\widehat\omega(0)=0\).

The actual absolute \(C_0\) bound in b7478997 holds with weight \(O(P)\), so its contribution here has an additional \(1/u\) allowance. For \(F_u(0)\) with weight \(P/u\), use the exact same subtractions at \(z=0\) as in that proof: bound the unmasked real denominator polynomial by \(O(T^4+B^2)\); its \(z=0,y\ne0\) row and its joint origin have the already proved right ratios \(\rho V/N\) and \(\rho V/(NH^2)\). The repeated right residues at \(z=0\) have ratio \(\rho^2H^2/N\) via the exact color pair bound. \(B^2\) uses the original absolute congruence count with row mass \(\ll NP\) (or the stronger single-row count here); the exact rational-zero cleanup is likewise already covered. Thus the worst listed exponent in the normalized \(W_\rho\) contribution is \(-.003465\), with the previous divisor/mode/harmonic losses. In particular no large joint origin is hidden in \(F_u(0)\); the high-pass cap was necessary for this step.

Choose the subtraction order on the surviving colored mixed term: first remove the whole additive \(\gamma=0\) part, then the whole integer \(j=0\) part on \(\gamma\ne0\), and only then any optional narrower masks. Schwartz tails allow \(0<|j|\ll_* F\) with \(F=N/P\), or an \(A^\epsilon\) aperture about it with sufficiently small \(\epsilon\); nonzero multiples of \(u\) are in the tail and negligible against polynomial-height tuple counts. On optional masks the remaining nonzero \(j\)'s alone have the same absolute Weil completion bound as before, since their smooth total mass after \(P/u\) normalization is \(O_*(1)\). No claim is made that their signs already give the generic cancellation.

[Exact arithmetic checker](check-first-box-type-i-highpass-poisson-zero.py).
