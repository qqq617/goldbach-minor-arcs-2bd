# True large common q-divisor in the one-shared modular-slope cross

This pays a specific unequal-q covariance inside the [original q-pooled spectator variance](FirstBoxFactoredEllOriginalSpectatorQPool.md). Keep the same spectator \(P_s\), same genuine left modulus w, distinct active products \(R_s,R_s'\) sharing **one** actual prime, and equality of the two actual modular w slopes. Both q values keep the original scalar, cap and exact unit gates. If
\[
                           a=(q,q')\ge A^{.0519},
\]
the sector is strict at all allowed b. This does not estimate distinct active products without a shared prime, unequal modular slopes, or the remaining covariance. The previously paid same-q overlap is also a subcase when this true threshold holds.

## 1. Exact divisor gates before the spectator sum

Use the actual pooled s, t, t′:
\[
 \ell=R_s s+P_s t,\quad \ell'=R_s' s+P_s t',\quad
       q\mid\ell,\quad q'\mid\ell',\quad h=\ell/q,\ h'=\ell'/q'.
\]
Both divisions are integer divisions. The original \((q,A P_sR_s)=1,\ (q',A P_sR_s')=1\) imply that \(a\) is coprime to **both** actual active products and the chosen true spectator product. No stronger unit condition between q and the other active product is imposed. At a live term \((s,P_s)=(t,R_s)=(t',R_s')=1\) by the exact zero-output removal in the active digit coefficients; this holds even when one of their unit residues arises entirely from the harmonic part.

The integer \(\Delta_t=tR_s'-t'R_s\) is nonzero by the different reduced denominators \(R_s,R_s'\). From the two q gates we get \(a\mid P_s\Delta_t\), hence \(a\mid\Delta_t\). Thus for fixed \(R_s,R_s',t,t'\), recover a by divisors **before summing \(P_s,s\)**. At fixed recovered a the actual spectator congruence is
\[
                 s\equiv \vartheta P_s\pmod a,
                 \qquad \vartheta\equiv -t\,\overline{R_s}\pmod a.
\]
Here \(\vartheta\) is independent of \(P_s,s\).

After choosing \(P_s,s\), both q labels can then be recovered divisor-wise from the **nonzero** \(\ell,\ell'\) (the numerators are units at their exact right products). Now the same actual w and equal true modular slopes, with \(A',b,e,P_s,R_s,R_s'\) all w-units, give \(w\mid (R_s'h-R_s h')\). This is a nonzero integer: \(h/(P_sR_s)\) and \(h'/(P_sR_s')\) are reduced with different denominators since h,h′ are units at their actual right products. Recover w divisor-wise at this point, after the actual q choices and before the n sums. No inverse of q or q′ at w is used.

## 2. Both actual spectator primes averaged on one exact AP

Uniformly for the fixed \(\vartheta\bmod a\) above and any \(1\le a\ll S\),
\[
 \sum_{\substack{P_s=p\,p',\ p,p'\asymp S\\(P_s,a)=1}}
 \ \sum_{\substack{0\le s<P_s\\s\equiv\vartheta P_s\ (a)}} |E_{P_s}(s)|
                 \ll_* \frac{S^2K^2}{a}.
\]
The genuine fixed color, digit weights, exclusions, and caps may be retained; we may positively enlarge their bounded envelope. In fact for each prime
\[
 |D_p(v)|\ll_* \sum_{0<|u|\ll K}1_{u\equiv v\ (p)}+K/p .
\]
This uses the exact nonzero digit support of \(d_p\) and the actual harmonic correction, not positivity of their signed difference. Include all four patterns in the product.

* Both harmonic: \(O(P_s/a+1)\ll S^2/a\) s-positions per product and weight \(O(K^2/S^2)\); sum over \(O(S^2)\) products.
* Spike at p, harmonic at \(p'\): for each true u there is the residue \(s\equiv u p'\pmod p\). Because p is an a-unit, CRT combines this with the a-residue; the count in \([0,P_s)\) is \(O(1+P_s/(a p))=O(S/a)\). Multiply by \(O(K)\) true digits and \(O(K/S)\) harmonic weight, then by the product count. If the spike is at \(p'\) instead, the same calculation uses \(s\equiv v p\pmod {p'}\) and step \(a p'\). Both exact orientations give the bound above.
* Both spikes: \(s=u p'+v p+kP_s\) by the two true prime residues, with \(k=O(1)\) and **both u and v nonzero**. For fixed p,u,k the spectator a-congruence reads
\[
               ((\vartheta-k)p-u)p'\equiv v p\pmod a.
\]
Let \(d_0=(a,(\vartheta-k)p-u)\). Since p is an a-unit, \(d_0\mid v\). There are \(O(K/d_0)\) admissible **nonzero** v, with no \(+1\) obstruction; if \(d_0\) is above the actual digit cap there are none. For each v the \(p'\) options belong to one residue class mod \(a/d_0\), hence \(O(1+S d_0/a)=O(S d_0/a)\). Summing the \(O(SK)\) choices of p,u and the bounded k gives \(O(S^2K^2/a)\). The case \(d_0=a\) is included (then the modulus of the last progression is 1). All original distinctness and right exclusions only reduce this positive count.

Thus this is a two-spectator-prime count averaged over the actual products, not two independent occupancies at a fixed product.

## 3. Actual variance and b scaling

At fixed recovered w the ordinary complete Weil bound on the two Kloosterman factors, and the two sums \(\sum_{0<|n_0|\asymp J_0}\sqrt{(n_0,w)}\ll_*J_0\), give \(\ll_*P^2J_0^2/(e^2W)\), including the true fronts. For each \(R_s,R_s'\) use the exact centered \(\ell^1\) digit norm \(O_*(K^2)\) in each active t variable over the actual \(|t|\ll_*R_s, |t'|\ll_*R_s'\) (the arch is Schwartz). There are \(O(S^3)\) true pairs sharing one prime. Consequently the absolute estimate for this signed sector of the variance is at most
\[
 \ll_* \frac{P^2 J_0^2}{e^2 W}\;
          S^3 K^4 \frac{S^2 K^2}{A^{.0519}} .
\]
The spectator sum is used **after** recovering a but before recovering the q,q′ and w with their divisor costs; the \(A^{o(1)}\) divisor multiplicities are legitimate for their specified nonzero integer carriers. No spectator factor is counted as a uniformly sparse mask.

Apply the actual pooled-q Cauchy front \(QSK\) and divide by \(C^2(SK)^2,\ C=NS\). This gives
\[
 \ll_*\frac{\sqrt S\,K^2}
                  {b\,N^{3/2}\sqrt{g\,A^{.0519}}}.
\]
The exact maximal exponent is \(z/2+\tfrac52\sigma+2q_*-2-\tfrac12(.0519)\le-.0054625\). The \(b^{-1}\) factor gives at most a logarithm even in an unweighted sample-bound sum; the original harmonic b-linear use is stricter. The \(A^\varepsilon\) losses can be chosen below .0000625. No conclusion for the fully disjoint active products or the small actual a complement follows.

[Exact spectator substitution, divisor and exponent checks](check_first_box_ell_original_spectator_large_q_gcd.js).
