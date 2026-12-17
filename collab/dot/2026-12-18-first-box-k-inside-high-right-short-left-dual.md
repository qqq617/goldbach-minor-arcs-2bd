# Short left additive lifts after the genuine right Fourier projection

This is a signed expanded sector of the **same positive contracted right-frequency comparison** in f03c0149. First remove its low-right-frequency subnorm by the already established triangle bound. The remaining right Fourier multiplier \(1-\chi(c/C_0)\), \(c\equiv u\nu\pmod r\) centered, is fixed on each right slot and vanishes at \(\nu=0\). We do not transfer any old physical or left-\(p\)-centered \(\lambda\)-selector into this square.

In this comparison one can pay the exact left additive lift \(j=0\) and all \(0<|j|\le A^{.1018}\). The full \(j=0\) sector is included, with both matching and nonmatching \(\lambda\). The remaining genuinely wide signed dual \(j\) terms are not estimated.

## 1. Exact lift after a positive weight

In the contraction of f03c0149 the outer factor is \(F\) and one sums over genuine \(u\asymp N\), signed \(0<|g|\ll F\), and \(t\asymp T=NS\), \(u\nmid t\); \(t=dp\) was recovered divisor-wise before this positive upper bound. Fix a common mode; insert a nonnegative smooth majorant \(w(t/T)\) on the full \(t\) sum **before** opening the remaining square. This is another positive enlargement at this very same length \(T\). The target is \(N^2F S^3\).

On either right slot, the projected packet can be written as a sum of
\[
 A_{r,b,\nu}\,e_r(\nu t)e_u(-Ag\,\lambda\overline t),
 \qquad \lambda\equiv-b\overline r\pmod u,\qquad
 A_{r,b,\nu}=\frac{\beta_r\phi_r(b/K)}r
      (1-\chi(c/C_0))S_r(-\nu,Agb\overline u).
\]
Here \(b\) stays in its actual signed nonzero common cap, and \(\nu\) ranges over the nonzero residues \(1,\ldots,r-1\). The original Fourier expansion included the right gate \(r\nmid t\) before multiplication by the right projection. No gate \(r\nmid t\) is artificially added to its projected terms. The coefficients and their projector factors are independent of \(t\) after the inherited exact mode separation. The simple equality \(\lambda=-b/r\) on the left prime is only a label: no mask from the earlier separate \(\lambda\) comparison is in force.

For a pair of slots set \(\theta=\nu/r-\nu'/r'\) and \(B=Ag(\lambda'-\lambda)\bmod u\). Complete the \(t\) progression on its genuine \(u\)-units:
\[
\sum_{\substack{t\in\mathbb Z\\u\nmid t}}w(t/T)e(t\theta)e_u(B\overline t)
   =\frac T u\sum_{j\in\mathbb Z}
       \widehat w\bigl(T(j/u-\theta)\bigr)\,S_u(j,B).
\]
Indeed on \(t=x+u n\), with \(x\bmod u\) a unit, Poisson in \(n\) adds \(e((j-u\theta)x/u)\); the \(e(\theta x)\) term gives precisely \(e_u(jx)\). This yields the indicated signs at \(j,B\), and defines \(j\) as a whole integer lift, not a closest-representative convention. All real modes were extracted before \(w\) and keep their stated derivative envelope.

## 2. Farey degree at each genuine shift

The distinct labels \((r,\nu)\) produce distinct reduced fractions \(\nu/r\): each \(r\) is a prime and \(0<\nu<r\). The case \(r=r'\), \(\nu=\nu'\) is a single endpoint, not an extra multiplicity. All pairwise separations are \(\gg S^{-2}\). For each fixed \(j\), the kernel
\[
 |\widehat w(T(j/u-\nu/r+\nu'/r'))|
\]
has both endpoint sums \(O_\epsilon(A^\epsilon(1+S^2/T))\ll A^\epsilon S/N\), by counting in intervals of length \(1/T\) around the **translated** center and summing the Schwartz tails. This is uniform without requiring a specific sign of \(j\) or whether its translated window crosses an endpoint. Use the degree bound as a Schur bound on the Fourier-label arrays. It is not a bound on arbitrary row-dependent cutoffs of the individual arithmetic sums.

The coefficients have
\[
 \sum_b |A_{r,b,\nu}|\ll_\epsilon A^\epsilon K/\sqrt S,\qquad
 \sum_{r,\nu,\lambda}|A_{r,b_\lambda(r),\nu}|^2\ll_\epsilon A^\epsilon S K.
\]
The first follows from the Weil bound at the actual prime \(r\). For the second \(b\mapsto-b/r\bmod u\) is injective on the whole compact signed \(b\)-band because its diameter is \(o(u)\). The normalized complete additive Parseval for each \(b,r\) is \(\sum_{\nu\bmod r}|r^{-1}S_r(-\nu,Agb\overline u)|^2=(r-1)/r\). Keeping the bounded right projection and nonzero \(\nu\) can only contract this estimate up to its fixed bump bound. All right coefficients may have their original fixed log-power envelope.

## 3. Signed lift bounds

At \(j=0\) and \(\lambda\ne\lambda'\), \(B\) is a nonzero unit at \(u\) and \(S_u(0,B)=-1\) exactly. Combine the first coefficient bound with the two-sided degree on the \(O(S^2)\) reduced fractions. Per fixed \((u,g)\) the contribution is
\[
 \ll_\epsilon A^\epsilon (T/u)(S/N)\,S K^2
        \ll_\epsilon A^\epsilon S^3 K^2/N .
\]
At \(j=0\) and \(\lambda=\lambda'\), \(S_u(0,0)=u-1\). Keep the common \(\lambda\) in the Schur estimate and use the second coefficient bound. This gives
\[
 \ll_\epsilon A^\epsilon T(S/N)\, S K
       \ll_\epsilon A^\epsilon S^3 K .
\]
This equality of \(\lambda\) is merely the case split of the exact new \(j=0\) term, not use of the previously published \(\lambda\)-selector in another comparison.

For every \(0<|j|\le J_*\ll u\), the Weil bound gives \(|S_u(j,B)|\le 2\sqrt u\), also covering \(B=0\) by its exact Ramanujan value. Use the first coefficient bound and same shifted degree. Each such \(j\) costs \(O_\epsilon(A^\epsilon S^3 K^2/\sqrt N)\) per \((u,g)\). There are \(O(J_*)\) selected signed lifts. All these are absolute upper bounds on the indicated *terms in the opened formula* and survive degree-one disjoint attribution; there is no sign-definiteness assertion for the selected lift sums.

Lastly sum over \(O(NF)\) genuine \((u,g)\) and multiply the positive contraction's \(F\). Relative to \(N^2 F S^3\), the three ratios are
\[
       \frac{F K^2}{N^2},\qquad \frac{F K}{N},\qquad
       \frac{J_* F K^2}{N^{3/2}} .
\]
The first two have worst exponents \(-.246895,-.109580\) in the enclosing box. For \(J_*=A^{.1018}\) the third exponent is at most \(-.000070\), using \(f+2h_H-3z/2=3\sigma+q_*+1.5z-2\). Normalize all harmless mode and Schwartz costs beneath this strict margin.

This removes only the indicated actual left additive lifts from the high-right-frequency contracted comparison. Whole \(j\)-ranges extending to \(u\) are not controlled by the same absolute estimate. No claim is made about the wide signed \(j\) terms, about using these selectors in another previously masked comparison, or about a full first-box estimate.

[Exact arithmetic checker](check_first_box_k_inside_high_right_short_left_dual.py).
