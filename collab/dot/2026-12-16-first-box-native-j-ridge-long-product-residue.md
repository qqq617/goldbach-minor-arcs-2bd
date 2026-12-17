# Native J smooth ridge: congruent unequal true long products

This is a paid slice **inside** the currently disjoint-long part of the [smooth-left ridge](2026-12-16-first-box-native-j-smooth-left-ridge.md). Two distinct long products \(L\ne L'\) are allowed when \(L\equiv L'\pmod c\). They necessarily have disjoint true long-prime sets. The remaining form with unequal residue products is not estimated. No result here transfers to the independent true-left-prime bounded-E comparison or to an arbitrary extra physical mask.

## 1. Sharper exact norms at fixed \(L\)

Write \(C_0=NV_b\), \(V=S/R\), \(Z=V^2H^2\), and \(E_0=C_0RZ\), as in the earlier notes. A source record in the existing distinct-long table has unordered product \(L=s_1s_2\) of two true long primes, \((L,c)=1\), and its reduced denominator \(Q=L q_0\), \(q_0\ll A^{2\alpha}\). Both true long primes persist because the digits are shorter than them and there are distinct long primes on the two sides of the raw difference. After the same marked-p packing/folding, within group L the effective scalar frequency has the primitive form
\[
                  t=\frac{k_*}{L q_*}\pmod c,
 \qquad 0<|k_*|\ll_* VH/B,\qquad q_*\ll_* R A^{2\alpha}.
\]
For packed records \(q_*=p q_0\), \(k_*=k\), and for own \(p\mid k\) folds \(q_*=q_0\), \(k_*=k/p\). For packed denominators the marked prime is unique in its range; in the folded case use the same pooled positive coefficient majorant as the prior folding estimate. Both numerators are coprime to \(q_*\). The two branches may be kept as two positive norm estimates. Fixing L and c, equality of two such t's implies
\[
                c\mid k_*q_*'-k_*'q_*.
\]
The absolute integer is \(\ll_* R A^{2\alpha} VH/B<c\) (worst relative exponent \(-.069575\)). So this is exact equality of primitive rational pairs after canceling the unit L, not an unproved statistical separation assertion. Consequently the uncentered additive-table norm per L and c is at most its common squared packed/folded coefficient norm, with only absolute norm triangle if one keeps the two branches separate. The sum over L of those coefficient-square bounds is \(\ll_* R Z\) by the same I(7) and folded estimates; the L partition is source based, and positive majorants allow summing their squares. This includes the corresponding sum over individually fixed p.

This gives sharper controls for the two modifications incurred when passing raw \(A_{c,L}\) to \(B^\flat_{c,L}=Q_u^\times Q_r^\times A^\times_{c,L}\) in this grouping:
* In the actual nonzero \(u\mid k\) and \(r\mid k\) raw tables, the corresponding nonzero \(k_*\) is divisible by u or r (p is a unit). At fixed packed/folded coefficient there are divisor-many such u or r. Summing over \(c,L\) pays \(O_*(V_b RZ)\) or \(O_*(N RZ)\) respectively by the exact injection. Thus the relative squared costs are \(1/N\) and \(1/V_b\), before center contraction. This does not use an arbitrary-axis restriction of #578.
* In the raw unit table the \(\lambda=0\) row is absent. Its leakage after \(P_uP_r\) is \(-u^{-1}P_r\sum_\lambda A^\times(\lambda,\cdot)\). Row Cauchy directly gives a squared bound \(u^{-1}\|A^\times\|^2\) for this row, and analogously \(r^{-1}\|A^\times\|^2\) for the other axis. The exact unitized mean-zero projection formula in the ridge note then pays \(O_*(E_0/N+E_0/V_b)\) for the whole leakage. This sharper argument applies within the actual L partition; we do not replace the prior estimate on an arbitrary unrestricted table.

In particular the full and fixed-mark L-group energies sum to \(O_*(E_0)\). The sharper costs above transfer each same-L raw positive ridge comparison to the actual \(B^\flat_{c,L}\) in that positive weighted norm.

## 2. Actual same residue grouping and its full positive bound

At fixed c there are at most
\[
            D_c\ll 1+V_b^2/c\ll_* D,\qquad D=1+V_b/N
\]
actual distinct L's in one residue class \(\ell\bmod c\), by the ordinary real range \(L\asymp V_b^2\). Define \(B_{c,\ell}^\flat=\sum_{L\equiv\ell(c)}B_{c,L}^\flat\) and the analogous fixed-mark tables. Their full and mark-summed energies are \(O_*(D E_0)\) by Cauchy in the partition's true multiplicity. We use the same shift operators \(K_h=U_c^* M_h U_c\) and the same nonnegative smooth periodic cap \(W_U(\theta)=\sum_{j\in\mathbb Z}\eta(U(\theta+j))\), with the initial scale \(U=P_*\); \(\theta=m/u-n/r\) in the published character coordinates.

For any \(1\le U\le P_*\),
\[
 \sum_{c,\ell\bmod c}\|W_U^{1/2} U_c B_{c,\ell}^\flat\|^2
                    \ll_* D E_0\,(\rho+1/U).                        \tag{1}
\]
Indeed Cauchy over the genuine L's in one class is on this **positive** weighted norm. Then use the [same-long proof](2026-12-16-first-box-native-j-ridge-same-long-pair.md) with this \(U\): its nonzero h proof is uniform for \(h\) a unit in the retained smooth band, and the Schwartz Fourier coefficients of \(W_U\) have uniformly bounded total weight and superpolynomial tails beyond \(P_\ell A^\epsilon\). The exact zeroth term is \(O(1/U)\). Here \(\rho\) is the maximum of the corresponding nonzero raw/added-digit relative factors with the single factor \(A^{2\alpha}\) for short-companion grouping, and the new \(1/N+1/V_b\) unit-axis/mean costs of §1. Specifically it is enough to take \(O_*\) of the maximum of
\[
 \begin{gathered}
 A^{2\alpha}\frac{H^2}{R B^2\sqrt{C_0}},\
 A^{2\alpha}\frac R{\sqrt N},\
 A^{2\alpha}\frac{R^3 B^2}{H^2},\
 A^{2\alpha}\frac{A^\alpha H}{V},\
 A^{2\alpha}\frac{H^2}{C_0R}\Big(1+\frac{A^\alpha R C_0B}{HV\, C_0^{1/4-.001}}\Big)^2,\\
 A^{3\alpha}B/H,\quad A^{2\alpha}R B^2/H^2,\quad N^{-1},\quad V_b^{-1}.
 \end{gathered}                                                       \tag{2}
\]
These are whole-group bounds with the true right weights, not estimates of a signed arbitrary subset. In the actual ridge \(U=P_*\), the exponent \(h_{\rm sc}+(\log_A R-\log_A B-\log_A S)/2+\frac12\log_A(D\rho)\) is at most \(-.004975\). We now justify the needed signed intersections **before** extracting the distinct L part.

## 3. Actual h-mark and small-h comparisons in the same residue groups

Write \(B_\ell=\sum_p B_{\ell,p}\) with all tables as in §2 and suppress c. For a multiplier \(W\) on the angle \(\theta\), its exact h-divisibility filter is
\[
 W_d(\theta)=\frac1d\sum_{j\bmod d}W(\theta+j/d)
           =\sum_{d\mid h}\widehat W(h)e(h\theta).
\]
This identity uses the actual Fourier coefficients \(a_h\). For \(W=W_{P_*}\) it is nonnegative. Its support is a union of intervals of width \(O(1/P_*)\) at fractions of denominator d. In particular for true \(p\asymp R\),
\[
 W_p\ll 1/R,\qquad \sum_p W_p\ll W_{P_*}+1/R,\qquad
 W_{pp'}\ll1/R^2\quad (p\ne p').                                   \tag{3}
\]
The nonzero reduced centers \(j/p\) are \( \gg R^{-2}\)-separated even across p's, and \(P_*\gg R^2\). The common zero center contributes \(\sum_p1/p\ll1\). The last bound holds since \(pp'\ll R^2\ll P_*\). These bounds use the compact real support of \(\eta\); the exact Fourier tail removed in the ridge can be put back before applying the identity at arbitrarily small error (all involved group/mark energies have polynomial total bounds and the omitted \(a_h\)'s have arbitrary-order decay).

The signed one-mark contribution **including h=0 first** is the sum over \((c,\ell,p)\) of \(\langle W_p U_c B_{\ell,p},U_c B_\ell\rangle\), with one orientation and its reflected version. By positive Cauchy with (3), (1), and the full and fixed-mark group norms, it costs at most
\[
         \ll_* D E_0\sqrt{R^{-1}(\rho+R^{-1})}.
\]
For the both-mark intersection split \(p=p'\) and \(p\ne p'\), use \(W_p\) and \(W_{pp'}\) respectively, then ordinary Cauchy over the \(O(R)\) marks. This costs \(O_*(D E_0/R)\). The actual h-nonzero mark union is their exact inclusion-exclusion, subtracting its own h=0 term \(O_*(D E_0/P_*)\) (zero is not treated as a divisor-level h). The W-relative exponents are at most \(-.0061575\) for the mixed estimate and \(-.0072900\) for the both-mark one.

For the low nonzero h intersection use \(H_0=\lfloor H A^{.005}\rfloor\) and the **actual** truncated multiplier
\[
 L_0(\theta)=\sum_{0<|h|\le H_0} a_h e(h\theta).
\]
Summation by parts in the finite geometric sum, using \(a_h=\widehat\eta(h/P_*)/P_*\) and total variation \(O(1/P_*)\) on these short ranges, gives
\[
 |L_0(\theta)|\ll P_*^{-1}\min(H_0,\|\theta\|^{-1})+O(1/P_*).
\]
It is pointwise majorized by
\(\ll P_*^{-1}(1+\sum_U U W_U(\theta))\), with dyadic \(U=H_0/2^j\) down to 1 and a fixed larger compact cap \(\eta\) if needed. This is only a majorant for the **operator** of the actual finite Fourier sum; it is not substituted as new signed \(a_h\)'s. By (1), the full low-h term costs \(O_*(D E_0(H_0\rho/P_*+P_*^{-1}))\) up to logarithms.

The low-h/mark intersection uses the filtered actual multiplier \(d^{-1}\sum_{j\bmod d}L_0(\theta+j/d)\), bounded in modulus by the corresponding average of the displayed positive envelope. For any \(1\le U\le H_0\),
\[
 W_{U,p}\ll R^{-1}+U^{-1},\quad
 \sum_p W_{U,p}\ll W_U+R^{-1}+R/U,\quad
 W_{U,pp'}\ll R^{-2}+U^{-1}\ \ (p\ne p').
\]
Counting the reduced fraction centers gives these bounds uniformly even when aliases overlap on the wider arcs. Thus the one-mark contribution at scale U, before \(U/P_*\), is at most
\(O_*(D E_0 \sqrt{(R^{-1}+U^{-1})(\rho+R^{-1}+R/U)})\).
Split \(U\ge R^2,\ R\le U<R^2,\ U<R\). The weighted dyadic sum is
\[
             \ll_* D E_0\left(
             \frac{H_0}{P_*}\sqrt{R^{-1}(\rho+R^{-1})}
                          +\frac R{P_*}\right).
\]
For \(U\ge R^2\) the first term suffices; in the middle range the extra part is \(O(\sqrt U/P_*)\), and below R it is \(O(\sqrt R/P_*)\). For both marks the same p/p' split as above gives at scale U at most \(D E_0(R^{-1}+R/U)\), hence covered after weighting as well. This proves the low-h deletion on the actual p-unit cross form, using exact signed inclusion-exclusion. The respective W corners for low h and its mixed mark intersection are at most \(-.0098150,-.0109475\) before small losses.

## 4. Extract the actual disjoint slice

The local effective equalities and their intersections on this same group use the exact diagonal/remaining-coordinate contraction of the [low-h/local note](2026-12-16-first-box-native-j-ridge-low-h-local-equalities.md), with the just established summed group energies \(D E_0\). Thus one local equality costs \(O_*(D E_0/\sqrt N)\) or \(O_*(D E_0/\sqrt{V_b})\), their intersection \(O_*(D E_0/\sqrt{C_0})\); the worse W exponent is at most \(-.0410525\). The same estimates on each fixed pair of tables include the h-mark and low-h restrictions via the actual weighted group energies and Cauchy. No arbitrary additional masks are inserted in a signed term. h=0 separately costs \(O_*(D E_0/P_*)\). This completes the comparisons needed to subtract all previously paid exclusions from (1) at \(U=P_*\).

Within the surviving signed same-residue form subtract the actual same-L term, using [the proved same-long-pair cutoff](2026-12-16-first-box-native-j-ridge-same-long-pair.md) with the identical low-h, h-mark and effective-local restrictions. If \(L\ne L'\) but they share a true long prime, cancel it modulo c (it is a unit); the other two long primes would be congruent modulo c, and their difference is in magnitude \(o(c)\), so they would be equal, contradiction. The previously paid one-shared family therefore has no intersection with this *distinct-L* residue slice. Nor does the finer old raw same-group family occur once distinct L is enforced. The resulting paid term is the genuine disjoint-long signed h-unit slice \(L\ne L'\), \(L\equiv L'\pmod c\); no sign is asserted for the true disjoint residual with \(L\not\equiv L'\pmod c\).

[Exact scale and alias/multiplicity audit](check_first_box_native_j_ridge_long_product_residue.py).
