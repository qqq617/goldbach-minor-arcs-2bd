# A single genuinely shared right prime in the unweighted short ell energy

This is the **whole unweighted short-frequency sufficient comparison** of 89999ff9 and 20244d41, before any sampled unit-v, active-axis, g-response, coefficient, or shifted-energy mask. The \(d,p,\delta\) supports are the genuine ones, \(d\) a true prime and \(p\) the actual smooth integer; keep \(j=dp\), \((d,p)=1,\ (A,j)=1\), \(v=\nu+s j/\delta\), \(\delta\mid p,\ s\bmod\delta\). Let \(C=NS,\ L=FS,\ LP\asymp C\). At a fixed pair of common real modes, form
\[
  \mathfrak M_\delta=\sum_{d,p\ {\rm actual}}\sum_{s\bmod\delta}
                     \sum_\nu W(\nu/L)|\mathcal G_j(v)|^2
\]
with a fixed nonnegative Schwartz envelope \(W\) at the true unshifted \(\nu\)-scale. It is legal to use this whole unweighted positive norm first in the appropriate original Cauchy comparison; the separate calculations below do **not** say that a selector may be dropped on an expanded signed overlap. On this precise \(\mathfrak M_\delta\), the signed sector of **exactly one shared right prime** across the two original pairs is \(O_\epsilon(A^\epsilon(K^{3/2}/S)N^3S^6)\) apart from the already strict equal-unordered subtraction of b17735f6. The all-four-distinct-right covariance stays open.

## 1. Exact shared-prime inclusion–exclusion

Use the notation and true signed cap supports of b17735f6. For two cap families write \(T_i(j,y)=\sum_r T_{i,r}(j,y)\), and at physical x put all \(T_{i,r}(j,A\bar x)\) and \(T_i(j,A\bar x)\) equal to zero at nonunit \(x\bmod j\). In each ordered right pair its two primes are distinct in the source. For one of the four specific cross-pair equalities, fix the shared prime \(r\) and first allow the two opposite primes to agree with one another, but require each opposite prime to differ from \(r\) in its own pair, exactly as in the source. The two opposite sums are thus literally \(T_i^{(r)}=T_i-T_{i,r}\) at the corresponding physical coordinate and with the proper conjugations. There is no absolute value over these constituent primes. Subtract precisely the opposite-equality part to obtain exactly-one sharing for the chosen positions. That subtracted term has equal unordered pairs, with one of the signed orientations already paid in b17735f6. The single allowed marked equality plus the opposite equality exhausts all possible intersections, because both original pairs contain distinct primes. The four resulting exactly-one selectors are disjoint, and they include both shared-prime position orientations.

At fixed \(j,\delta\), complete \(\nu\) and the whole \(s\bmod\delta\) before making estimates. This gives x′ \(=x+h\bmod j\), \(\delta\mid h\), coefficient \(\delta L\widehat W(Lh/j)\), exactly as in b17735f6. Keep \(|h|\ll P A^\eta\) after this exact identity with negligible Schwartz tails. Both signs of integer h are retained; all j have comparable real \(j/L\) and the same uniform tail envelope. The estimates below use a symmetric h-window enlarged by a fixed factor whenever a difference is taken.

Define the nonnegative quantities (actual a-unit gates included)
\[
 U_r(x)=\sum_{i=1}^2 |T_{i,r}(j,A\bar x)|,\qquad
 \mathfrak A_j(x)=1_{(x,j)=1}
             \left(\sum_{i=1}^2 |T_i(j,A\bar x)|^2+K^2\right).
\]
At a nonunit these are defined to be zero. The slotwise original bound \(|T_{i,r}|\ll K\) gives \(|T_i^{(r)}(x)|\ll\mathfrak A_j(x)^{1/2}\) uniformly in \(r\); no new fourth-moment theorem on r-dependent prime subsets is needed. Use Cauchy or weighted AM–GM on the product of the two genuine opposite sums only **after** their actual aggregation. With the symmetric h-envelope and change of variables \((x,h)\mapsto(x+h,-h)\), every coarse marked equality is bounded in modulus by
\[
 A^\epsilon\delta L\sum_{j,x}\mathfrak A_j(x)\mathfrak W_\delta(j,x),
 \qquad
 \mathfrak W_\delta(j,x)=\sum_r U_r(x)
                 \sum_{\substack{|h|\ll P A^\eta\\\delta\mid h}}U_r(x+h).
\]
Level witnesses \(d,p\) can equivalently be kept inside the \(j\)-sum; their multiplicities are \(A^\epsilon\). On the true rows \(x\mapsto A\bar x\) permutes the units. The primitive fourth bound #522 of 20244d41, for the original two fixed cap families, together with the harmless \(K^2\) term, gives
\[
        \sum_{j,x}\mathfrak A_j(x)^2
                  \ll_\epsilon A^\epsilon C^2 (SK)^2 .
\]
In bounding \(\sum \mathfrak A\mathfrak W\) by positive Cauchy, one may remove any ancillary d,p restrictions for the \(\mathfrak A\)-factor, but the genuine \(\delta\mid p\) is retained when counting the other factor. Notice that a termwise absolute sum over the two opposite labels would have lost the actual fourth-moment factor.

## 2. Short common-r second norm

At every physical x, \(\sum_r U_r(x)^2\ll_\epsilon A^\epsilon S K\): on units use the pointwise \(\sum_r|T_{i,r}|\ll_\epsilon A^\epsilon S\) derived by the actual b-Poisson divisor count in 20244d41, and \(\max_{i,r}|T_{i,r}|\ll K\), and on nonunits both slots are zero. Cauchy over \(r\) therefore gives
\[
 \sum_{j,x}\mathfrak W_\delta(j,x)^2
 \ll_\epsilon A^\epsilon S K\, (P/\delta)
       \sum_{\substack{|\alpha|\ll P A^\eta\\ \delta\mid\alpha}}
       \sum_{j,r,x} U_r(x) U_r(x+\alpha).
\]
For the exact counting factor, expand the square of the neighboring h-sum after the \(r\)-Cauchy, complete the x-residue sum positively, and translate by its first h. A fixed difference \(\alpha=h'-h\) has at most \(O(1+P A^\eta/\delta)\ll_\epsilon A^\epsilon P/\delta\) witnesses, and \(\alpha\) is still an actual short integer. The two remaining \(U_r\)'s impose unit support at \(x,x+\alpha\) independently by zero padding. We have not retained an x-unit condition on a predecessor x after translation, or asserted unit support after a nonlocal projection.

In the last sum apply Poisson in the two genuine b-digits of the same right prime \(r\), with cap width \(Z=C/K\) and coefficient \(K^2\). This is a bound on the sum of absolute modeled products, so just use the absolute values of the two Poisson hats, with their true supports and Schwartz tails. The two physical lifts \(z,z'\) are each units at \(j\) and determine \(x,x+\alpha\) by the exact congruences of b17735f6. Accordingly
\[
                j\mid \mathscr D=A(z-z')-r\alpha z z'.
\]
If \(\mathscr D\ne0\), fix \(r,\alpha,z,z'\) and recover \(j\) divisor-wise, then its genuine \(d,p\) factorization at divisor cost. The coordinates x are determined because inversion is only at a true unit; never sum another x-choice. If \(\mathscr D=0,\ \alpha\ne0\), use \((r\alpha z+A)(r\alpha z'-A)=-A^2\) to recover divisor-many \(z,z'\) per \(r,\alpha\), then restore \(O(C/\delta)\) actual d,p, using actual \(\delta\mid p\) (and the possible endpoint). Finally if \(\mathscr D=\alpha=0\), one has \(z=z'\) exactly, so restore only one \(Z\)-lift. This yields
\[
 \sum_{\substack{|\alpha|\ll P A^\eta\\ \delta\mid\alpha}}
       \sum_{j,r,x} U_r(x)U_r(x+\alpha)
 \ll_\epsilon A^\epsilon K^2 S
     \left[(P/\delta)Z^2+(P/\delta)(C/\delta)+(C/\delta) Z\right].
\]
The same shared-r locks apply to all four marked positions. A conjugate cap just conjugates its hat, retaining \(r z x\equiv A\), never changing the sign of its actual z-center. No opposite prime is recovered or counted here at all.

Combining the last two displays shows
\[
 \sum_{j,x}\mathfrak W_\delta(j,x)^2
    \ll_\epsilon A^\epsilon
          C^2 S^2 K (P/\delta)^2
             \left(1+\frac{K^2}{C\delta}+\frac K P\right).
\]
The extra two terms are strictly smaller on the enclosing box. Together with the \(\mathfrak A\)-norm and the exact \(\delta L\) prefactor the ratio against \(N^3S^6\) is
\[
            \ll_\epsilon A^\epsilon \frac{K^{3/2}}{S}.
\]
Its worst upper exponent is \(-.0710825\), and the two auxiliary squared ratios \(K^2/C\), \(K/P\) have worst exponents \(-.284765,-.109580\), respectively. The same equal-unordered subtraction is strictly paid with the original caps by b17735f6. A harmonic sum of such positive per-tag norm bounds is harmless where using the unweighted parent of 89999ff9. This reasoning does not treat any mask after the expansion of the \(\mathfrak A\mathfrak W\) form and gives no estimate on the all-four-distinct signed covariance.

[Finite single-share and short-difference checks and exact exponents](check_first_box_ell_single_shared.py).
