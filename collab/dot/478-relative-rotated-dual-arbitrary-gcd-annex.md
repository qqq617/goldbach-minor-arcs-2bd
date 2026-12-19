# #478 primitive rotated return: arbitrary large literal gcd

This separately checked annex extends the **first selector only** of [the narrow unitary-gcd and full-axis note](478-relative-rotated-dual-unitary-gcd-and-axis.md). Keep precisely the same actual primitive, clean divisor-one holomorphic double-return expression *before* both integer Poissons, its original h and signed k weights, actual \(W,V_D,C_*,N_1,M,V\), and original harmonic normalization. For the actual positive index m and literal raw modulus quotient \(C\), use \(d=(m,C)\ge A^{.388000}\). No unitary condition or condition \((d,Q)=1\) is required for this annex. The same exponent \(-.00159625\) holds before freely small powers. The original full \(m\equiv0(C)\) axis of the narrow note retains its own stronger estimate; the generic smaller gcd and the signed ordinary bulk are not treated here.

## 1. Exact split at every prime, including Q-shared powers

As in the parent \(Q=rp,\ T=t_1t_2,\ c=QC\) and \((C,T)=1\). Let \(d_0\) consist of every full \(C\)-primary power dividing d **at primes outside Q**, and put \(d_1=d/d_0\), \(c_1=QC/d_0\). Thus \((d_0,c_1)=1\) and \((d_0,d_1)=1\). In the CRT decomposition of \(S_{QC}(m,A v\bar T)\), the \(d_0\)-component is exactly \(c_{d_0}(A v)\), since \(d_0\mid m\) and \(c_1 T\) is a unit on that modulus.

For each \(\ell\mid d_1\), put \(i=v_\ell(d_1)\). The remaining modulus satisfies \(i<v_\ell(c_1)\): a prime outside Q in \(d_1\) is only partially saturated in C by definition of \(d_0\), and a prime in Q gains the additional exponent one in \(QC\), even when fully saturated in C. The first local argument has valuation at least i. If \(v_\ell(A v)<i\), factor the smaller valuation first. The remaining modulus has exponent at least two, with one argument a unit and the other divisible by \(\ell\). Translation of the unit root by the final \(\ell\)-adic digit then gives a complete nontrivial \(\ell\)-root sum, so this component vanishes. Therefore \(d_1\mid A v\) on every nonzero term.

When that condition holds, factor \(d_1\) out of the remaining Kloosterman sum. A unit class of \(c_1/d_1\) has exactly \(d_1\) unit lifts to \(c_1\), since every prime of \(d_1\) still divides \(c_1/d_1\). This checks the full ramified multiplier, not an assumed unit lift count at a missing prime. The result is the exact identity
\[
 S_{QC}(m,A v\bar T)
 =1_{d_1\mid A v}\, d_1\, c_{d_0}(A v)\,
 S_{QC/d}\!\left(m/d,\ \frac{A v}{d_1}\,\overline{T d_0}\right).
\]
Here the CRT inverse \(\overline{d_0}\) in the first argument cancels the factor \(d_0\) in \(m/d_1\). The remaining inverse is legal at \(QC/d\). This proof also permits true \(A\)-nonunits in \(d_1\) away Q; it does not replace \(d_1\mid A v\) by \(d_1\mid v\). At Q the original \(A\)-unit implies the exact full shortening for both partially and fully saturated shared powers.

## 2. The arithmetic volume and unchanged ledger

Put \(v=d_1 j/(A,d_1)\). The actual positive j range has length \(O(V_D(A,d_1)/d_1)\) including the possibility of no terms. Since \((d_0,d_1)=1\), the scaling \(d_1/(A,d_1)\) is a unit mod \(d_0\), so the Ramanujan sum is \(c_{d_0}(A j)\). The first moment of the parent at that actual j length is
\[
 O\!\left(V_D\,\frac{(A,d_1)}{d_1}\,\tau(d_0)(A,d_0)\right).
\]
Multiplication by the exact lifted \(d_1\) reimburses the label shortening once, leaving \(V_D\tau(d_0)(A,d)\); no zero label is added. This also holds when the original dyad \(v>0\) truncates the first or last multiple.

In the remaining Weil factor the gcd is at most \((m/d,Q)^{1/2}\), since \((m/d,C/d)=1\) for the literal gcd. Averaging this factor over the true positive \(m/d\ll W/d\) costs \(O(W/d)\), by the divisor-expanded Q bound of the parent. That proof still counts nonzero multiples, even when \(d\) shares Q. The remaining modulus has square root \(\sqrt{QC/d}\). Together the fixed-C contribution with its original prefactors is therefore exactly bounded by the same expression used for the narrow selector,
\[
 \ll_* \frac{W V_D}{S^2\sqrt C}
          \sum_{\substack{d\mid C\\ d\ge A^{.388000}}}
              d^{-3/2}(A,d).
\]
The actual \(d\) is unique per \((m,C)\); dropping additional conditions occurs only in the resulting positive divisor upper bound. Summing C at true positive multiple count \(O(C_*/d)\), and then \(\sum_{d\ge D_*}d^{-5/2}(A,d)\ll_*D_*^{-3/2}\), gives exactly the original \(W V_D\sqrt{C_*}D_*^{-3/2}/S^2\). The unchanged true Voronoi, Petersson, h-comb and harmonic budgets give the parent's exponent \(-63850/40000000=-.00159625\). No new real test, widths or Poisson labels are warranted.

The companion finite script tests the exact factorization and vanishing at shared Q powers, partially saturated powers outside Q, mixtures of \(d_0,d_1>1\), actual cases with \(A\)-supported \(d_1/(A,d_1)\) shortening, and positive short lists with empty endpoints.
