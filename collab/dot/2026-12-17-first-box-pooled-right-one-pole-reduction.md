# First box: one global pole and exact right/r averaging in the same-orientation moment

This is a **separate sufficient comparison** obtained by Cauchy from the different-\(j\), four-distinct-right term of the smoothed positive norm [a76a7b4a](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/a76a7b4a). It pays every completed \(d\)-frequency with a right prime divisor, and also the \(r\)-divisible frequency and all their intersections, in the new same-orientation moment. It neither estimates the remaining unit frequencies nor declares these projections on the original signed \(W\). No independent earlier right-residue or physical-lift masks are used.

## 1. Legal group Cauchy, same left denominator

Fix a four-role color realization for the already distinct primes in \(W\), multiplying its expectation by \(4^4\). The product is
\[
 T_1(c_j,x_j^+)\,\overline{T_2(c_j,x_j^-)}\,
 \overline{T_3(c_k,x_k^+)}\,T_4(c_k,x_k^-),\qquad j\ne k .
\]
The two pairs of equal signs of orientation (the plus rows together, and the minus rows together) need not have the same caps as one another, but each table keeps exactly its own supported prime coefficients and original digit caps. Cauchy over the actual outer tuples bounds this signed sum by the product of the square roots of the nonnegative two-table mixed square masses, one on plus rows and the other on minus rows. The bounded outside coefficients can be kept under their absolute values; for each of the two nonnegative upper moments it is valid to bound them by the fixed containing caps. We handle nonunit \((d',\ell)>1\) rows by the already paid part of a76a7b4a, so the following positive moment only needs the unit rows.

In plus orientation, set \(d=d'-h\ell\), \(g_1=j+h,\ g_2=k+h\); in minus orientation use \(d=d'\), \(g_1=j,\ g_2=k\). In either case \(g_1\ne g_2\), \(u_i=d+g_i\ell\), \(c_i=r u_i\), and on the actual unit rows
\[
 X_i\equiv-A/\ell\pmod{u_i},\qquad X_i\equiv A g_i/d\pmod r .
\]
For fixed \(d,\ell,g_1,g_2,r\) the discarded index \(h\) has \(O(F)\) choices. Dropping the opposite orientation's support by positive domination and using fixed smooth caps in \(d/N,\ell/P,u_1/N,u_2/N\) therefore bounds each square mass by \(O(A^\epsilon F)\) times a moment \(\mathcal Z\) of the form \(\sum |T(c_1,X_1)|^2 |T(c_2,X_2)|^2\) (allowing different color supports in the two tables). The reference for each \(\mathcal Z\) is
\[
 Z_* = W_*/F = N^2 S^5 F
        = (N P S F^2)S^4,\qquad F=N/P .
\]
Any equality among the four right primes in this expanded \(\mathcal Z\) is bounded by \(O(A^\epsilon Z_* H/S)\) using two actual slots in \(\sum |T_p(c_i,X_i)|^2\ll A^\epsilon SH\) and summing the remaining two slots absolutely. Thus it suffices to handle the genuinely distinct four-right expansion of \(\mathcal Z\), with another independent four-role color selector if needed. This selector is compatible with any fixed support restrictions already on its two tables and preserves all original coefficients. No new Cauchy is claimed to commute with an earlier digit or Poisson selector.

## 2. Exact common global pole

Index the four slots by \(\lambda=1,\ldots,4\); each belongs to one of the two \(g_i\) groups, with sign \(\varepsilon_\lambda=\pm1\), right label \(p_\lambda\) and nonzero short digit \(a_\lambda\). Temporarily fix the right primes and digits and all outside variables except \(d\); denote
\[
 P_4=\prod_{\lambda}p_\lambda,\qquad
 Y=\sum_{\lambda=1}^4\varepsilon_\lambda a_\lambda (P_4/p_\lambda),
 \qquad M=\ell r P_4 .
\]
All primes \(r,p_\lambda\) are distinct, exceed \(\ell\), and are units at \(\ell\). Choose the genuine CRT shift \(C\bmod M\) by
\[
 C\equiv0\pmod{\ell r},\qquad C\equiv g_i\ell\pmod{p_\lambda}
   \quad(\lambda\text{ in group }i).
\]
For a single slot the exact phase at the unit rows is
\[
 e_{u_i r}(\varepsilon_\lambda a_\lambda X_i/p_\lambda)
 = e_r\!\left(\frac{\varepsilon_\lambda A a_\lambda}{p_\lambda\ell d}\right)
   e_\ell\!\left(\frac{\varepsilon_\lambda A a_\lambda}{p_\lambda r d}\right)
   e_{p_\lambda}\!\left(\frac{\varepsilon_\lambda A a_\lambda}{\ell r u_i}\right)
   e\!\left(-\frac{\varepsilon_\lambda A a_\lambda}{u_i r\ell p_\lambda}\right).
 \tag{1}
\]
Indeed split the first expression as \(e_r(\varepsilon A a/(p\ell d)) e_{u_i r}(-\varepsilon A a/(\ell p))\) by the two CRT coordinates in (1) of a76a7b4a and \(u_i=d+g_i\ell\). Reciprocity on the second factor moves it to modulus \(\ell p\), giving the displayed real reciprocal term. The \(\ell\) component uses \(u_i\equiv d(\ell)\). No inverse of \(d\) at \(u_i\) is required. On multiplying (1), the four local periodic factors have CRT numerator \(A Y\) in modulus \(M\) and a **single** pole \(d=-C\):
\[
 \prod_{\lambda}e_{u_i r}(\varepsilon_\lambda a_\lambda X_i/p_\lambda)
   = e_M(A Y\,\overline{d+C})\,
     \prod_{\lambda} e\!\left(-\frac{\varepsilon_\lambda A a_\lambda}
                                      {u_i r\ell p_\lambda}\right).
 \tag{2}
\]
For example the \(r\) component of the CRT exponential equals \(e_r(A (Y/P_4)/(\ell d))\), the \(\ell\) component similarly, and at a right prime \(p_\lambda\) only its own nonzero digit survives in \(Y\).

Define the periodic factor \(f(d)\) in (2) to be zero on \((d+C,M)>1\). On actual smooth support \(u_i,d\asymp N\) are positive and \(<r,p_\lambda\), so the only possible omitted unit flag is \((d,\ell)=1\), exactly the unit-row gate in \(\mathcal Z\). The zero extension also makes the periodic function available for Fourier projection outside this support without enlarging actual arch weights. All real reciprocal factors stay **unshifted** at the original \(d\). They are exactly factored by slots; each exponent and its \(m\)-th derivative with respect to \(d/N\) for fixed \(m\) are bounded by \(O_m(1+|a_\lambda|/H)\) on the common support, since \(A H/(r\ell p_\lambda u_i)\asymp_{\log}1\). With the original short digit truncation and fixed smooth containing caps the resulting \(d\)-weight is uniformly smooth up to the allowed mode/polylogarithmic losses. Longer tails, if present in a common original smooth mode, are removed with arbitrary power accuracy before any projections. In particular \(0<|a_\lambda|<p_\lambda\) for each genuine slot.

## 3. Any right-divisible \(d\)-frequency

Fix a nonempty subset \(J\) of the four right slots, and \(P_J=\prod_{\lambda\in J}p_\lambda\). In \(d\)-Poisson at modulus \(M\), the exact component \(P_J\mid \nu\) replaces only the periodic core \(f(d)\) by
\[
   \frac1{P_J}\sum_{t\bmod P_J} f(d+t M/P_J).
 \tag{3}
\]
Fourier's subgroup projector identity is used **pointwise for the fixed primes, digits, modulus and pole before summing them**, hence no constant-modulus assumption is made. This freezes all other local factors and averages each selected local \(p_\lambda\) independently. Because \(r,\ell\) divide \(M/P_J\), the \(r\)-part and \((d,\ell)=1\) flag are unchanged. We neither shift the real arch nor the actual \(d,\ell,u_i\) support/weights. The extra zeros on artificial shifted \(d+C\) at selected right primes belong to the complete local mean, not changed original gates.

At selected \(p_\lambda\), \(A Y\not\equiv0\pmod {p_\lambda}\): \(A\), all other labels, and the genuine nonzero short digit are units there. Its local mean is the complete inverse additive sum divided by \(p_\lambda\), hence \(-1/p_\lambda\). Split the still unchanged \(r,\ell\) contributions back into their original four slot phases in (1). Every unselected slot reconstructs its entire original \(T\)-table with the same original caps, actual \(u_i,r,\ell\) gates and nonzero \(X_i\bmod r\), costing \(O(A^\epsilon S)\) pointwise. In a selected slot the original real arch and the \(r,\ell\) digit phases remain of modulus one; its right prime and digit sum costs \(O(A^\epsilon H)\) by the factor \(1/p_\lambda\). This factorization is exact uniformly in the fixed color selector. There are \(O(A^\epsilon N P S F^2)\) outer tuples, so the selected subterm costs
\[
 \ll A^\epsilon Z_* (H/S)^{|J|}.
\]
Finite inclusion–exclusion over the four divisibility flags handles all their simultaneous intersections. In particular this proves the nonempty-right-divisibility union, with worst relative exponent \(-.14745\), leaving only \((\nu,P_4)=1\) as far as these four flags are concerned.

## 4. The shared r-frequency divisor and its intersections

The frequency selector \(r\mid\nu\) is likewise the finite average of the periodic core in its \(r\) component; its other components including every genuine \((d,\ell)=1\) gate are unchanged. Write the nonzero local \(r\) argument in that average as \(s\in\mathbb F_r^\times\). This replaces \(1/d\) in the \(r\) factor of each slot by \(1/s\), or equivalently shifts every raw coordinate of group \(i\) by \(u_i z\), where
\[
       z=A(\bar s-\bar d)/\ell\pmod r.
\]
The same \(z\) applies to both groups, with weight \(1/r\) on an \(r-1\) element subset, and the zero term of the periodic inverse contributes nothing. All real and other local factors remain unshifted. If right-prime flags are also chosen, their exact subgroup averages commute with this \(r\) average, because \(r,P_4\) are coprime. The same selected right slots remain bounded by \(H\), uniformly in this added shift.

A physical zero in an active group can occur only if \(u_i\mid A\), and for at most one \(z\) in that group. Although its two slots use the same raw \(X_i\), the two groups cannot vanish together: the difference of their required \(z\)'s equals, up to sign,
\[
 \frac{A}{d}\left(\frac{g_1}{u_1}-\frac{g_2}{u_2}\right)
     =\frac{A(g_1-g_2)}{u_1u_2}\ne0\pmod r .
\]
For either \(u_i\mid A\), the outside tuple count is \(O(A^\epsilon P S F^2)=O(A^\epsilon N S F)\) per fixed \(u_i\), and there are divisor-level many such \(u_i\). The two active slots of that one group may each gain \(H\) over the usual cap \(S\), but the other group is nonzero; the \(1/r\) factor contributes \(1/S\). Thus all physical origins in the \(r\)-selected term cost at most \(O(A^\epsilon Z_* H^2/(N S))\). If a simultaneous right-prime subset \(J\ne\emptyset\) is selected, the preceding bound gets \((H/S)^{|J|}\) on top, and the nonzero rows originally gave \(Z_*(H/S)^{|J|}\) by pure pointwise caps. This pays all mixed \(r\)/right-prime intersections, not just a separate union.

For the \(r\)-only term away from any physical origin use Cauchy over outside tuples and the full \(1/r\) sum over \(z\). Each group's squared product is bounded by the average of its two fourth powers on nonzero raw residues. Write \(T_i=(A,u_i)\). For \(T_i\le B\), at fixed nonzero \(c_i,x,r\) we recover \(\ell\bmod u_i/T_i\) from \(x\bmod u_i=-A/\ell\); its multiplicity is \(O(1+B/F)\). There are \(O(F^2)\) choices of \(g_1,g_2\), then \(d\) and \(z\) are recovered. The prime \(r\mid c_i\) costs only divisor-level. Use 516 on nonzero residues at \(c_i\asymp NS\) and the \(1/r\) factor; relative to \(Z_*\) the group energy is
\[
 O(A^\epsilon(F+B)H^2/(NS)).
\]
For \(T_i>B\), there are \(O(A^\epsilon N/B)\) possible \(u_i\), so the no-origin pointwise cap gives relative \(O(A^\epsilon/B)\). Choosing \(B=\sqrt{NS}/H\), each nonzero group energy and hence their Cauchy product costs \(O(A^\epsilon Z_*H/\sqrt{NS})\), with worst exponent \(-.1423825\). This is an estimate in the present same-orientation moment; it does not use the distinct-row mod-\(r\) selector of the original pooled four-right covariance.

## 5. What remains

The repeated-label contribution is paid, and the exact subgroup projectors and finite intersections above pay all d-Poisson frequencies with \((\nu,rP_4)>1\). The sole frequency part left by these reductions is the genuinely signed distinct-four sum with \((\nu,rP_4)=1\), at the exact moving one-pole modulus \(M=\ell rP_4\), with the original real product and smoothly contained d-weights. No assertion is made about divisors from \(\ell\) on that remaining support, or a bound for the resulting same-orientation unit-frequency moment. Without such a bound there is still no generic pooled-\(W\) estimate.

[Finite phase, subgroup and origin checks](check-first-box-pooled-right-one-pole-reduction.py).
