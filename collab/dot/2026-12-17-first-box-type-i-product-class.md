# First-box Type I: simultaneous raw-product classes in the physical right Gram

Status: in the **same independent smoothly enlarged right Gram** of [4c805874](2026-12-17-first-box-vaughan-type-i-repeated-lambda.md), [0968df85](2026-12-17-first-box-vaughan-type-i-distinct-denominators.md), and [ecff2cf2](2026-12-17-first-box-vaughan-type-i-determinant-gcd.md), remove the nonidentical raw-product class
\[
 Q_1=s_1s_2\ne Q_2=s_3s_4,\qquad Q_1\equiv Q_2\pmod {uR}.
\]
All denominators are the same actual integers as in that Gram; no pairwise coprimality is assumed inside either product. This is a signed bound for the displayed class, not for either one-modulus congruence alone, a generic unequal-residue term, or a term in the later true-unit Selberg/Frobenius comparison.

## 1. Exact residue and removal order

Use the common modes, smooth nonnegative majorant of the true short \(\ell\) row, and \(u,R,\delta,\rho\) of ecff2cf2 §1: \(u\) is prime, \((u,R)=1\), \(R\asymp V/\rho\), and every \(s_i\) is a genuine unit at \(uR\). The right comparison target is
\[
 \mathfrak B=NP(V/\rho)(VH)^2.
\]
An upper bound \(E\) in this Gram gives a factor \(H/(\sqrt{VF}\rho^2)\sqrt{E/\mathfrak B}\) in the normalized \(W_\rho\). Fix the signs in one of the 0968df85 colored expansions; absorbing signs into the signed digits, write
\[
 b=h_1s_2-h_2s_1,\quad b'=h_3s_4-h_4s_3,\qquad
 \beta=b/Q_1,\quad\beta'=b'/Q_2.
\]
These numerators are **raw**, whether or not either ordinary rational frequency is reduced. The exact right residue equality is \(\beta\equiv\beta'\pmod R\). On the displayed product class this is precisely \(b\equiv b'\pmod R\), because the two raw products are equal and invertible modulo \(R\). Hence \(j=(b-b')/R\) is an integer. At \(u\), using the congruence of the products there as well, the actual phase of ecff2cf2 §1 becomes
\[
 e_u\bigl(x_u\overline{R}(\beta-\beta')\bigr)
       =e_u\!\left(-A j\,\overline{\ell\delta\rho Q_1}\right).
\]
This also follows by writing the unreduced rational numerator \(bQ_2-b'Q_1\), dividing it by \(R\) before reducing modulo \(u\), and using that \(R\) is an \(u\)-unit. No restriction is imposed on either reduced ordinary denominator beyond the original right-unit gates. The true digit bounds give \(|j|\ll_* H\rho<u\) with strict slack. Thus the zero residue of the left phase is exactly the integer equality \(b=b'\). For \(b\ne b'\), the actual short \(\ell\) sum is \(O_*(\sqrt N)\) by the smooth Poisson and prime Weil estimate in ecff2cf2 §1; for equality it is \(O_*(P)\). Coefficients at each common mode and all present masks are independent of \(\ell\) before this bound.

First remove the repeated and exact-zero terms of 0968df85. In the resulting term apply the small-nonzero determinant band of ecff2cf2, then its large **raw** product gcd mask on the complement. Now impose the simultaneous product congruence only on the remaining term. Identical raw products, if present before these removals, belong to the already removed high-gcd class. The proof below bounds absolute values only **after** the actual signed \(\ell\) sum, so all of those complement masks and the original unit/color restrictions are allowed. There is no inference of monotonicity for a signed covariance.

## 2. The exact axis on the product class

For each \(Q_1\ne Q_2\), the two original moduli \(u,R\) are divisors of the nonzero integer \(Q_1-Q_2\) and have only divisor-level possibilities. The first two digits remain freely counted in \(O_*(H^2)\) ways. At fixed \(b\), the last two digits solving \(s_4h_3-s_3h_4=b\) lie on an affine rank-one integer line with step \((s_3/g,s_4/g)\), where \(g=(s_3,s_4)\). Their count in the true cap is at most \(O_*(1+Hg/V)\) (at most one for \(g=1\) on the frame, since the cap diameter is \(o(V)\)). We use this count, not uniqueness when the denominator pair is not coprime. Indeed
\[
 \sum_{s_3,s_4\asymp V}(s_3,s_4)\ll V^2\log(2V),\qquad
 \sum_{s_3,s_4\asymp V}(1+H(s_3,s_4)/V)\ll_*V^2 .
\]
The first inequality follows by summing \(d\) over common divisors and using \(O(V/d)\) multiples in each slot; the second uses \(H<V\). Therefore the axis contributes at most \(O_*(P V^4 H^2)\), with right ratio \(\rho V/N\).

## 3. Nonzero left residues: long and short lattice vectors

Put \(L=A^{.030}\). At fixed denominator tuple and \(R\), let
\[
 \Lambda=\{(v,w)\in\mathbb Z^2:s_4 v-s_3w\equiv0\pmod R\},\qquad
 \lambda_1=\min_{(v,w)\in\Lambda\setminus\{0\}}\max(|v|,|w|).
\]
The index is precisely \(R\) since \(s_4\) is a unit modulo \(R\). Every nonempty last-digit set for given \(h_1,h_2\) is contained in an affine coset of this lattice. For any such coset its count in the enlarged cap is
\[
                    O_*(1+H/\lambda_1+H^2/R).
\]
For clarity, let \(v_0\) be a shortest vector. It is primitive in \(\Lambda\) and extends to a lattice basis of determinant magnitude \(R\). In the cap \([-C H,C H]^2\), there are at most \(1+O(H\lambda_1/R)\) affine parallel lines in its direction: the determinants against \(v_0\) are spaced by \(R\). Each line contains at most \(1+O(H/\lambda_1)\) points since a coordinate of \(v_0\) has magnitude \(\lambda_1\). Pigeonholing \((i,j)\) on an integer square with side \(\lceil\sqrt R\rceil\) gives \(\lambda_1^2\ll R\), so the expanded \(H\lambda_1/R\) is absorbed. The two counts with \(1+\) also apply to empty or very thin cells.

If \(\lambda_1\ge L\), count the four denominators in \(O(V^4)\) ways, recover \(u,R\) from the product difference, and keep \(O(H^2)\) choices for the first digits. The right ratios, after the actual nonzero \(\ell\) sum, are
\[
                   \frac{\rho V}{P\sqrt{N}}
                       (1+H/L+H^2\rho/V).
\]

If \(\lambda_1<L\), choose a nonzero short integer vector \((v,w)\) and write \(E=s_4v-s_3w\). Two cases are necessary.

* If \(E\ne0\), fix \(s_3,s_4,v,w\) in \(O(V^2L^2)\) ways and recover \(R\) from the nonzero \(E\) by the divisor bound. The raw product \(Q_1\) satisfying \(Q_1\equiv Q_2\pmod R\) has \(O(1+V^2/R)=O(V\rho)\) possibilities, each with divisor-level factorizations; recover \(u\) from \(Q_1-Q_2\ne0\). Thus there are \(O_*(V^3\rho L^2)\) denominator records. One unit linear congruence determines the fourth digit after the other three (the cap has diameter \(o(R)\) on the frame). The right ratio is \(\rho^2L^2H/(P\sqrt N)\).
* If \(E=0\), the primitive integer direction has size \(\max(s_3,s_4)/(s_3,s_4)\). Hence \((s_3,s_4)\gg V/L\) and there are just \(O_*(VL)\) such last-denominator pairs: sum \(O((V/g)^2)\) over \(g\gg V/L\). Count the first two denominators freely, recover both moduli from the nonzero product difference, and use the same \(H^3\) upper bound for the four digits. The right ratio is \(\rho LH/(P\sqrt N)\).

The estimates for the last two cases can overcount when several shortest vectors occur; choose any one vector first or use the union of the two upper bounds. In the nonzero case the short-vector divisor argument is never applied to a zero integer.

## 4. Exact frame and scope

Use the same enclosing frame \(q\in[.5624,.5625]\), \(n\in[.28995,.29005]\), \(p\in[.262265,.26306]\) with \(\sigma=q-p\), \(f=n-p\), \(h=2q+f-1\), \(0\le w=\log_A\rho\le f\) and \(V=A^\sigma,N=A^n,P=A^p,H=A^h\) up to the common mode losses. The exact maxima after multiplying the **square root** of each ratio into the true \(W_\rho\) factor are:

| Piece | Maximum |
|---|---:|
| Long vector, \(1\) | \(-.0647525\) |
| Long vector, \(H/L\) | \(-.00336\) |
| Long vector, \(H^2/R\) | \(-.062085\) |
| Short vector, \(E\ne0\) | \(-.1084775\) |
| Short vector, \(E=0\) | \(-.1234775\) |
| \(b=b'\) | \(-.0061325\) |

Every resulting exponent decreases in \(w\). These fixed margins absorb the divisor, truncation, dyadic and common smooth-mode losses; the original outer harmonic \(\rho\) sum is unchanged. The main term with \(Q_1\not\equiv Q_2\pmod{uR}\) and the prior genuinely disjoint signed gates is still open. No deletion in a different Cauchy or a claim about the frozen statement is made.

[Exact arithmetic checker](check_first_box_type_i_product_class.py): CRT phases and their exact axis, affine lattice cap counts, both shortest-vector cases, arbitrary denominator gcds, and rational frame corners.
