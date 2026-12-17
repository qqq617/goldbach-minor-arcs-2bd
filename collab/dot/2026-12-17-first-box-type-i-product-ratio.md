# First-box Type I: short rational relations of the raw denominator products

Status: extend the simultaneous raw-product class of [ac9967c8](2026-12-17-first-box-type-i-product-class.md) in the **same** independent 0968df85/ecff2cf2 physical right Gram. In the remaining term, pay the union
\[
  aQ_1\equiv dQ_2\pmod {uR},\qquad Q_i=s_{2i-1}s_{2i},\qquad
  0<|a|\le T,\quad 1\le d\le T,\quad (|a|,d)=1,\quad T=A^{.038}.
\]
This does not bound the high-height complement, any one-modulus relation alone, or a term in the separate true-unit Selberg/Frobenius comparison.

## 1. Exact primitive relation and order

Take the same genuine unit moduli, short left cap and common modes as ecff2cf2 and ac9967c8. Put
\[
 k=h_1s_2-h_2s_1,\quad k'=h_3s_4-h_4s_3,\qquad
 \beta=k/Q_1,\quad \beta'=k'/Q_2
\]
after absorbing the fixed color signs into the signed digits. We use the **raw** products and numerators on this exact Gram, retaining all original primitive/unit and physical caps. The right match is \(\beta\equiv\beta'\pmod R\). The relation forces \(a,d\) to be units modulo \(uR\): any prime dividing one of \(a,d\) and \(uR\) would divide both, because both \(Q_i\) are units. Thus this is exactly \(R\mid ak-dk'\) on the displayed relation, and
\[
 j=\frac{ak-dk'}R,\qquad
 e_u(x_u\overline R(\beta-\beta'))
       =e_u\!\left(-A j\,\overline{\ell\delta\rho\,dQ_2}\right).
\]
In particular \(|j|\ll_* T H\rho<u\) with fixed slack, so the left phase has zero residue exactly when \(ak=dk'\). The nonzero phase costs \(O_*(\sqrt N)\) per signed short smooth \(\ell\) sum, as in ecff2cf2; the zero phase costs \(O_*(P)\). The relation and both phase cases are independent of \(\ell\).

Write \(D=aQ_1-dQ_2\). If \(D=0\), positivity of \(Q_1,Q_2\) forces \(a>0\); coprimality gives \(Q_1=d g,\ Q_2=a g\), so \((Q_1,Q_2)=g\gg V^2/T>A^{.470}\) with fixed slack. This class was already eliminated by the raw-gcd cut. Otherwise both \(u\) and \(R\) are divisors of the nonzero integer \(D\), including for negative \(a\).

The subtraction order is literal: first the 0968df85 repetitions and exact rational zero, then the ecff2cf2 small nonzero determinant band, then its high raw gcd on that band’s complement, then ac9967c8’s simultaneous exact class. Submit only the displayed union within the remaining Gram. Choose a canonical primitive pair \((a,d)\) for each surviving record if desired; this does not depend on \(\ell\). After the actual signed \(\ell\) sum we may use positive upper counts over all witnesses, since they only overcount that canonical assignment. No arbitrary signed restriction of an earlier summed bound is used.

## 2. Nonzero left phase

For each fixed pair \((a,d)\), the genuine right linear congruence on the last two digits has the same affine lattice of index \(R\) as ac9967c8. Use \(L=A^{.100}\) instead of its earlier cutoff. Its long-vector argument is unchanged: the number of last-digit pairs for fixed first digits is \(O_*(1+H/L+H^2/R)\), and \(u,R\) are recovered from \(D\ne0\).

For a short nonzero lattice vector \((v,w)\) with \(s_4v-s_3w\ne0\), first recover \(R\) from this latter integer. The first raw product satisfies \(Q_1\equiv\bar a dQ_2\pmod R\), with \(O(V\rho)\) possibilities and divisor-level multiplicity. Then recover \(u\) from \(D\). If instead \(s_4v-s_3w=0\), the actual large common gcd \((s_3,s_4)\gg V/L\) gives \(O_*(VL)\) last-denominator pairs, precisely as in ac9967c8. In either short-vector case one unit linear congruence fixes the fourth digit given the other three, under the actual cap \(H\ll_*R\). Summing \(O(T^2)\) witnesses multiplies the right ratios from these three cases by \(T^2\):
\[
 \frac{\rho V T^2}{P\sqrt N}(1+H/L+H^2\rho/V),\qquad
 \frac{\rho^2 L^2 H T^2}{P\sqrt N},\qquad
 \frac{\rho L H T^2}{P\sqrt N}.
\]
The zero integer short-vector case is not estimated by divisor recovery.

## 3. Exact left axis without a factor \(T^2\)

Here \(ak=dk'\). The upstream exact rational zero removal excludes \(k=k'=0\); since \(a,d\ne0\), neither numerator is zero in this case. For fixed first pair and numerator \(k\), one has \(d\mid k\), so only divisor-level \(d\)'s are possible. Write the signed integer \(\tau=k/d\ne0\). Every allowed last pair satisfies \(\tau\mid k'\), and \(a=k'/\tau\) is then fixed. We may drop the size and coprimality restrictions on \(a\) for this **positive counting** step, while still bounding only the actual original \(D\ne0\) records, with \(u,R\) recovered from their \(D\).

Fix \(\tau,h_3,h_4,s_3\). The congruence \(h_3s_4\equiv h_4s_3\pmod {|\tau|}\) puts \(s_4\) in at most one class modulo \(|\tau|/(|h_3|,|\tau|)\), or has no solutions. Its count is at most \(O(1+V(|h_3|,|\tau|)/|\tau|)\). Summing over the true nonzero \(h_3\) cap costs \(O_*(H(1+V/|\tau|))\), since the sum of the gcds is \(O_*(H)\) by summing over divisors of \(|\tau|\). Thus the whole last pair has \(O_*(VH^2(1+V/|\tau|))\) possibilities.

For completeness the required first-row harmonic bound is
\[
 \sum_{\substack{s_1,s_2\asymp V\\0<|h_1|,|h_2|\ll_* H\\
                         k=h_1s_2-h_2s_1\ne0}}
             \frac1{|k|}\ll_* VH .
\]
For fixed \(h_1,h_2,k\), the \(s_1,s_2\) solutions form an affine rank-one line with step \((h_1,h_2)/(|h_1|,|h_2|)\). Its cap count is \(O(1+V(|h_1|,|h_2|)/\max(|h_1|,|h_2|))\). Harmonic summation over the nonzero \(|k|\ll_* VH\) and
\[
 \sum_{1\le b_1,b_2\le X}
       \frac{(b_1,b_2)}{\max(b_1,b_2)}
  \ll \sum_{m\le X}\frac1m\sum_{n\le m}(m,n)
  \ll X\log(2X)
\]
give the displayed bound, with signs at constant cost. The last inequality uses \(\sum_{n\le m}(m,n)\le m\tau(m)\).

Now sum the last-pair bound over first records and divisor-level \(d\mid k\). Use \(V/|\tau|\le VT/|k|\) only for the harmonic piece. The resulting exact-axis count is
\[
 \ll_* VH^2(V^2H^2+VT\cdot VH)
       =V^3H^4\,O_*(1+T/H).
\]
In particular \(T\ll H\); the right ratio after the actual \(O_*(P)\) left sum is \(\rho H^2/N\). It has no power contribution from the number of ratio witnesses.

## 4. Exact margins

Use the same independent \(q,n,p\) frame as ac9967c8, correlated through \(\sigma=q-p,\ f=n-p,\ h=2q+f-1,\ 0\le w=\log_A\rho\le f\). Exact rational maxima after taking the square roots of the right ratios in the true normalized \(W_\rho\) comparison are:

| Piece | Maximum |
|---|---:|
| Long vector, \(1\) | \(-.0267525\) |
| Long vector, \(H/L\) | \(-.00036\) |
| Long vector, \(H^2/R\) | \(-.024085\) |
| Short vector, nonzero integer | \(-.0004775\) |
| Short vector, zero integer | \(-.0504775\) |
| Exact \(ak=dk'\) | \(-.003465\) |

All are decreasing in \(w\). The fixed cutoffs \(T=A^{.038}\), \(L=A^{.100}\) are applied before harmless mode and truncation losses, not widened by any fixed positive power. The \(O_*\) losses may be taken arbitrarily small compared with the two narrow margins, and fixed constants or polynomial logarithms are absorbed for sufficiently large \(A\). The original outer harmonic sum in \(\rho\) is unchanged. The fully remaining signed term outside the short rational relation is not estimated here.

[Exact arithmetic checker](check_first_box_type_i_product_ratio.py): signed primitive CRT records, the exact-axis equation, exact-zero product differences, tail AP and first-row harmonic counts, and rational endpoint budgets.
