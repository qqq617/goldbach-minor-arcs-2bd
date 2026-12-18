# The squarefree unit-index low-product part on the original \(\eta\)-diagonal axis

**Scope.** In [one axis], restrict to the original \(\eta_1=\eta_2\) diagonal, exactly one right prime dividing the nonzero completed index, \(\kappa\) unit at all the right primes, and the squarefree \(d_0=1\) term in the geometric \(V\)-unit inclusion-exclusion. This estimate is on original \(|\kappa|\) and \(|J_\eta|\) dyads, **before any spectral-source split**. The simultaneous high-product range, no-axis and original \(\eta\)-offdiagonal are not estimated.

Put \(K\asymp|\kappa|,\ Y\asymp|J_\eta|\), with full scales \(L_\kappa=V_0D^3/N,\ L_n=HD^2/E\), and \(\theta=7/64\). The exact squarefree \(Q_4\) Selberg reduction is the same unit-\(\kappa\) calculation in [raised] §1: every \(d\mid\kappa\) and reverse Selberg divisor \(d_S\mid A\) is unit at \(Q_4\). Thus the actual opposite-cusp level stays \(Q_4\), and the Bessel product is identical after each divisor reduction. The fixed-index squared cost \(1+\sqrt A/Q_4\) is bounded. The other cost is at most \(1+KY/Q_4\) on this dyad, using the same sparse coefficient grouping and divisor-level Cauchy of [raised](1). In particular we do not replace the true \(\kappa\)-selector by a length-\(K\) unrestricted smooth array. This is the full weighted spectral bound of [295] §1 with the exact unit-\(\kappa\) grouping, not an application to a projected newspace.

Write \(B_{\rm rel}=P\sqrt E\,H D\sqrt{V_0G}/N^{3/2}\), the base envelope of worst exponent \(-.028380\) on the closed frame. Use the exact normalized dyad norms from [one-axis Maaß] §3 and include the exceptional Bessel factor \(1+Z^{-2\theta}\), where \(Z^2\asymp_*(K/L_\kappa)(Y/L_n)\). The geometric cutoffs and separation modes are the same as in [one axis], so their tail/variation losses can be made arbitrarily small relative to the strict margins below.

* **Small first index, \(K\le D^2\).** The actual number of first positions is \(\ll_*\min(K,(K+D^2)/G)\). After the first small-\(Z\) factor, its normalized low-end maximum is \((D^2/L_\kappa)^{1/2-\theta}G^\theta\), including the endpoint where the first index width is below the selector modulus. Use the already justified global second norm with its own small-\(Z\) factor. The true product cost on this range is bounded by \((1+L_n/D^2)^{1/2}\). The resulting maximum relative exponent is \(-.005173125\).

* **Small second index, \(Y\le D^2\).** The actual second dyad energy is \(\ll_*\min(Y,H(1+Y/D^2))\), including the endpoint term in the one progression for the other digit. After its small-\(Z\) factor the normalized maximum is \((E/H)^{1/2}(D^2/E)^\theta\); use the global first norm with its own small-\(Z\) factor. The true product cost is at most \((1+L_\kappa/D^2)^{1/2}\). The worst relative exponent is \(-.0013828125\).

* **Both above \(D^2\), but \(KY\le L_\kappa L_n A^{-.081}\).** The actual norm ratios are \(\ll_*\sqrt{K/L_\kappa}\sqrt{Y/L_n}\). After charging \(Z^{-2\theta}\), write \(x=KY/(L_\kappa L_n)\). The total ratio is at most
\[
 B_{\rm rel}\,x^{1/2-\theta}
     \left(1+\frac{L_\kappa L_n}{Q_4}x\right)^{1/2}.
\]
It is increasing in \(x>0\). At \(x=A^{-.081}\), the logarithmic scale of \(L_\kappa L_n/Q_4\) is \(2\pi+d-1\); the product-limit exponent added to the base is \(\tfrac12(2\pi+d-1)-(1-\theta).081\). The maximum relative exponent is \(-.000490625\).

The first two masks may be made disjoint in the listed order; the third is disjoint from them by definition. All claims use the actual \(32\) correlated \((x,y,d,\pi,\eta)\) corners and can save fixed power after choosing the original smooth-mode losses small enough. The remaining squarefree new unit-\(\kappa\) Maaß chart is therefore on \(K,Y>D^2,\ KY>L_\kappa L_n A^{-.081}\), and still lacks a bound.

[one axis]: first-box-primal-V-same-mark-eta-diagonal-one-axis.md
[raised]: first-box-primal-V-same-mark-eta-raised-selberg.md
[one-axis Maaß]: first-box-primal-V-same-mark-eta-one-axis-maass.md
[295]: ../codex/295-two-cusp-product.md
[Exact correlated corner check](check-first-box-primal-v-same-mark-eta-squarefree-low-product.py).
