# Original direct E: paired right-frequency resonances, and one sparse shifted right residue

This uses the *original* additive four-digit expansion of the same right-completed direct E comparison, not the double-Poisson right axes of the previous note, and not D8. In particular no joint inclusion–exclusion with those nonlocal dual axes is asserted. Fixed common short caps, arbitrary bounded complex digit coefficients at each of the four original right-prime roles, true primes \(u\asymp N,r\asymp S\), and \((ur,A)=1\). As usual an arbitrarily thin power of \(A\) covers smooth effective digit cutoffs; all active digits are nonzero and \(O(A^\epsilon H)\), hence shorter than \(p_i,r\). There is no need for GRH here.

Write \(Q_i\) for a two-prime product (depending on the pairing). Absorb the four original signs into digits. With \(B\) the literal physical residue and \(x=B\bmod u,y=B\bmod r\), a pair \(p,q,a,b\) has
\[
 Q=pq,\qquad n=a q+b p,\qquad
 \lambda_u=n\overline{rQ}(u),\qquad t=a\bar p(r)+b\bar q(r)=n\bar Q(r).
\]
The large prime \(r\) is excluded from the right columns. High-pass removes zero digits, so \(t_i=a_i\bar p_i(r)\ne0\) for each single-frequency role. Completing the actual right \(y\)-coordinate introduces the signed condition \(\sum_{i=1}^4 t_i=0\bmod r\) and factor \(r\). Full right completion is a positive comparison at the original norm, before its signed expansion; the two claims below concern signed pieces of this expansion. The unit-right subtraction would give the separate \(-1\) baseline, not part of these pieces.

Let
\[
 R_u^\circ(x)=\sum_\ell w_\ell\,\mathbf1_{\ell x\equiv-A\ (u)}
 -\frac{P_w}{u-1}\mathbf1_{u\nmid x},\qquad P_w=\sum_\ell w_\ell\ll P .
\]
It is bounded uniformly, since the true \(\ell\)'s are a common short interval injective modulo \(u\); the positive uncentered row is also bounded. All estimates also allow an arbitrary bounded weight in \(u,r,x\), independent of the digit labels and with \(x\) a true unit. The comparison threshold remains \(N^2S^5\). To enforce signed distinctness use a single four-color expectation before any Cauchy: true distinct tuples appear with fixed positive probability, while non-distinct across colors are absent. Under any realization, each two-prime role has bounded ordered factorization multiplicity.

## 1. A common prescribed r-residue: sheared additive #578

Fix \(r\) and choose the integer representative \(z\) of any residue modulo \(r\) (any one common representative is fine). Impose \(n\equiv zQ\bmod r\) in the first pair and use \(-z\) in the other. Put
\[
 \nu=(n-zQ)/r,\qquad
 \frac{\nu}{Q}+\frac zr=\frac{n}{r Q}=O(A^\epsilon H/S^2).
\]
Since \(n\) is primitive modulo \(pq\) and \(r\nmid Q\), \((\nu,Q)=1\). The two additive \(u\)-frequencies in the two pairs sum to
\[
 n_1\overline{rQ_1}+n_2\overline{rQ_2}
       \equiv \nu_1\overline{Q_1}+\nu_2\overline{Q_2}\pmod u;
\]
the \(z\bar r\) shifts cancel exactly. This formula requires the two roles have opposite chosen representatives \(z\) and \(-z\), not separate least positive representatives without accounting for the carry.

Fixing \(p,a,b\) at a given \(z\) gives \((a-zp)q\equiv-bp(r)\). Since \(b\ne0\bmod r\) and \(p\) is unit, the coefficient cannot vanish on an active label. There are only \(O(1)\) choices for \(q\asymp S\) in its residue class; total \(O(A^{O(\epsilon)}S H^2)\). Once \(Q,\nu\) and the ordering are fixed, so is \(n=r\nu+zQ\); its residues at \(p,q\) fix the two short digits uniquely. Thus the squared coefficient mass at fixed \(r,z\) is \(\ll A^{O(\epsilon)}S H^2\), including further arbitrary one-pair deletions.

For clarity the additive large-sieve step is the additive part of [578 §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/578-rational-differences-in-primitive-characters.md), with its [571 §3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/571-primitive-components-at-prime-powers.md) primitive projective input, in this sheared form. Suppose \(Q\ll S^2\) and \(\nu/Q=\lambda+O(1/V_1)\) with the *same* real \(\lambda\), \((\nu,Q)=1\). Here \(\lambda=-z/r\), \(V_1\asymp S^2/(A^{O(\epsilon)}H)\). On the long integer representative \(Y=x+j u\), \(j=0,\ldots,\lfloor V_1\rfloor\),
\[
 e_u(\nu Y\bar Q)=e_Q(-\nu Y\bar u)\,
            e(\lambda Y/u)\,
            e\!\left(V_1(\nu/Q-\lambda)\frac{Y}{uV_1}\right).
\]
The middle factor is outside the entire frequency sum, so is irrelevant in its squared absolute value. The final factor, multiplied by a common fixed cutoff in \(Y/(u V_1)\), has an integrable Fourier envelope uniform over the right coefficient labels, since \(V_1(\nu/Q-\lambda)\) is bounded. Every real mode therefore has the *same* shifted label set, coefficients bounded by their original sizes times a decaying scalar envelope; no u-dependent \(\nu\) or \(z\) is chosen. At each \(Q=pq\), use the primitive projective component: \(\nu\) is a unit and at most a bounded number of its integer lifts occur in any residue class, because \(|\nu/Q-\lambda|\ll 1/V_1\). The unit \(x\) ensures \((u,Y)=1\). Apply the anisotropic primitive large sieve with aspect \(V_1\), then divide by the \(\asymp V_1\) representatives. Exactly as in 578, the area terms are \(N^2+S^4/V_1\), with only divisor-level loss for two prime factors. Consequently the single pair exponential sum \(L_{r,z}(u,x)=\sum b_{Q,\nu} e_u(x\nu\bar Q)\) satisfies
\[
 \sum_{u,x\ {\rm unit}}|L_{r,z}(u,x)|^2
 \ll A^{O(\epsilon)}(N^2+S^2H)\, S H^2
 \ll A^{O(\epsilon)} S^3 H^3 .
\tag{1}
\]
The same proof for coefficient subtables partitioned by an additional label \(t\) bounds the sum of (1) over \(t\) by the same full squared coefficient mass, provided each original pair has a unique \(t\) and fixed \(r,z\). In particular this does not multiply by the number of \(t\) values.

Now fix one pairing of the four original digit roles, and any set \(\mathcal Z_r\subset\mathbb F_r\) depending on \(r\) alone, of cardinal at most \(Z\). For each \(z\), Cauchy in \(u,x\) for the two paired tables under the bounded center, then summation over \(r\) and the exact factor \(r\), gives
\[
 \ll A^{O(\epsilon)}S^5H^3 Z .
\tag{2}
\]
In particular \(Z\le A^{.1218}\) is paid in this designated pairing: normalized by \(N^2S^5\), the exact worst exponent is \(\max(3h-2\log_A N)+.1218=-.000095\). Choose all preliminary smooth-tail powers \(\epsilon\) sufficiently smaller than this strict margin. If \(z\) is chosen differently for each \(u\) or \(x\), the fixed shifted coefficient table in (1) is not available. No union over three broad adaptive sets is claimed.

## 2. All three exact zero-pairings by finite inclusion–exclusion

There are three ways to split four nonzero residues \(t_1,\ldots,t_4\) with \(\sum_i t_i=0\) into two pairs. A zero-pairing asks both pair sums to be \(0\) in \(\mathbb F_r\). Each alone is (2) with \(Z=1\), costing normalized \(\ll A^{O(\epsilon)}H^3/N^2\). This analytic estimate applies also to a crossed pairing, not just the original two-corner ordering.

Any intersection of two different zero-pairings has exact pattern \((t,-t,-t,t)\) after permuting roles, with \(t\ne0\). Use one pairing in the intersection and retain the extra common \(t\) (or \(-t\) on its other pair) as a shared label. Cauchy over \((u,x,t)\) now uses the final observation of §1, with \(\lambda=0\): the coefficient mass over all \(t\) is no larger than that of the original pair, because each pair determines \(t\) exactly. Taking out the true \(r\) factor and summing true \(r\) therefore gives the same bound, not the bound for a single missing equality on a different side. All three zero-pairings at once are impossible: the third requires \(2t=0\) and \(r\) is odd. Finite signed inclusion–exclusion now pays their whole union at normalized exponent at most \(-.121895\).

This leaves the genuine r-indecomposable 4-term frequencies (no two nonzero terms cancel modulo the true right prime). It is an actual subfamily of the original direct-E comparison. Neither it nor the one-pair sparse-z extension estimates their dense complement, alters the earlier angular \(|d|\le A^{.121}\) theorem, or proves D8.

[Exact original digit/phase, finite intersection and endpoint checker](check-direct-E-native-right-pair-residue.py).
