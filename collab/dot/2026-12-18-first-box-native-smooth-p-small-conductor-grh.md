# Smooth-p opposite variance: a GRH bound for the small artificial reduced conductor

Assume **Dirichlet GRH** as in the frozen reduction. Use the [native opposite smooth-p comparison](2026-12-18-first-box-native-opposite-smooth-p.md) and its [compatible artificial left-unit cleanup](2026-12-18-first-box-native-smooth-p-left-unit.md). The outer \(p\) is still a **smooth integer** in a compact interval \(p\asymp S\), not a prime. With the actual right-prime weights of the \(56\) cell, the row-packet terms with \(p/(p,Agk)\le A^{.0023}\) can be removed in the same positive norm. This is a conditional special axis of the smooth extension, not a gain on the generic high-lift sector and not a claim for arbitrary bounded right-prime coefficients.

## 1. Legitimate weight preparation for this GRH use

The actual right \(r\) slot is the true prime \(V\) of [#531](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/531-only-one-right-pair-in-the-first-box.md) and [#446 §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/446-six-remaining-right-factorizations-in-two-boxes.md). Its original role weights are the true prime interval, the fixed omitted prime divisors of \(A\), and the separated \(\log(D_5V)=\log D_5+\log V\) factor from [#445 §1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/445-the-union-of-right-divisor-intervals.md), with the product comparisons of #531 retained. Left coefficients may remain bounded by their old log envelopes. The generic arbitrary bounded \(r\)-role coefficient option of #517 is not used in this note.

Here arrange the admissible product comparison modes as **continuous log Fourier modes** \(r^{i\tau}\), not a literal rounded-log coefficient. This is an alternative realization of the same finite separation in [#306 §4](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/306-three-right-groups-in-the-high-range.md): the finite comparisons involve integer products/ratios of polynomial height. Distinct admissible ratios, hence their bounded-range logarithms, are separated by \(A^{-O(1)}\). Place each threshold strictly between the admitted and excluded levels (assigning equality according to the original exact predicate), and use a smooth indicator with polynomially small transition smaller than the resulting separation. Periodize on a log interval containing the finite comparison range. Its Fourier coefficients have total absolute sum \(O(\log A)\), by the interval bound \(O((1+|j|)^{-1})\) and higher derivative decay beyond a sufficiently large polynomial height. Truncate at a still larger fixed polynomial height with any chosen polynomially negligible pointwise tail, before the old positive comparison. Thus the real Mellin twists have \(|\tau|\le A^{C_1}\) for a fixed \(C_1\); any omitted tail is negligible over the polynomial-size original label set. The smooth separated modes of the \(m\)-Poisson arch satisfy the same requirements (or have their usual integrable smooth mode tail). The ordinary right endpoint, logarithms, and the remaining fixed-mode smooth factors have \(A^{o(1)}\) variation after removing \(r^{i\tau}\).

Use the actual prime input in [#065, GRH prime-sum formula](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/065-subpower-short-factor-window-under-grh.md): for nonprincipal \(\chi\bmod q_0\), \(q_0\le A^{C_2}\), real \(|\tau|\le A^{4C_2+10}\) and endpoints \(x\le A^{C_2}\),
\[
  \sum_{r\le x,\ r\ {\rm prime}}\log r\,\chi(r)r^{i\tau}
       \ll_{C_2}\sqrt x\,(\log(2A))^{O_{C_2}(1)} .
\]
Choose \(C_2\) fixed large enough for all retained mode heights and levels. This input includes induced nonprincipal characters (the finitely many omitted primes are harmless), and has no multiplicative \(|\tau|\) loss. Partial summation only on the other bounded-variation factors, after this twisted prime estimate, permits any of the actual fixed modes. The principal character will instead be bounded directly with its exact normalized Ramanujan coefficient.

## 2. Exact opposite reciprocity and GRH size

On the cleaned artificial p support, \((p,u d r)=1\), and the exact atom (1) of the smooth-p variance also equals
\[
 e\!\left(\frac{Ak}{d\ell p r}\right)
               e_{d p}(-A g k\,\overline{u r}),\qquad g=(u-d)/\ell\ne0.
 \tag{1}
\]
Indeed \(g/d\equiv-1/\ell\pmod u\), so the old two \(u,r\) fields reassemble into \(e_{ur}(Agk\,\overline{dp})\). Reciprocity with \((ur,dp)=1\) gives the above real factor by \(d+\ell g=u\). This derivation never inverts \(p\) at \(\ell\), so it is exact on the smooth integer extension, not only on original primes.

Let \(b=(p,Agk)\), \(m=p/b\), and \(B_*=A^{.0023}\). On a flagged summand \(m\le B_*\), the last phase is exactly \(e_{d m}(\theta\,\overline r)\) with \(\theta=-Agk\,\bar u/b\pmod{dm}\) (equivalently \(-(Agk/b)\bar u\)). The coefficient is a unit: \(A gk/b\) is coprime to \(m\) by the exact gcd reduction, and to the true prime \(d\) because \((d,A)=1\), \(0<|g|,|k|\ll d\), and \((p,d)=1\). This works for both signs of g and k. The real factor in (1) is a smooth bounded-variation \(r\)-weight: its normalized derivative cost is \(O(1+AK/(NP S^2))=A^{o(1)}\) on every effective band, including smaller K. The extra exclusions \(r\mid p\) and \(r\mid A\) remove only divisor-many primes and can be accounted for in the same bound.

On the units modulo \(q_0=dm\), the normalized multiplicative transform of \(e_{q_0}(\theta\bar r)\) has squared norm 1 by Parseval, so its \(\ell^1\) norm is at most \(\sqrt{\varphi(q_0)}\). Its principal coefficient is exactly \(\mu(q_0)/\varphi(q_0)\) since \(\theta\) is a unit, including imprimitive/composite \(m\). Bounding the principal prime sum trivially and the others by #065 shows for every fixed \((\ell,t,k,p,u,d)\) on this axis
\[
 \left|\sum_{\substack{r\ {\rm actual}\\r\nmid p}}
     b_r\,e(Ak/(d\ell p r))e_{dm}(\theta\,\overline r)\right|
  \ \lesssim\ \sqrt{S d m}+\frac{S}{\varphi(dm)}
  \ \lesssim\ \sqrt{S N B_*}.
 \tag{2}
\]
This uses no primality of \(p\) or \(m\).

## 3. Same positive norm and exact scope

Split the opposite packet before its r-sum into these flagged \(d\)'s and its complement. Let \(M_p\) count flagged actual \(d\) at fixed \((\ell,t,k,u,p)\). For every fixed ordered \(d,d'\) in this AP, the number of artificial \(p\)'s for which both are flagged is at most \(A^\epsilon B_*\): for just the first flag, write \(p=m b\) with \(m\le B_*\) and \(b\mid Agk\), a nonzero integer of polynomial height. Hence \(\sum_p M_p^2\lesssim B_*F^2\) uniformly in the true outer \((\ell,t,k,u)\). Apply (2) inside the actual opposite sum for each flagged \(d\), then square and sum \(p,u\), in precisely the positive norm of the smooth-p comparison:
\[
 {\cal M}_{\rm flagged}\lesssim P^2 K\,S N B_*^2 F^3 .
\]
Its ratio to the same sufficient target \(P^2 F^3 S^3/K\) is
\[
 K^2N B_*^2/S^2\le
 A^{3z+2q-2+2(.0023)+o(1)}\le A^{-.000250+o(1)} .
\]
Here \(K\lesssim H A^{o(1)}\) and we used \(3(.29005)+2(.5625)-2=-.004850\) before the \(B_*^2\) cost; smaller bands only improve the bound. The unchanged norm triangle now pays the flagged rows and their interactions, without a cancellation assertion about any arbitrary expanded mask.

For use in the **same** squared comparison, the diagonal and one modular strip remain available after this split. Indeed the bad local r-packet without its opposite sum is bounded by \(M_p\), so its summed r-local second moment at fixed \((\ell,t,k)\) is \(\lesssim S B_* F^3\ll S^2F^2\). The old second moment for the complementary packet then follows by the two-term triangle, and the literal strip Schur argument is unchanged.

If one also uses the small-lift bounds of [the smooth-p low-lift comparison](2026-12-18-first-box-native-smooth-p-low-lift.md), the new flag depends on k and must **not** be inserted unchanged into the old aperture. For fixed \(p,g\) let \(P_g=p/(p,Ag)\); then \(m=P_g/(P_g,k)\). Either the flag or its complement expands exactly as \(\sum_{a\mid P_g}c_a1_{a\mid k}\) by finite Möbius on divisors, with total coefficient cost divisor-level. A two-slot product of these finite masks gives lcm divisibility \(a\mid k\) (still \(a\mid p\)). Expand each as \(a^{-1}\sum_{j\bmod a}e(kj/a)\), of absolute mass one. In the old k-Poisson this changes the real arch shift \(\gamma_p\) to \(\gamma_p+j/a\) in **every** term; the old integer \(w\)-residue and equation for \(n\) are unchanged. The true small-lift counts re-pay with \(\|\widehat W\|_\infty\) and the same p-divisor bound, since the modulations are summed after fixing p. The corresponding truncated uniform counts also re-pay by \(\sum_{p\asymp S}w_p(p/S)/p=O(1)\) with divisor envelopes; the completed scalar still vanishes exactly, as the real shift disappears at \(W(0)\) and \(p/K\) excludes every nonzero alias of that scalar. But the individual modulated large-lift terms can have centers shifted on the **full c scale**; one must keep all such shifts, not claim the unmodulated \(c/K\) aperture for them. The original unmasked high-lift comparison retains its original aperture. No estimate on the generic high-lift discrepancy in either setup is asserted.

[Exact arithmetic checker](check-first-box-native-smooth-p-small-conductor-grh.py).
