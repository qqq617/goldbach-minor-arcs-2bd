# True prime-column sixth trace: canceled right conductors and rational zero

This is a signed-sum deletion in the **actual** prime-column sixth norm of 064dfb78, after the actual row-label deletions in 1e6452c6. It does not apply to the mixed integer outer extension or to D8. All six short digit factors are the original ones; no enlargement of the primes or sample is used.

Let \(c=ur\asymp C=NS\) be a true level. The three actual rows are \(X_i=A g_i\bar d_i\bmod c\), where \(d_i,u\asymp N\) are primes, \(d_i\ne u\), \(u-d_i=\ell_i g_i>0\), \(g_i\ll F\), and \(\ell_i\asymp P\). The \(d_i\)'s are pairwise distinct, as are the \(\ell_i\)'s in the current residual. The three right primes \(p_i\asymp S\) are pairwise distinct and different from \(r\); left and right ranges are separated. All indicated original units and weights stay in place. Equal values of \(g_i\), or of individual digit values in different slots, are allowed.

Open the three factors and their three conjugates. With the cyclic choice of sign, the phase is \(e_c(A\xi)\), where evaluation of the rational modulo \(c\) uses its unit denominator and
\[
 \xi=\sum_{i\bmod3}\frac{g_i}{d_i}
                 \left(\frac{a_i}{p_i}-\frac{b_i}{p_{i+1}}\right),
 \qquad 0<|a_i|,|b_i|\ll_{\log} H .
\]
The cap tails can be truncated with arbitrary negative power as in the original comparison. Define
\[
 W_i=g_i a_i d_{i-1}-g_{i-1}b_{i-1}d_i,\qquad
 \xi=\sum_i\frac{W_i}{p_i d_i d_{i-1}} .
\]
Every \(W_i\ne0\): otherwise reduction modulo \(d_i\) contradicts \(0<|a_i|<d_i\) and \(d_i\nmid g_i d_{i-1}\). The reduced denominator of \(\xi\) lacks \(p_i\) if and only if \(p_i\mid W_i\). This is an equality about the **rational** number, independent of its reduction modulo \(c\). Similarly, if the reduced denominator lacks \(d_i\), then \(a_i p_{i+1}\equiv b_i p_i\bmod d_i\), by reducing the numerator at that prime. No such inference is made from a modular vanishing at \(u\) or \(r\).

## 1. Exact rational zero

When \(\xi=0\) all three \(p_i\mid W_i\), and all three indicated \(d_i\)-congruences hold. Freeze the actual rows, \(u,r\), and the five digits other than \(a_i\). Both \(W_{i-1}\) and \(W_{i+1}\) are now fixed nonzero integers; their prime divisors give only \(A^\epsilon\) choices for \(p_{i-1},p_{i+1}\). Set \(t_i=W_i/p_i\ne0\). Its support satisfies \(|t_i|\ll_{\log} FHN/S=o(N)\). Reducing the exact equation for \(W_i\) modulo \(d_i\), using the \(d_i\)-congruence and \(p_i\ne d_i\), gives
\[
 t_i\equiv g_i d_{i-1} b_i\overline{p_{i+1}}\pmod {d_i}.
\]
Thus \(t_i\) is fixed (if it exists) and is a unit modulo \(d_{i-1}\) by its nonzero short support. The congruence
\[
 p_i\equiv -g_{i-1}b_{i-1}d_i\overline{t_i}\pmod {d_{i-1}}
\]
leaves \(O(1+S/N)\) possible integers in the genuine prime interval. For each one the exact identity for \(W_i\) recovers \(a_i\). Neither of these counts widens the summed signed term.

There are \(O(N S)\) true levels, at most \(A^\epsilon N\) true rows per level (use divisors of \(u-d_i\)), and \(O_{\log}(H^5)\) five-digit choices. Absolute multiplication by the genuine bounded caps/weights is harmless on this selected slice. Hence the mass divided by \(C^4\) is
\[
 \ll A^\epsilon \frac{H^5}{S^3}(1+S/N).
 \tag{A}
\]
In the actual box, the exponent is \(5h-2\sigma-\nu\le-.126745\) on the original simultaneous corners. This proof also applies whenever all three rational right primes and **any one** rational left row prime cancel (choose that row as \(i\)), without requiring \(\xi=0\).

## 2. Modular axes inside the same rationally canceled-right class

Now assume all three \(p_i\mid W_i\), but make **no** assumption about cancellation of a left \(d_i\). Put \(t_i=W_i/p_i\) and \(D=d_1d_2d_3\). Thus \(\xi=B_L/D\), \(B_L=\sum_i t_i d_{i+1}\), all rational \(t_i,D,B_L\) independent of the final evaluation of this phase modulo \(ur\).

* Let \(\Omega_u\subset\mathbb Z/u\mathbb Z\) be a fixed set for the true \(u\), or more generally a set fixed together with the rows and the five frozen digits **before** choosing either \(a_i\) or \(p_i\); it may also depend on the true \(r\) and the other two right primes. Suppose \(|\Omega_u|\le B\). In the sector \(A\xi\bmod u\in\Omega_u\), freeze the same five digits and recover the other two right primes from their unaffected \(W\)'s first, as above. Each value in \(\Omega_u\) fixes \(t_i\bmod u\) because \(A,D,d_{i+1}\) are units. Its signed interval of size \(o(N)\) again determines the integer, and the \(d_{i-1}\)-progression and exact digit recovery are unchanged. The bound is \(B\) times (A), simultaneously for the true weights, so \(B\le A^{.1266}\), including just the modular \(u=0\) frequency, is affordable with strict margin. This is not a claim about a set depending on the recovered digit or prime.
* For \(r\mid B_L\) with \(B_L\ne0\), freeze \(u\), the actual rows and all six digits first. The set of actual row labels \(d,g,\ell\) prior to imposing the right-unit gates is a function of \(u\) only, bounded by \(A^\epsilon N\); leaving the \(r\)-dependent exclusions until later is lawful for this upper count. All three \(p_i\)'s are divisor-level from the nonzero \(W_i\)'s. The remaining true \(r\) is a divisor of the nonzero bounded integer \(B_L\), hence also divisor-level. The mass divided by \(C^4\) is \(\ll A^\epsilon H^6/S^4\), with worst exact exponent \(6h-4\sigma=-.284330\). The \(B_L=0\) term is precisely §1; never apply a bound for divisors of zero. This proves the true modular \(r=0\) class within the same three-prime rational cancellation gate.

These are literal frequency restrictions in the expanded signed true norm. The price is absolute only for each selected paid set, not for its complement. The two narrowings can be used individually; their intersection is a subset of either positive upper count. Rationally nonzero phases with surviving right factors in their denominators, in particular their modular-zero branches, are not estimated here. Nor is a bound proved for the nonzero wide phase after all three right primes cancel.

[Exact rational and modular audit](check-first-box-prime-column-rational-zero.py).
