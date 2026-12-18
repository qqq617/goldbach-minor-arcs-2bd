# The whole singly raised original-AP one-axis Maaß comparison by \(4,4,2\)

**Scope.** In [AP complete], use the original full AP positive \(u\)-comparison and its exact nonzero one-right-prime axis \(k_{\rm d}=b\kappa\). Take the geometric inclusion-exclusion term at the **actual** singly raised level \(L'=Q_4 d_0\), \(d_0\mid Q_4/b\) one true right prime, and its full-new Maaß source with \(\kappa\) unit at \(Q_4\). Both \(\kappa\) and \(n\) are the originals, before any selector Fourier or digit Poisson, and the true original \(n\) is unit at all the right primes. This estimate covers all of that level's original dyads, including the simultaneous high-product part, and all four choices of the genuine marked prime. It replaces the need for case-by-case selector or digit frequency estimates at a singly raised level of this particular independent comparison. It makes no estimate for squarefree \(d_0=1\), the ordinary no-axis chart, or the signed \(\eta\)-offdiagonal in a different comparison.

## 1. Exact arrays, fixed-index fourth moment and positive Hölder

The true normalized \(W_b\) cusp action is a unit scalar on the genuine full-new representation, since \(b\parallel L'\) and the other prime is the one that is squared. Thus after splitting signs and taking the actual complex arch test (bounded by the usual envelope), work in the common harmonic measure \(w_f=|R_f(1)|^2\) at \(\infty\), with at most unit scalars from the other cusp and parity. The positive spectral height cutoff can be taken at \(A^\epsilon\) with arbitrary negative-power tails as in [AP complete] and its predecessors. Its exceptional small-\(Z\) factor remains the same original nonzero-dyad factor. We only use ordinary spectral sieves with the subpower height factor; no special treatment of a possible exceptional source at the elevated level is assumed.

Apply the outside-level inverse Hecke identity to the original fixed \(A\):
\[
 R_{f|\mathfrak c}(A n)=\sum_{a_A\mid(A,n)}
       \mu(a_A)\lambda_f(A/a_A)R_{f|\mathfrak c}(n/a_A).
\]
At every true level in question \((A,L')=1\), since all its primes are original right primes. Fix a possible \(a_A\) and the exact coefficient array \(\beta\) on \(n/a_A\), restricted by the original divisibility and dyad; this is a genuine shortening of the second length, with no increase of its coefficient norm. Keep \(\lambda_f(A/a_A)\) as a separate factor. The other two functions of \(f\) are
\[
 U_f=\sum_{|\kappa|\asymp K}\alpha_\kappa\lambda_f(|\kappa|),\qquad
 V_f=\sum_{|n|\asymp Y,\ a_A\mid n}\beta_n\lambda_f(|n|/a_A).
\]
Their independence is literal at fixed right labels, signed dyads and common real modes. In [AP complete](3), the left envelope depends on \(u/B,k_{\rm d}N/(BD^4),\ell_{\rm d}G/D^2\) and the paired hats depend on \(u/B,h_1/H,h_2/H\). The only finite first gate is \(a b\kappa+\ell_{\rm d}rr'\equiv0\bmod pp'\), and the only finite second gate is \(n=h_1q_2-h_2q_1\) with the actual original digit units. The arch is \(Z/Z_0=c\sqrt{(|\kappa|/K)(|n|/Y)}/(u/B)\) on compact normalized dyads, with a harmless fixed-scale \(c\). Solve for \(u/B\) as a smooth function of \(Z/Z_0,|\kappa|/K,|n|/Y\); compact Fourier separation in those normalized variables, in \(\ell_{\rm d}G/D^2,h_i/H\), keeps \(Z\) in the one-variable Bessel test. With the original hats' Schwartz tails, all fixed derivatives needed here give summable mode costs. At each such fixed mode the \(\alpha_\kappa\) coefficient sums only \(\ell_{\rm d}\) under the first selector, and \(\beta_n\) sums only the signed \(h_i\) under the second equality. The additional divisor \(a_A\mid n\) below is only a second-index selection. Thus neither arithmetic table, and neither of the three positive spectral arrays, depends on the other column's index or on the form after separation. No arbitrary already signed mode or digit mask is commuted with this separation. In a fixed sign/parity the scalar in the geometric spectral expression is bounded by its original arch maximum before this norm, so Hölder in the positive measure \(w_f\) gives
\[
 \left|\sum_f(\text{arch/scalar})\,w_f\lambda_f(A/a_A)U_f\overline{V_f}\right|
 \ \ll_*\ (1+Z^{-2\theta})\,
       \|\lambda_f(A/a_A)\|_{L^4(w_f)}
       \|U_f\|_{L^4(w_f)}\|V_f\|_{L^2(w_f)},\qquad \theta=7/64 .       \tag{1}
\]
No cancellation across a signed spectral subset is used; this is the actual whole newsource. The three positive factors are as follows.

* **Fixed-index fourth.** For \(A_0=A/a_A\), the exact unramified Hecke identity is \(\lambda_f(A_0)^2=\sum_{d\mid A_0}\lambda_f(A_0^2/d^2)\). By divisor-level Cauchy, use the **ordinary normalized fixed-index spectral square** (Pascadi Lemma G, at \(\infty\), the same one cited in [295] §1) at the positive integer \(A_0^2/d^2\). It is unit at \(L'\); in particular there is no \(\sqrt{(A_0^2/d^2,L')}\) cost. Its squared-index factor is \(1+\sqrt{A_0^2/d^2}/L'\le1+A/L'\); the \(L^4\)-norm is at most \(O_*((1+A/L')^{1/4})\). This uses no pointwise \(A^\theta\) estimate.
* **First array fourth.** Expand \(U_f^2\) by the exact Hecke product \(\lambda_f(m_1)\lambda_f(m_2)=\sum_{d\mid(m_1,m_2)}\lambda_f(m_1m_2/d^2)\) at the original positive absolute \(|\kappa|\) indices, which are right-unit. For a fixed divisor \(d\), an output has divisor-level factorizations, and its coefficient squared norm is \(\ll_*(\sum_{d\mid m}|\alpha_m|^2)^2\). The divisor sum in the combined array also costs only a divisor bound: for a fixed output \(j\), its admissible \(d\)'s may be bounded by triangle followed by the equivalent divisor-energy Cauchy, or individually use the sieve and sum \(\sum_d\sum_{d\mid m}|\alpha_m|^2\ll_*\|\alpha\|_2^2\). The latter is valid even though \(d\) need not divide the output \(j\), and avoids a false bound on its multiplicity at fixed \(j\). Apply the ordinary product-coefficient sieve at the actual level \(L'\), with \(J\le K^2\), separately to this finite divisor decomposition. Hence \(\|U_f\|_{L^4(w_f)}\ll_*\|\alpha\|_2(1+K^2/L')^{1/4}\). Both signs of \(\kappa\) can be split before bounding; if a parity scalar changes, its modulus is one. This bound respects the sparse first coefficient table, not an unrestricted replacement.
* **Second array square.** The actual shortened second length is \(\ll_*Y/a_A\le L_n=HD^2\ll_*D^3<L'\), with the usual ordinary normalized spectral sieve. Thus \(\|V_f\|_{L^2(w_f)}\ll_*\|\beta\|_2\). Retaining its finite arithmetic restrictions costs nothing in this positive coefficient norm.

## 2. The original arch and exact worst ratio

The positive dyad first and second envelopes from [AP complete] are precisely
\[
 \|\alpha\|_2^2\ll_*\min(K,(K+D^2)/G),\qquad
 \|\beta\|_2^2\ll_*\min(Y,H(1+Y/D^2)).
\]
They are pre-Hecke counts, so they also upper-bound the shortened second column. As in [AP complete] §§2–3, \(Z^2\asymp_*(K/L_\kappa)(Y/L_n)\), \(L_\kappa=B D^3/N,\ L_n=H D^2\). Above \(D^2\), each norm normalized against \(L_\kappa/G,\ H^2\) has the positive power \(1/2-\theta\) after the corresponding small-\(Z\) factor. Below \(D^2\), its maximum after charging the original arch is \((D^2/L_\kappa)^{1/2-\theta}G^\theta\) or \(H^{-1/2}(D^2)^\theta\), both strict on the original frame (worst \(-.0562371875,-.04234796875\)). The two new moment penalties only increase in \(A\) or \(K\) and can be bounded by their full scales after this arch absorption. The \(a_A\mid A\) sum costs divisor-level. The actual sign phases, outside fixed-mode weights and smooth tails cost only the same subpower allowance as the full-AP comparison.

It follows that the relative bound to \(N^2D^4/P\) is
\[
 \ll_* B_{\rm AP}(1+A/L')^{1/4}
                  (1+L_\kappa^2/L')^{1/4},
 \qquad B_{\rm AP}=\frac{P H D\sqrt{BG}}{N^{3/2}}.
\]
Here the outside complete factor \(NG/\sqrt b\) is unchanged, and there is no \(\eta\)-diagonal \(1/e\) factor or hidden \(E\)-count. For \(L'\asymp_* D^5\) the maximum exact exponent on the 32 correlated frame corners is **\(-.002095\)**. In particular \(1+A/L'\) was not replaced by 1 where \(5\log_A D<1\); its positive excess may reach \(+.000925\) before the fourth root. The first product-square excess may reach \(+.105385\) before its fourth root. Choosing tail/mode allowances smaller than the strict margin proves the whole stated level. The same Hölder bound on the squarefree level has positive worst exponent \(+.097860\), so makes no claim there.

[AP complete]: first-box-primal-V-same-mark-original-ap-complete.md (7eb06280)
[295]: https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/295-two-cusp-product.md
[Pascadi Lemma G and Lemma H]: https://arxiv.org/html/2404.04239#S3.SS4
[Correlated-corner check](check-first-box-primal-v-same-mark-original-ap-single-raise-holder.py).
