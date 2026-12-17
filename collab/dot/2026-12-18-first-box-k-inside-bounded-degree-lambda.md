# Bounded-degree Fourier couplings in the true \(k\)-inside centered square

Use the full centered physical \(\mathcal Q_K\) of 91e84842 and its whole left-Haar proof 37c977d5, before any previously separate literal overlap or physical lift masks. This gives an exact bounded-degree cut in the **left \(p\)-centered Fourier term**, not an estimate for the generic dense cross \(\lambda,\lambda'\) covariance.

## 1. Exact Fourier shape and the extension convention

For each genuine outer row \(\rho=(\ell,u,p)\), let \(S_\tau(\rho)\) denote the entire physical right-centered AP packet in the variable \(a\equiv\tau\pmod u\), including the original left \(d\), right \(r\), and real arch weights, but not the extracted \(K\). Use the algebraically defined arguments \(dp a-Ag\) for every integer \(a\). The actual row is \(S_{\tau_p}\), with
\[
                    \tau_p=-A\overline{\ell p}\pmod u,
\]
a genuine unit. Thus **one may include the algebraically defined packet \(S_0\)** when computing the Fourier transform; this does not change \(S_{\tau_p}\). With this convention the matching Haar term is the one averaged over all residues, including \(\tau=0\), rather than just the unit-restricted Haar term. The proof in 37c977d5 bounded this full-residue positive average explicitly by enlarging the unit sum before Parseval. In particular adding that harmless sector is exact in the split below and does not claim equality with the former unit-only principal term.

Set \(Z_\lambda(\rho)=\sum_{\tau\bmod u}S_\tau(\rho)e_u(\lambda\tau)\), so Fourier inversion and Parseval give exactly
\[
 |S_{\tau_p}|^2=
 \frac{1}{u^2}\sum_{\lambda,\lambda'\bmod u}
 Z_\lambda\overline{Z_{\lambda'}}\,
 e_u\!\big((\lambda'-\lambda)\tau_p\big),\qquad
 \frac1u\sum_\tau |S_\tau|^2=\frac1{u^2}\sum_\lambda |Z_\lambda|^2.
\]
The first identity retains the **actual inverse \(p\)-phase** in \(\tau_p\). The terms \(\lambda\ne\lambda'\) are the centered complement to the complete Haar average. With the whole-residue convention, the \(a\)-Poisson in 37c977d5 applies without a hidden restriction \(u\nmid a\) and gives \(Z_0=0\). Alternatively one may zero-pad \(S_0\) and work with the unit-only convention, with the same Schur argument but **without** asserting \(Z_0=0\) in that convention.

## 2. Uniform degree cut on actual row packets

For each outer row \(\rho\), take any selector \(m_\rho(\lambda,\lambda')\) supported on \(\lambda\ne\lambda'\) whose absolute row sums and column sums are at most \(D\), uniformly. It may depend on the actual outer \(\ell,u,p\), on \(K\), on the two projected frequency labels and on fixed real modes. It must not see the AP \(d,a\) or the right-prime summands **inside** either \(Z\). This is what makes it an actual Schur cut on the present signed covariance. If it is a simple indicator, this condition is the uniform two-sided degree of its bipartite frequency graph.

For this exact signed sector the triangle inequality and the row and column degree bounds (or Schur's test) give
\[
\left|\frac1{u^2}\sum_{\lambda,\lambda'} m_\rho(\lambda,\lambda')
 Z_\lambda\overline{Z_{\lambda'}}e_u((\lambda'-\lambda)\tau_p)\right|
  \ \le\ \frac{D}{u^2}\sum_\lambda |Z_\lambda|^2.
\]
Thus after the genuine outer weights and \(K^2\), 37c977d5 bounds the normalized sector by
\[
                      O_\epsilon(A^\epsilon\,D F K/N).
\]
The frequency projection \(\lambda\mapsto b_\lambda(r)\) and each entire right/AP packet are unchanged. The two actual inverse signs have been retained up to this absolute majorant. This is a bound on the selected term in the exact expansion, not on the complementary wide term.

For example either of the following is strictly payable at \(K\lesssim H\):
* \(0<|\lambda-\lambda'|_u\le A^{.1095}\), where \(|\cdot|_u\) denotes centered residue distance. The two degrees are \(O(A^{.1095})\), so the worst exponent is \(-.000080\). One may multiply the difference by a unit depending on the outer row (including \(\tau_p\)) or replace the centered interval by any allowed set of the same cardinality.
* A prescribed bounded-height ratio \(v\lambda=w\lambda'\pmod u\), where nonzero integers \(v,w\) have \(\max(|v|,|w|)\le A^{.0547}\). Both projected frequencies here are nonzero, and \(v,w\) are units at \(u\). Degree is \(O(A^{.1094})\) by counting the ordered solutions for a fixed endpoint, including both signs. The worst exponent is \(-.000180\). Exact \(\lambda=\lambda'\) is separately Haar as above.

A finite combination in this same frequency chart with disjoint attribution is permissible if the sum of the two-sided degrees has the stated bound. This does not permit combining with unrelated physical close-lift, wide gcd, Ramanujan or \(k=k'\) masks, since those generally do not act on whole frequency packets.

The generic \(\lambda\ne\lambda'\) support has degree about \(N\), far beyond this estimate. In that support the actual factor \(e_u((\lambda'-\lambda)\tau_p)\) and the common right-prime structure are still needed for cancellation.

[Exact arithmetic checker](check_first_box_k_inside_bounded_degree_lambda.py).
