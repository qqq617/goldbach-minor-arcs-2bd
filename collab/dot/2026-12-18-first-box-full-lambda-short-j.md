# Full lambda packets improve the short true left lift

This strengthens only the short nonzero \(j\) sector of 0e9ade6c, in the same positive contracted high-right comparison of f03c0149. The exact zero sector was already paid there. Keep the full two \(\lambda\) packets at every pair of right endpoints; do not impose any earlier \(\lambda\) selector.

Fix a common real mode and original \(u,g\) before opening the square. Put \(T=NS\), \(c=Ag\bmod u\in\mathbb F_u^\times\), and let \(a=(r,\nu)\) denote a right endpoint with \(0<\nu<r\). Define the vector \(V_a(\lambda)\) to be the actual coefficient \(A_{r,b,\nu}\) in 0e9ade6c when \(\lambda\equiv-b/r\pmod u\) for a supported \(b\), and zero otherwise. The label is injective because the signed cap has diameter \(O(K)<u\). The original bounded right high-pass and real mode remain inside each actual endpoint vector; no dependence on the other endpoint or \(t\) is introduced. In particular
\[
 \sum_a\|V_a\|_2^2\ll_\epsilon A^\epsilon S K
\]
by the normalized right additive Parseval of 0e9ade6c.

Write \(S_u(j,B)=\sum_{x\in\mathbb F_u^\times}e_u(jx+B/x)\). In the exact \(t\)-completion the operator between two vectors is
\[
  C_j(\lambda,\lambda')=S_u(j,c(\lambda'-\lambda)).
\]
At fixed endpoints \(a=(r,\nu),a'=(r',\nu')\), the remaining weight
\[
  (T/u)\widehat w\!\left(T(j/u-\nu/r+\nu'/r')\right)
\]
is a scalar, independent of both \(\lambda\) variables. Conjugate-vector conventions do not affect the bound below. In the unnormalized Fourier basis \(v_s(\lambda)=e_u(s\lambda)\) of counting \(\ell^2(\mathbb F_u)\), the exact eigenvalue equation is
\[
 C_jv_s=
 \begin{cases}
 0,&s=0,\\
 u\,e_u(-jc/s)v_s,&s\ne0 .
 \end{cases}
\]
Indeed the \(\lambda'\) sum requires \(c/x+s=0\); when it exists the unique \(x=-c/s\) gives the claimed phase and \(e_u(s\lambda)\). Thus \(\|C_j\|_{\rm op}=u\), also when \(j=0\); this is not a separate Weil estimate of its entries.

For any fixed integer \(j\), the absolute scalar matrix without \(T/u\) has each row and column sum \(O(1+S^2/T)\ll S/N\), by reduced Farey separation and Schwartz summation, exactly as in 0e9ade6c. This uses the existing high-right projection to ensure \(\nu\ne0\), and covers equal endpoints once. Apply the finite \(\ell^2\) operator bound to each pair before applying this weighted Farey Schur bound to the nonnegative norms \(\|V_a\|_2\). In total, for each original \(u,g\) the absolute value of the whole fixed-\(j\) contribution is at most
\[
  (T/u)\,u\,(S/N)\,\sum_a\|V_a\|_2^2
  \ll_\epsilon A^\epsilon S^3K.
\]
This order does not replace either one of the two right vectors by independent scalar majorants inside the circulant.

Summing \(O(J_*)\) signed nonzero \(j\)'s, then \(O(NF)\) genuine \(u,g\), and multiplying the inherited outer \(F\), gives the normalized ratio
\[
 \frac{J_*FK}{N}
\]
against \(N^2F S^3\). For \(J_*=A^{.1095}\), the worst exponent is \(-.000080\): with \(F=A^{z+\sigma-q}\), \(K\lesssim H=A^{z+\sigma+q-1}\), the exponent is at most \(.1095+z+2\sigma-1\), maximized at \(z=.29005,\ \sigma=.300185\). Fixed-mode and smoothing losses can be chosen smaller than this strict margin.

This is a bound on the indicated terms of the signed expanded square, not a projection on the original sample or a claim about intersecting other signed masks. In particular wide \(j\) stays open. See [the finite checker](check_first_box_full_lambda_short_j.py).
