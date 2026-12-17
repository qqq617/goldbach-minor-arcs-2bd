# First box E2: pooling true right moduli for stable u-contrast sets

This is a strengthening of Section 4 of [the one-table comparison](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/8e6d4664), on the same true r and possibly composite u levels, actual right coefficients, and fixed positive dyadic g-shells. It is an exact signed u-contrast selector, not a new positive norm or a conclusion for dense \(\mathcal E_2\).

At fixed \((u,r,g)\), prescribe \(J_{u,r,g}\subset\mathbb Z/u\), independent of \(\ell\), and allow any extra \(\nu\bmod r\) selection depending on \((u,r,g,t)\) but not \(\ell\). Suppose
\[
 |J_{u,r,g}|\le M_0,\qquad
 \left|\bigcup_{\text{true }r}J_{u,r,g}\right|\le M_1 .
 \tag{1}
\]
In particular the sets may just be \(J_{u,g}\), independent of \(r\), with \(M_0=M_1=M\). With \(E_*=N^2S^3\), the retained signed sum satisfies
\[
 \boxed{\displaystyle
 \frac{|\mathcal E_2[J]|}{E_*}
 \ll A^\epsilon\sqrt{M_0M_1}
       \left(\frac{H^2}{N\sqrt P}+\frac{H}{\sqrt{NPS}}\right).}
 \tag{2}
\]
At the box corners the exponents are at most \(-.1157375\) and \(-.273540\), respectively. In particular one may take \(M=A^{.1155}\) (margin .0002375) in the \(r\)-independent case. This is separate from the arbitrary \(r\)-dependent support bound without a small union in the cited note.

## Pooling before the coefficient square

Use the exact coefficient \(\gamma_{u,r,g,t}(\nu)\) from the cited proof, keeping both original digit slots and all actual gates. For each fixed \(u,r,g,t\), the injective actual r-row map and Cauchy as there cost
\[
 \sqrt{PS}\,\|\gamma_{u,r,g,t}\|_2 .
\]
Cauchy across the at most \(O(NSF M_0)\) chosen outer slots is taken only *after* this step. It remains to bound their grouped coefficient energy. In its exact positive square, expand and dominate the weights by absolute values. Extra \(\nu\)-selector gates can now be dropped, but retain the common \(t\bmod u\) gate. Enlarge the selected \(t\)'s for each \(u,g\) only to the fixed union in (1); no new \(\ell\)-dependent coefficients are introduced.

A two-slot rational record has \(D=pq\), \(n=aq-bp\ne0\); its reduced rational frequency is \(n/D\), because \(p,q\) are distinct primes, \(a,b\) are genuine nonzero short digits, and \(p\nmid n,\ q\nmid n\). For any two records at one \(u,g,t\), their collision at the genuine \(r\) implies
\[
 r\mid \Delta=nD'-n'D,\qquad D'=p'q'.
\]
This holds on the original unit gates \(r\nmid DD'\) before any arithmetic labels are grouped. If \(\Delta\ne0\), fixed right labels and digits determine a nonzero integer of polynomial height, hence only divisor-level many true \(r\). The set of \(t\)'s for this argument is the union already fixed by \(u,g\), and the original weights, even if they depend on \(r\), have already been bounded by their actual common envelope in the positive energy. For every \(u,t\), each record has at most \(O(A^\epsilon S^2H^2/N)\) choices, by the composite-u gcd and nonzero-short-\(b\) count in the cited note. Thus this part of the energy costs
\[
 \ll A^\epsilon F M_1\,S^4H^4/N .
\]
If \(\Delta=0\), equality of reduced rationals fixes the common unordered pair of right primes. For a fixed denominator order a second digit pair is uniquely recovered (their differences must be multiples of the respective prime, below the short length); the reversed order just swaps digits and signs. At most two ordered second records arise per first one. Here the actual number of \(r\)'s costs \(O(S)\), yielding
\[
 \ll A^\epsilon F M_1\, S^3 H^2 .
\]
These two cases include all shared right labels in the coefficient square; no artificial exclusion of repeated prime labels across the two records is needed. The old full same-slot \(p=q\) block of \(\mathcal E_2\) is already paid before this comparison.

The two bounds, multiplied after taking their square roots by \(\sqrt{PS}\sqrt{NSF M_0}\), give (2) after \(FP=N\). The exact exponents are \(2h-z-(q_0-\sigma)/2\) and \(h-(z+q_0)/2\). If combining with the prior principal and sparse r-contrast cuts, use their prescribed common \(I_r\) independent of \(\ell\); intersections remain bounded by (2), since the coefficient square here allowed the extra \(\nu\)-flags before positive expansion. There is still no signed bound for the genuinely dense \(t\)-sum.

[Finite incidence and exact corner checks](check-first-box-pooled-e2-stable-u-contrasts.py).
