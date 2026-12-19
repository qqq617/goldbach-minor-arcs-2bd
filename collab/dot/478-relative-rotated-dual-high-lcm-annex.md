# #478 primitive rotated return: large joint literal dual lcm

Use exactly the pre-Poisson primitive divisor-one holomorphic rotated term and actual real test of [the unitary gcd and axis estimate](478-relative-rotated-dual-unitary-gcd-and-axis.md). Retain the same true signed k,h, both Voronoi amplitudes, geodesic modulus \(QC\sqrt T\), actual \(W,V_D,C_*\) and full original harmonics. This is a separate selector on the positive integer indices m,v already present in that exact regenerated expression:
\[
 d_m=(m,C),\qquad d_v=(A v,C),\qquad d_\vee=[d_m,d_v]\ge A^{.388000}.
\]
There is no unitary gcd restriction. Both individual gcds may be below the threshold. The strict normalized exponent is the same \(-.00159625\) in the same scales and with the same allowance. The strongest earlier full \(C\mid m\) estimate remains separate; on overlaps only one result need be used. No conclusion for low joint lcm, for an arbitrary mask on earlier or returned signed spectra, for other Hecke divisors, or for Maaß.

## 1. Exact local structure, signs and common full powers

Let \(Q=rp,\ T=t_1t_2\), \((C,T)=1\), \(c=QC\). Set
\[
 g_c=(d_m,d_v),\qquad e_m=d_m/g_c,\qquad e_v=d_v/g_c,\qquad e=e_m e_v.
\]
At a prime \(\ell^a\parallel C\) let \(i,j\) be the two gcd valuations clipped at a. Outside Q, if \(i\ne j\) and \(\min(i,j)<a-1\), factor the common smaller valuation in the \(\ell^a\) Kloosterman sum. The remaining exponent is at least two and one argument is an \(\ell\)-unit while the other is not. The last-digit root translation then gives zero. Thus outside Q an unequal pair on a nonzero term must be exactly \(\{a-1,a\}\). At \(\ell\mid Q\) with \(\ell^a\parallel C\) the actual modulus exponent is \(a+1\); unequal *clipped* valuations necessarily have minimum at most \(a-1\), so all those terms vanish. Equal clipped valuations \(a\) at a Q-shared prime need no additional condition: the remaining prime modulus after reduction genuinely retains the two reduced arguments, which can be units or nonunits.

It follows that on the passing profiles \(e\) is squarefree and \((e,QC/d_\vee)=1\). Let \(g_0\) be the product of the full C-primary powers in \(g_c\) outside Q. Those powers have both arguments zero, giving **\(\varphi(g_0)\)** rather than \(g_0\). At every remaining common prime factor in \(g_c/g_0\), factoring it out from the Kloosterman sum gives exactly \(g_c/g_0\) unit lifts, because each such prime remains in the reduced modulus. The remaining asymmetric primes of e have exactly one argument zero and the other a unit, so their factors are exactly \(-1\). CRT therefore gives
\[
 S_{QC}(m,A v\bar T)
   =\frac{g_c}{g_0}\,\varphi(g_0)\,\mu(e)\;
       S_{QC/d_\vee}\!\left(
             \frac{m}{d_m}\overline{e_v},
             \frac{A v}{d_v}\,\overline{T e_m}\right)
\]
on the passing profiles above, and zero on the unequal forbidden profiles. In deriving the last two arguments, factoring \(g_c\) and splitting off e multiplies the remaining column arguments by \(\bar e\); \(m/g_c=e_m(m/d_m)\) and \(Av/g_c=e_v(Av/d_v)\). Thus the opposite-side \(e_m,e_v\) inverses and their true signs have not been discarded from the exact formula. The nonzero clause is only a necessary profile condition; the displayed residual Kloosterman sum can itself vanish.

Since \((m/d_m,C/d_m)=1\) and \(C/d_\vee\mid C/d_m\), any remaining Weil gcd factor is at most \((m/d_m,Q)^{1/2}\). This includes the actual Q-shared case; no unit restriction is imposed at those residual prime factors.

## 2. Positive counts only for the genuine high-lcm selector

At fixed \(C,d_m,d_v\), the m list weighted by \((m/d_m,Q)^{1/2}\) has total size \(O_*(W/d_m)\), by the nonzero multiples and bounded Q-divisor expansion in the narrow proof. The v list obeys the actual \(d_v\mid A v\), giving \(O(V_D(A,d_v)/d_v)\) positive indices, empty when its progression has no representative. This accounts for actual A-divisibility rather than replacing the condition with \(d_v\mid v\). Using \(\varphi(g_0)\le g_0\) and the Weil bound at the remaining modulus, the arithmetic factor behind \(1/(QC\sqrt T)\) is at most
\[
  O_*\left(\frac{W V_D (A,d_v)}{d_m d_v}
                   g_c\sqrt{\frac{QC}{d_\vee}}\right)
   =O_*\left(W V_D\sqrt{QC}\ d_\vee^{-3/2}(A,d_v)\right).
\]
For each fixed \(d_\vee\mid C\) the number of admissible pairs is at most \(\tau(d_\vee)^2\), since both d_m and d_v are divisors of their lcm. Use \((A,d_v)\le(A,d_\vee)\) and sum that true divisor-level profile multiplicity at subpower cost. The resulting C sum is precisely the scalar majorant in the narrow proof,
\[
 O_*\left(\frac{W V_D}{S^2}\sum_{C\asymp C_*} C^{-1/2}
              \sum_{\substack{d_\vee\mid C\\d_\vee\ge A^{.388000}}}
                           d_\vee^{-3/2}(A,d_\vee)\right).
\]
The positive C multiples count \(O(C_*/d_\vee)\) has no spurious endpoint, and the same gcd divisor average leaves \(O_*(W V_D\sqrt{C_*}A^{-3(.388000)/2}/S^2)\). The unchanged original normalizer and all actual real allowances from the narrow proof give exactly \(-63850/40000000\). This argument uses no cancellation of \(\mu(e)\); that exact sign and the two opposed inverse columns are retained only for further work on the unestimated low joint lcm.

The finite check includes common full powers (\(\varphi(g_0)\)), asymmetric partial powers, both exclusive sides, Q-shared equal/saturated and forbidden unequal valuations, actual shorter \(A\)-supported v progressions, and empty positive endpoints.
