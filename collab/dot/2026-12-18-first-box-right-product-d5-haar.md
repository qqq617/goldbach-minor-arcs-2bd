# First-box 56: the exact \(D_5\) right-product Haar mean in the signed digit-band norm

This is a further exact and power-small centering on the **same unmasked norm and same signed table** as [the complete-unit AP Haar centering](2026-12-17-first-box-original-ap-haar.md), or on its uncentered input. It acts on the product of the two actual right primes, not on either of the two left AP variables. It does not bound the nonconstant right-product covariance and does not assert compatibility with the separately paid expanded rank/content masks.

## 1. Fixed mode, original diagonal, and conditional product fibers

Use the true \(\ell=Dv\) support from [531](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/531-only-one-right-pair-in-the-first-box.md) and [the original first-variance support retention](2026-12-17-first-box-original-ell-factor-retention.md), where \(D=D_5\) is prime with exponent in \([.199815,.20006]\), and \(v=P_0j_0\asymp A^{.0625+o(1)}\). In particular \((D,v)=1\); \(D\) is uniquely determined by the true \(\ell\). The genuine right primes \(p,r\asymp S\) and the actual left primes \(u,d\asymp N\) are larger than each divisor of \(\ell\); \(p,r\) are also larger than the \(u,d\) intervals, and all required units (including \(A\) at the right and level primes) are those of the original calculation. Keep \(t\in(\mathbb Z/\ell)^*\).

Fix an admitted separated real mode on a common nonzero signed digit band \(k\asymp K\) in absolute value. Here \(K\lesssim H A^{o(1)}\), \(H=P S^2/M\) up to logarithms, and the nonzero effective digits all have \(|k|<D\) and \(|k|<\min(p,r)\). One can either use the fixed compact band cutoff after removing the usual rapidly decaying effective-tail error, or explicitly keep only these compact effective bands as in the original comparison. There is no extra \(t,\ell,p,r\)-dependent digit filter.

The exact table, after extraction of \(M/(PS^2)\), has the form
\[
 F_{\ell,t}(k)
   =\sum_{p\ne r}B_t(p,r;k)e_\ell(Ak\overline{tpr}),\qquad
 B_t(p,r;k)
   =b_p b_r\bigl(U_t(p,r;k)D_t(p,r;k)-L_t(p,r;k)\bigr).
 \tag{1}
\]
The role weights and all real factors are those already admitted by this same comparison. In particular the left weights are independent of the opposite right variable in each fixed real mode:
\[
 U_t(p,r;k)=\sum_{u\equiv t\,(\ell)}\alpha_u e_p(Ak\overline{\ell r u}),\qquad
 D_t(p,r;k)=\sum_{d\equiv t\,(\ell)}\alpha'_d e_r(Ak\overline{\ell p d}),
\]
and \(L_t=\sum_{u\equiv t\,(\ell)}\alpha_u\alpha'_u e_p(Ak\overline{\ell r u})e_r(Ak\overline{\ell p u})\) is the literal same-left diagonal. Alternatively, in (1) use \((U_t-\bar U)(D_t-\bar D)-L_t\) with the already proved whole-unit AP centering; each \(\bar U,\bar D\) is an exact average over unit \(t\) of the respective adjacent wave. Both orientations and \(p\ne r\) are kept exactly.

At fixed true \((\ell,t,k)\), define an array on the **complete units of each product coordinate**:
\[
 Q(z_D,z_v)=
  \sum_{\substack{p\ne r\\pr\equiv z_D\ (D)\\pr\equiv z_v\ (v)}}
       B_t(p,r;k).
\]
Empty cells are zero. This is the aggregated weighted array, not a uniform average over the nonempty cells or over actual prime pairs. Let \(P_D Q(z_D,z_v)=(D-1)^{-1}\sum_{a\bmod D}^{*}Q(a,z_v)\), which is constant in the full unit variable \(z_D\) at fixed \(z_v\). The exact right-product-centered table \(F^{\mathrm{prod}}\) uses \((I-P_D)Q\) in place of \(Q\) against the original CRT phase. The literal diagonal \(L_t\) is preserved inside the aggregated array and in its mean, with its original sign; it is not dropped, changed to a product of means, or inserted as a new original-domain term.

CRT separates the phase into \(e_D(Ak\overline{vtz_D})e_v(Ak\overline{Dtz_v})\). Averaging the first factor over the full unit group gives \(c_D(k)/(D-1)=-1/(D-1)\), exactly, because \(0<|k|<D\) and \((Avt,D)=1\). Thus the removed table is
\[
 E_{\ell,t}(k):=F_{\ell,t}(k)-F^{\mathrm{prod}}_{\ell,t}(k)
 =-\frac{1}{D-1}\sum_{p\ne r}B_t(p,r;k)e_v(Ak\overline{Dtpr}).
 \tag{2}
\]
The equality is pointwise in the real mode and the full inherited coefficients. Neither a replacement for the original right-prime weights nor an independence assertion for product residues is used.

## 2. Same-norm bound

At fixed \(\ell,t,k,p\), complete in the additive variable \(r^{-1}\bmod p\) only in the **positive square of \(U_t\)**. Each actual \(r\not=p\) has \(O(1)\) lift multiplicity, the factor \(Ak\bar\ell\) is a unit at \(p\), and distinct true \(u\) give distinct residues modulo \(p\). There are \(O(F)\) actual left labels in the AP, since \(F=N/P\) is a growing power. Finite Parseval, with the units bounded by all additive residues, gives \(\sum_r |U_t|^2\lesssim pF\). Summing over the \(O(S)\) original \(p\)'s gives \(\sum_{p,r}|U_t|^2\lesssim S^2F\). The symmetric, separate positive completion in \(p^{-1}\bmod r\) gives the same bound for \(D_t\). If the complete-unit AP means are already removed, their squared sums obey the same bounds by Jensen in that complete unit \(t\) average, followed by the fixed-\(t\) bound just proved. Uniform divisor/log envelopes are absorbed in \(A^\epsilon\). Finally, \(|L_t|\lesssim F\) at every fixed \(p,r\), by its unchanged original \(O(F)\) label support. Cauchy in \(p,r\) in (2), separately bounding the signed diagonal by its absolute total, now gives
\[
 |E_{\ell,t}(k)|\lesssim S^2 F/D_*,\qquad D_*:=A^{.199815}.
 \tag{3}
\]
There are \(O(P^2K)\) slots in the unchanged norm \(\|X\|_W^2=\sum_{\ell,t,k}W(k/K)|X_{\ell,t}(k)|^2\), with \(W\) the fixed smooth nonnegative digit-band weight supported away from zero. Thus, relative to the native squared target \(N^4 S^4/(P^2K)\), we have
\[
 \frac{\|E\|_W^2}{N^4 S^4/(P^2K)}
    \lesssim \frac{K^2}{F^2D_*^2}
    \le A^{-.149630+o(1)} .
\]
Indeed \(2(h-f)=4q-2\le.250000\) at the actual upper \(q=.5625\), while \(2\log_A D_*=.399630\). Consequently triangle in the same norm permits replacing \(F\) by \(F^{\mathrm{prod}}\), independently of whether the earlier whole-unit left AP centering is used. There is no assertion that any projected sample is contractive in this norm, or that the all-distinct signed covariance, its arbitrary masked versions, or the original pointwise statement follow from this replacement. The surviving array has mean zero in the large right-product coordinate for every fixed small product coordinate; its entries still carry the actual \(k,t\)-dependent AP waves and subtraction.

[Finite signed CRT / Haar checker](check-right-product-d5-haar.py).
