# First-box 56: a signed opposite-prime variance with one legitimately smooth integer column

The unchanged original #517 signed digit bands admit a separate sufficient norm after Cauchy in one right-prime/left-prime pair. Its opposite-prime sum is retained **inside** the square and the now outer first right label can be enlarged to a genuinely smooth integer variable. The true opposite-prime diagonal and a short modular strip are power-small. The wide different-residue covariance is not bounded here. This is a new sufficient comparison, not a transfer of earlier expanded masks to the original digit-band norm.

## 1. Exact source, reciprocity, and order of enlargement

Use the actual signed two-orientation table of [the native AP digit-band comparison](2026-12-17-first-box-original-ap-haar.md), before any optional Haar or rank-mask alterations. The scales are \(u,d\asymp N\) true primes, \(p,r\asymp S\) true primes, \(\ell\asymp P\), \(F=N/P\), and \(0<|k|\asymp K\lesssim H A^{o(1)}\), in a fixed effective compact signed digit band. Put \(t=u=d\bmod\ell\), a unit, and take a common nonnegative smooth norm weight \(W(k/K)\). All right and left primes in their respective original slots are independent of the opposite right slot in each admitted separated real mode, and all original bounded role weights are retained up to their authorized log envelopes. In particular the finite real modes which separated the original \(m\)-Poisson arch have already extracted \(M/(PS^2)\); they need no new dependence on a later dummy \(p\). The original nonzero band norm has target
\[
 {\cal T}_K=\frac{N^4 S^4}{P^2 K}.
\]

Keep \(d\ne u\) **inside** the opposite sum from the start, so the distinct-left requirement is exact and no same-left subtraction is inserted later. With \((p,r)=1\) as on the true \(p\ne r\) slots, combine the \(\ell\)- and \(p\)-phases in the native CRT product:
\[
 e_\ell(Ak\overline{tpr})e_p(Ak\overline{\ell r u})
 =e_{\ell p}(Ak\overline{u r})
 =e\!\left(\frac{Ak}{u\ell pr}\right)e_{ur}(-Ak\,\overline{\ell p}).
\]
Splitting the latter \(ur\) phase and multiplying by \(e_r(Ak\overline{\ell p d})\), with \(g=(u-d)/\ell\), gives the full phase
\[
 e\!\left(\frac{Ak}{u\ell pr}\right)
 e_u(-Ak\,\overline{\ell p r})\,e_r(Akg\,\overline{u d p}).
 \tag{1}
\]
The sign of \(g\) is the actual sign from that restored orientation. This is exact additive reciprocity, with the real scalar retained. In particular define, at true \((\ell,t,k,p,u)\),
\[
 D_{p,u}(r)=\sum_{\substack{d\equiv t\,(\ell)\\d\ne u}}
                  \alpha'_d e_r(A k g\,\overline{u d p}),\qquad
 X_{p,u}(r)= b_r\, e\!\left(\frac{Ak}{u\ell pr}\right)e_u(-Ak\,\overline{\ell p r})D_{p,u}(r).
\]
On the original table \(F_{\ell,t}(k)=\sum_{p}\sum_{u\equiv t}b_p\alpha_u\sum_{r\ne p}X_{p,u}(r)\). Apply **one** Cauchy in the genuine \((p,u)\), with \(\sum_{p,u}|b_p\alpha_u|^2\lesssim SF\). All opposite \(r\) labels are still inside the sign-bearing sum. Now use positivity to replace the outer p-support by a common fixed nonnegative smooth majorant \(w_p(p/S)\) on an integer interval containing every original p. At new integer p use the exact expression (1) for the summands, drop \(u\mid p\) and set \(X_{p,u}(r)=0\) when \(r\mid p\). There is no need to take \(\bar p\bmod\ell\) on the artificial p-support. The prime \(r\) and actual primes \(u,d\) and all their given support/weights are unchanged. This assignment agrees on every original p, including its \(p=r\) exclusion; outside those original primes it is only a nonnegative enlargement of the square, not a reinterpretation of an original CRT solution.

A sufficient bound is consequently
\[
 {\cal M}:=\sum_{\ell,t,k}W(k/K)\sum_{u\equiv t\,(\ell)}
       \sum_{\substack{p\in\mathbb Z_{>0}\\u\nmid p}}w_p(p/S)
       \left|\sum_{r}X_{p,u}(r)\right|^2
 \ \lesssim\ \frac{{\cal T}_K}{SF}A^{-\delta}
       =\frac{P^2 F^3 S^3}{K}A^{-\delta}
 \tag{2}
\]
for some fixed \(\delta>0\). This comparison uses original unmasked bands. In particular neither earlier cross-prime arithmetic cuts inside the old expanded variance nor a projection on the actual \(p\) labels has been pulled through the positive integer enlargement.

## 2. Independent diagonal and modular strip bounds in (2)

At fixed \((\ell,t,k,u,r)\) the \(r\)-local digit coefficient is
\[
 A k g\,\overline{u d}
     =A k\,\bar\ell\,(\bar d-\bar u)\pmod r .
\]
The map from the actual AP prime \(d\ne u\) to that coefficient is injective, since \(A k\bar\ell\) is a unit at \(r\) and all actual \(d<r\). The coefficient multiplies \(p^{-1}\bmod r\). In the positive sum over the smooth integer p interval, there are \(O(1)\) bounded-weight lifts per residue modulo \(r\); omitting \(u\mid p\) only decreases this diagonal comparison. Finite Parseval in the full additive variable after the unit permutation yields
\[
 \sum_p w_p(p/S)|D_{p,u}(r)|^2\lesssim S F.
\]
The unit-modulus factors in \(X\) do not affect this. Summing over \(r\) and \(u\equiv t\) gives \(\lesssim S^2 F^2\) for the exact \(r=r'\) branch per fixed \((\ell,t,k)\). Relative to (2), after summing \(O(P^2K)\) slots, the ratio is
\[
 \frac{K^2}{SF}\le A^{-.022450+o(1)},\qquad
 2h-\sigma-f=z+3q-2\le-.022450 .
 \tag{3}
\]

Independently, at fixed \((\ell,t,k,p,u)\), restrict the signed opposite expansion to \(r\equiv r'\bmod u\). This is its literal equality event between the two right primes and may include or exclude the true diagonal by an exact disjoint choice. Each \(r\) has \(O(1+S/N)\) actual opposite choices by the prime interval and congruence, in both directions, so the restricted block is at most \(O(1+S/N)\sum_r|X_{p,u}(r)|^2\) by Schur. This is a direct bound of that signed block; neither a constituent-prime selector in the previous two-right-product covariance nor an assumed positive signed union is used. Consequently this entire equality block is small relative to (2) by
\[
  \frac{K^2}{NF}\le A^{-.012315+o(1)},\qquad
  2h-z-f=\sigma+3q-2\le-.012315 .
 \tag{4}
\]
In the same new comparison one may instead select a genuine narrow residue contrast \(|r-r'|_u\le A^{.012}\) (least absolute residue). Its two directional degrees are \(O((1+S/N)A^{.012})\), so the same estimate with that factor pays this larger **one** strip with margin \(.000315\). The diagonal estimate (3) is also valid independently; it is not added again if the strip already includes it.

## 3. The genuinely signed different-residue remainder

For \(r\ne r'\), \(r\not\equiv r'\pmod u\), expand only the two actual AP packets, choosing actual \(d,d'\ne u\) and \(g=(u-d)/\ell,\ g'=(u-d')/\ell\). The outer integer p-correlation has arch \(w_p(p/S)e(Ak(1/r-1/r')/(u\ell p))\), and its exact additive phase is \(e_{u r r'}(\Theta\,\bar p)\), on units, where
\[
 \begin{aligned}
  \Theta\,\overline{rr'}&\equiv-Ak\,\bar\ell\,(\bar r-\bar r') &&\pmod u,\\
  \Theta\,\overline{u r'}&\equiv Akg\,\overline{u d} &&\pmod r,\\
  \Theta\,\overline{u r}&\equiv -Akg'\,\overline{u d'} &&\pmod {r'} .
 \end{aligned}
\]
All three coefficients are nonzero: \(u\nmid r-r'\) on the complement, and \(0<|g|,|g'|\ll F\ll r,r'\) because the literal diagonal \(d=u\) was omitted. The original signed conjugation of \(b_{r'}\alpha'_{d'}\) is still present. The scalar arch and its actual uniformly separable modes do not change these exact gates. It remains to bound this signed sum with the denominator in (2); bounding each p-completion absolutely at its composite modulus is not asserted to meet that target. This comparison neither establishes the old wide mismatched four-right covariance nor closes the first box.

[Exact arithmetic checker](check-first-box-native-opposite-smooth-p.py).
