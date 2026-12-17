# First-box 56: exact AP Haar centering in the original signed digit-band norm

This is a signed original #517 result, not a row-absolute estimate. It uses the same **unmasked** real digit bands and Hilbert-space norm as [the shared-right digit-band comparison](2026-12-17-first-box-shared-right-digit-band.md), and keeps a literal original left-diagonal subtraction. Both actual AP waves can be replaced by their exact complete-unit mean-zero projections; the difference is power-small in that very norm. No earlier row-local gcd mask or signed rank/content mask is imported through these projections.

## 1. Exact orientation, real modes and table

In the retained type \(56\), let \(u,d\asymp N,\ p,r\asymp S\) be actual primes, \(u\ne d,\ p\ne r\), with \(u\equiv d\equiv t\pmod\ell\), \(\ell\asymp P\), \(P\ll N\ll S\), \(F=N/P\) and \(C=NS\). The original division and weights are those of [517 §2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md) and [the pre-row-absolute comparison](2026-12-17-first-box-pre-abs-double-centered-determinant.md), after the complete \(m\) mean and both mixed terms have been dealt with. Both original orientations \(u>d\) and \(u<d\) are summed **as signed terms**; the latter can be put back on its own original labels after the conjugate orientation swap. There are no arbitrary signs or row-dependent cutoffs in this step.

Use the notation of the exact m-residue \(m_0\), so that the raw real prefactor is
\[
  \frac{M w(\ell/P)}{\ell p r}\widehat\psi(kM/(\ell p r))
\]
and the phase is exactly
\[
 e(k m_0/(\ell p r))
  =e_\ell(A k\,\overline{t p r})\,
    e_p(A k\,\overline{\ell r u})\,
    e_r(A k\,\overline{\ell p d}).
 \tag{1}
\]
This follows directly from the three original congruences and the CRT. In particular the real phase that appears separately in the inverse-lift form of 517 is already incorporated into (1), and is not put into an independent \(u/N\) arch here. After the factor \(M/(P S^2)\) is extracted, the smooth real modes depend on \(\ell/P,p/S,r/S,k/K\) only, at a fixed common real digit band \(|k|\asymp K\), \(K\lesssim H A^{o(1)}\), \(k\ne0\). They separate the \(p,r\) weights and leave the original left weights independent of the opposite variable. Keeping the original marked-divisor support is a predicate on \(\ell\) alone; actual interval and product restrictions are handled in the already authorized original real separation. No extension to arbitrary extra row predicates depending jointly on \(u,d\) is claimed. All units at \(\ell,p,r\) are original units: \(u,d>\ell\), \(p,r>u,d\), the labels are true primes, \(p\ne r\), and \((A,\ell p r)=1\).

In a fixed real mode let \(U_t(p,r;k),D_t(p,r;k)\) be the true independent AP waves
\[
 U_t=\sum_{u\equiv t\;(\ell)}\alpha_u e_p(Ak\,\overline{\ell r u}),
 \qquad
 D_t=\sum_{d\equiv t\;(\ell)}\overline{\alpha_d} e_r(Ak\,\overline{\ell p d}).
 \tag{2}
\]
Other bounded role coefficients outside these left sums are denoted \(b_p,b_r\), with \(\ell\)-dependent scalar absorbed outside or in a uniformly bounded real mode. Complex weights on the two right roles need not be literal conjugates after separation. To keep the original distinct-left summation, set
\[
 L_t(p,r;k)=\sum_{u\equiv t\;(\ell)}
      \alpha_u\overline{\alpha_u}\,
       e_p(Ak\,\overline{\ell r u})e_r(Ak\,\overline{\ell p u}).
\]
Then the actual unmasked band table in the old comparison is exactly
\[
 F_{\ell,t}(k)=\sum_{p\ne r} b_p b_r\;e_\ell(Ak\,\overline{tpr})
                      (U_tD_t-L_t).
 \tag{3}
\]
The \(L_t\) is an explicit algebraic cancellation within (3), not a new compensated diagonal inserted into the original first square. It also applies with separate left role coefficients and the corresponding product on the diagonal.

Take both exact complete unit means
\[
          \bar U=\frac1{\varphi(\ell)}\sum_{t\bmod\ell}^{*}U_t,
       \qquad
          \bar D=\frac1{\varphi(\ell)}\sum_{t\bmod\ell}^{*}D_t .
 \tag{4}
\]
Since all true left labels are coprime to \(\ell\), each left label appears exactly once in (4), and the numerators are precisely the unrestricted true prime sums from (2). Use \(F^\circ\) given by (3) with \(U_tD_t\) replaced by \((U_t-\bar U)(D_t-\bar D)\), leaving **the very same** \(-L_t\) in place. In particular no positive covariance bound for the restored same-left table is being assumed.

## 2. Power-small difference in the same positive norm

Write \(\|X\|_W^2=\sum_{\ell,t,k}W(k/K)|X_{\ell,t}(k)|^2\), exactly the unmasked norm of [the preceding digit-band comparison](2026-12-17-first-box-shared-right-digit-band.md); \(W\) is fixed nonnegative smooth compact with support away from zero. Neither (3), (4), nor the next completion involves a hard original gcd selector inside this norm.

Fix \(\ell,k\) on the effective band. With \(p\) fixed, when completing the square in \(r\) for \(U_t\), the unit \(r\) modulo \(p\) has \(O(1)\) integer representatives in the actual \(r\) interval, since \(p\asymp S\). The permutation \(r\mapsto\bar r\bmod p\) is exact. The coefficient \(A k\bar\ell\) is a unit at \(p\), since \(0<|k|\ll H A^{o(1)}\ll p\). Distinct actual \(u\) in the interval below \(p\) give distinct \(\bar u\bmod p\). Hence finite Parseval (bounding the full additive completion after summing over the units) gives
\[
 \sum_{p,r,t}|U_t|^2\ll A^\epsilon S^2 N,\quad
 \sum_{p,r}|\bar U|^2\ll A^\epsilon S^2 N/P^2 .
 \tag{5}
\]
The first estimate uses each true prime \(u\) in just one \(t\); the second uses the complete numerator of (4) and \(\varphi(\ell)^{-1}\ll A^\epsilon/P\). Symmetrically (5) applies to \(D_t,\bar D\) by completing \(p^{-1}\) at fixed \(r\). These are positive completions in separate factors; no product of the actual two prime waves has been enlarged in a signed sum. Bounded outer \(b_p,b_r\) and the \(p=r\) exclusion are harmless in these positive upper bounds.

For a one-mean error \(F_{\ell,t}^{10}(k)\) (replace \(U_tD_t\) in (3) by \(U_t\bar D\)), Cauchy in the two original right labels gives
\[
 \sum_t |F_{\ell,t}^{10}(k)|^2
 \ll A^\epsilon
       \left(\sum_{p,r,t}|U_t|^2\right)
       \left(\sum_{p,r}|\bar D|^2\right)
 \ll A^\epsilon S^4N^2/P^2.
\]
Here the second factor is independent of \(t\), so only one sum over the \(t\)-fiber is present, and the chirp retains modulus one exactly. The same bound handles \(\bar U D_t\). For the double mean, the two last estimates of (5) and at most \(O(P)\) choices of \(t\) give \(\sum_t |F_{\ell,t}^{00}(k)|^2\ll A^\epsilon S^4N^2/P^3\). Thus
\[
 \|F-F^\circ\|_W^2
       \ll A^\epsilon K S^4N^2/P .
 \tag{6}
\]
After division by the precise squared target \(N^4S^4/(P^2K)\), the one-mean ratio is \(K^2P/N^2\); that of the double mean is \(K^2/N^2\). At the actual enclosing corners the maxima are respectively
\[
          2h+(q-\sigma)-2z=\sigma+3q-2\le-.012315,\qquad
          2h-2z\le-.274630.
\]
Cauchy with the same \(O(P^2K)\) scalar slots converts the error in the original signed band to linear relative \(K\sqrt P/N\), saving \(.0061575\) in exponent before arbitrary small losses. Since (6) is a Hilbert-space estimate, \(F\) and \(F^\circ\) give equivalent sufficient upper bounds in this global unmasked positive band. It does not assert equivalence for an independently signed masked sector of their expansions.

## 3. Exact linear identities and diagonal check

For a direct signed check in a one-mean term, restore the sum over complete unit \(t\) **after extracting the \(t\)-independent mean**. The remaining CRT phase combines:
\[
  \sum_{t\bmod\ell}^{*}e_\ell(Ak\,\overline{tpr})U_t
    =\sum_u\alpha_u e_{\ell p}(Ak\,\overline{u r}).
 \tag{7}
\]
The opposite inverse-r term is still in the outside mean rather than being ignored in (7). In the positive square of (7) one can complete \(r^{-1}\) modulo \(\ell p/(k,\ell p)\): this modulus has size at least \(P S/(H A^{o(1)})\gg N,S\) in the actual boxes, so both original intervals inject, and the original \(u,r\) are units there. Finite additive completion gives \(O(A^\epsilon P S N)\) at fixed \(\ell,p,k\). Combining with the other mean's actual square completion in (5) reproduces \(K\sqrt P/N\). No unit condition on \(k\) modulo \(\ell\) is needed.

For the double mean, \(\sum_t^*e_\ell(Ak\,\overline{tpr})=c_\ell(k)\), because \(A,p,r\) are actual units at \(\ell\). The exact divisor formula \(c_\ell(k)=\sum_{v\mid(\ell,k)}v\mu(\ell/v)\) gives \(\sum_{0<|k|\ll K}|c_\ell(k)|\ll A^\epsilon K\): each \(v\) has \(O(K/v)\) nonzero multiples (and no contribution if the window is empty), and then one sums over divisors of \(\ell\). An arbitrary bounded smooth common band simply multiplies this bound by its supremum. Using the two trivial \(\bar U,\bar D\ll A^\epsilon F\) gives signed linear ratio \(\ll A^\epsilon K/P\), with exponent \(h-(q-\sigma)=z+2\sigma-1\le-.109580\).

Finally, if one elects to restore \(L_t\) in the **linear** signed expression, it is independently small on each common smooth band. At \(u=d\) the exact full phase is \(e_{\ell p r}(A k\bar u)\). For a common compact smooth digit mode of scale \(K\), Poisson gives a sum of weight \(O(K)\) on \(m\equiv A\bar u\pmod{\ell p r}\), with effective \(|m|\ll P S^2/K\) and rapid uniform tails. For each \(u,m\) all \(\ell,p,r\) come from divisors of the nonzero integer \(um-A\); \(u\nmid A\) guarantees nonzero. Summing gives \(\ll A^\epsilon NP S^2\), normalized relative \(P/N\). This is only a linear check, not a diagonal variance estimate. Formula (3) and throughout (6) keep \(-L_t\) exactly, so the variance proof does not need to reinsert a purportedly small diagonal norm.

Both Haar corrections are therefore genuinely paid in the signed original common-band comparison. The dense centered term with \(U_t-\bar U,D_t-\bar D\) remains. In particular the center does not authorize an arbitrary \((k,\ell)\) or \((k,A(u-d))\)-dependent weight inside a prior covariance or any independent replacement of the two inverse AP dependencies.

[Finite unit means, CRT, exact orthogonality and corner checks](check-first-box-ap-haar-mean.py).
