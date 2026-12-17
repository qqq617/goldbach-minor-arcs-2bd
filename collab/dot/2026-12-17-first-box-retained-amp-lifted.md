# First-box retained amplifiers: remove all actual lifted local factors

Scope: the physical positive comparison of 192207e8 after the exact conditional-principal cleanup of 382c84ea. It removes, with all their mixed cross terms, the actual centered amplifiers \(a\mid g\). The remaining comparison has distinct \(a,b\), both coprime to the true \(g\), hence both local optional cusp characters are genuine prime-modulus nonprincipals. Neither this reduction nor the cusp interface claims cancellation in that remaining signed covariance.

## 1. Real lifted positions and the same-a estimate

Keep one of the unchanged common modes and one \(g\asymp G\) shell, \(\delta=1\) and \(g\ll F_*=F/P\). Here \(P=A^{.018}\), \(f=\log_A F=x+y+d_{\log}-q\). On the exact correlated Box-I frame
\[
                       f-3(.018)\le-.006240 .
\]
Thus \(g<P^2\) for large \(A\); two distinct actual amplifier primes from \((P,2P]\) cannot both divide a real \(g\). This assertion is at the same physical measure, before any cusp or character expansion.

Restrict \(\sum_a\|\mathbf G_a\|^2\) of the retained-amplifier comparison to \(a\mid g\). For fixed \(a\), inside the whole actual same-\(a\) positive square first widen to all classes modulo \(ag\) as in 192207e8, then broaden the smooth \(c,d\) coordinates in the same manner. No sign or condition on unrelated unequal arrays is discarded. The true count for the distinct-\(s,t\) nonzero-\(j\) part is now
\[
 \#\{(g,s,t):g\asymp G,\ a\mid g,\ ag\mid s-t,\ s\ne t\}
       \ll \frac{S^2}{a}\sum_{\substack{g\asymp G\\a\mid g}}\frac1g
       \ll \frac{S^2}{a^2}.
\]
Indeed \(ag\ll F\ll S\); in the representative shell \([G,2G)\) the sum is \(a^{-1}\sum_{G/a\le n<2G/a}n^{-1}\). It is empty if \(2G\le a\), at most \(1/a\) if \(G<a<2G\), and \(O(1/a)\) by a bounded harmonic interval if \(G\ge a\). Fixed top/bottom support constants give the same bound. The original \(a\mid g\) imposes the **same** \(ag\) modulus here: this is not accomplished by replacing \(ag\) with \(\operatorname{lcm}(a,g)\).

Repeat the fixed-\(a\) completion of 192207e8 §3 with \(A'=aA\), the unchanged digit length \(H\), and \(F_*\). The first fixed-index Cauchy square in #301 §3 uses the stricter count \(S^2/a^2\) instead of \(S^2/a\), still with the true bound \(1+\sqrt{A'F_*}/S^2\). The second positive spectral square is unchanged, not assumed to have any further support gain. The continuous, holomorphic and nonunit-\(j\) branches gain the same \(a^{-1/2}\) from their first position count in the Cauchy of #301 §3. Relative to the already proved distinct bound this supplies another \(P^{-1/2}\), giving worst \(-.015875\) in \(W\) units. The literal digit diagonal has \(O(G/a)\) possible \(g\)'s per \(a\) before the absolute sum over \(O(P)\) amplifiers. On its original \(G^2 P H/S\) relative envelope this multiplies by \(P^{-1}\), so the new bound is \(G^2 H/S\), with worst \(-.027970\). For \(j=0\) nonzero difference and for same marked prime nonzero-\(j\), keep the fixed-\(a\) absolute per-position estimates of 192207e8 without claiming a new saving. Their exponents remain \(-.217180,-.055605\). Thus the whole restricted genuine equal head has exponent at most \(-.015875\).

## 2. Exact signed cross deletion on the same centered vectors

Use precisely the vectors \(\mathbf G_a,\mathbf P_a,\mathbf C_a\) of 382c84ea and its common physical measure; in particular the term at \(a\mid g\) is centered among the \(a\) lifts of the shared unit class, not by the ordinary \(1/(a-1)\). Put
\[
  \mathbf L=\sum_{a\mid g}\mathbf C_a,\qquad
  \mathbf O=\sum_{a\nmid g}\mathbf C_a,\qquad
  \mathbf C=\mathbf L+\mathbf O .
\]
At each outer position there is at most one term of \(\mathbf L\); consequently
\[
 \|\mathbf L\|^2=\sum_a\|{\bf1}_{a\mid g}\mathbf C_a\|^2
 \le 2\sum_a\|{\bf1}_{a\mid g}\mathbf G_a\|^2+
     2\sum_a\|\mathbf P_a\|^2 \lesssim A^{-.015875}
\]
in the same \(W\)-ratio units. The last principal norm is the full exact per-\(a\) norm already paid by sign randomization in 382c84ea, and its use is only on positive squares. Also \(\|\mathbf C\|^2\lesssim A^{.011125}\) by the already proved crude full-gated \(a\)-Cauchy and principal bound on that same measure. Therefore
\[
 \big|\|\mathbf C\|^2-\|\mathbf O\|^2\big|
 \le 2\|\mathbf C\|\,\|\mathbf L\|+\|\mathbf L\|^2
                      \lesssim A^{-.002375}.
\]
This accounts for all mixed terms; it is not just a bound on the square of the lifted subspace. The ordinary equal-\(a\) sum is a subset of the already paid positive centered equal head. The remaining signed comparison is precisely the distinct \(a,b\) ordinary centered trace with \(a\nmid g,\ b\nmid g\). If applying the optional cusp rerun later, retain its true units and CRT projection before broadening. No estimate is transferred to an arbitrary signed intersection or a different first variance.

[Exact lifted count, mixed identity and rational margins](check-first-box-amp-lifted.py).
