# Original whole AP: exact low-product one-axis regimes at squarefree and singly raised levels

**Scope.** Use the independent positive original full AP and exact completion of [AP complete], not any earlier \(\eta\) split. On the unit-\(\kappa\) portion of its nonzero one-right-prime axis, take the actual level \(L'=Q_4 d_0\) of that finite \(u\)-unit inclusion-exclusion. Consider either \(d_0=1\) or exactly one true prime \(d_0\mid Q_4/b\), with its actual square in \(L'\). This result acts on original \((|\kappa|,|n|)\) dyads **before** a spectral-source split. All spectra are bounded on the stated cuts; no high-product, ordinary no-axis or comparison with a previously signed \(\eta\) term is claimed.

Write
\[
 K\asymp|\kappa|,\quad Y\asymp|n|,\quad
 L_\kappa=B D^3/N,\quad L_n=H D^2,\quad X=K/L_\kappa,\quad Y_\circ=Y/L_n,
 \quad \theta=7/64 .
\]
On this comparison \(B=EV_0,\ F=N/B,\ PG\ll_*F\), and the true original dyad norm counts are
\[
 N_\kappa(K)=\min\{K,(K+D^2)/G\},\qquad N_n(Y)=\min\{Y,H(1+Y/D^2)\}.
\]
They come from the genuine two-axis complete selector and injective signed digit pair of [AP complete], not from an arbitrary smoothed first coefficient. On their joint support the original arch after smooth separation is \(Z^2\asymp_* X Y_\circ\).

## 1. Same-level Selberg and the product norm

Apply the exact *two* Selberg steps of [295] §1 as in [raised η] §1 but with the full-AP arrays. At the stated unit-\(\kappa\) support, each total divisor \(d\mid(\kappa,A n,u Q_4/b)\) is unit at every right prime; the reverse Selberg divisor \(v\mid A\) is also unit. Replacing the geometric modulus by its quotient \(d v\) thus preserves the condition \((Q_4/b)d_0\mid u Q_4/b\), and preserves the unit at the exact width prime \(b\). The product arch is unchanged by the identity \(A|\kappa n|=(d v)^2 A' j_*\). The level in the two-cusp positive sieve is still \(Q_4d_0\), even with its true prime square. At this fixed level \(1+\sqrt{A'}/L'\ll_*1\); the other product cost is at most \(1+KY/L'\), using the actual sparse coefficient product grouping and divisor-level Cauchy from [raised η](1). It is an all-source normalized two-cusp bound, not an assertion about an arbitrary newspace projection or signed subgroup.

The relative envelope to \(N^2D^4/P\) on any original dyad is therefore
\[
 B_{\rm AP}\, A_K\, C_Y\, (1+KY/L')^{1/2}, \qquad B_{\rm AP}=\frac{P H D\sqrt{BG}}{N^{3/2}},
 \quad
 A_K=\sqrt{\frac{N_\kappa(K)}{L_\kappa/G}}\,X^{-\theta},\quad
 C_Y=\sqrt{\frac{N_n(Y)}{H^2}}\,Y_\circ^{-\theta}.
 \tag{1}
\]
The majorant matches the literal original normalization of [AP complete] including \(NG/\sqrt b\), not the old \(1/e\) comparison. Fixed height/real-mode tails are the same as [AP complete]; choosing their subpower loss smaller than the strict margins below is possible.

## 2. Small endpoints, using each dyad in its own length factor

Split the product cost in (1) into its constant part and \((KY/L')^{1/2}\). One must not first maximize the small-\(\kappa\) charge and then separately use the largest \(\kappa\) in the length term; that loses the strict squarefree bound.

For \(K\le D^2\), the constant part of (1) uses \(A_K\ll_*(D^2/L_\kappa)^{1/2-\theta}G^\theta\) and \(C_Y\ll_*1\), from the true crossover \(K\asymp D^2/G\). In the length part \(A_K\sqrt{K}\) is increasing within both corresponding ranges: the upper-bound powers are \(1-\theta\) below the crossover and \(1/2-\theta\) above. It is therefore bounded by \(D(D^2/L_\kappa)^{1/2-\theta}\), and \(C_Y\sqrt Y\ll_* \sqrt{L_n}\). Relative exponents for the constant and length parts are, respectively, \(-.0846671875,-.0015812500\) at \(d_0=1\), and \(-.0846671875,-.1016112500\) at single-prime \(d_0\).

For \(Y\le D^2\), the constant part uses \(C_Y\ll_* H^{-1/2}(D^2)^\theta\) from \(Y\asymp H\). For the length part \(C_Y\sqrt Y\) on the two ranges up to \(D^2\) has increasing majorants with the same positive powers, hence is at most \(D H^{\theta-1/2}\). Also \(A_K\sqrt K\ll_* \sqrt{L_\kappa}\). The corresponding worst exponents are \(-.0708468750,-.0194471875\) at squarefree level and \(-.0708468750,-.1194771875\) at the singly raised level. These arguments include the first nonempty dyads \(K,Y\ge1/2\) without treating a nonempty integer interval as if it had fractional cardinality.

## 3. Low product above both endpoints

Now \(K,Y>D^2\). Their true norm ratios are \(O_*(\sqrt X),O_*(\sqrt{Y_\circ})\) before exceptional arch. So (1) becomes
\[
 B_{\rm AP}(X Y_\circ)^{1/2-\theta}
       \left(1+\frac{L_\kappa L_n}{Q_4d_0} X Y_\circ\right)^{1/2}.
\]
Both factors are increasing in \(X Y_\circ\); the constant is already strict. At squarefree level, \(X Y_\circ\le A^{-.153}\) gives worst \(-.002115625\) for its length term. At single-prime raised level, \(X Y_\circ\le A^{-.040}\) gives worst \(-.001505\). These use all 32 rational frame corners with the true \(B\) and exact exponent of \(L_\kappa L_n/(Q_4d_0)\). The lower two cuts can be disjointed in their displayed order and the product cut is already disjoint from both. Thus the true remaining one-axis comparisons at these respective levels can be left with both original indices above \(D^2\) and product above their cutoff. No estimate follows in that simultaneous high region.

[AP complete]: first-box-primal-V-same-mark-original-ap-complete.md
[raised η]: first-box-primal-V-same-mark-eta-raised-selberg.md
[295]: ../codex/295-two-cusp-product.md
[Exact correlated-corner checker](check-first-box-primal-v-same-mark-original-ap-low-product.py).
