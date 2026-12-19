# #478 primitive rotated return: large literal unitary gcd and the full m-divisible axis

Use only the true regenerated **pre-Poisson** expression of the [primitive divisor-one double Voronoi diagnostic](478-relative-primitive-double-return-rotated-determinant.md), after both Voronoi transforms and mixed-cusp Petersson but before either of its two integer Poissons. Thus \(e=d_1=w=1\) in the original unraised holomorphic sheet; the primitive \(z\) branch and the two actual divisor-one good-Hecke terms are the same. Original signed \(k,\epsilon\), original h kernel, actual m and v cutoffs, and the exact distinct cusp width remain. This is not a subset of a subsequently Poisson-returned signed sum, or of an earlier projected spectrum. There is no statement about low gcd, other Hecke divisors, general regenerated geometry, or Maaß.

Write \(Q=rp,\ T=t_1t_2,\ R'=rt_1,\ P'=pt_2,\ N=QT\). At raw modulus \(QC\) take the actual smooth ordinary dyad \(C\asymp C_*\), \((C,T)=1\), \(Q C_*\sqrt T\asymp\sqrt{A W V_D}\). The positive m and v lengths are \(W\) and \(V_D\), respectively, in the natural dyads below. In this exact expression the following two selectors are separately strict:

* \(d=(m,C)\) is a unitary divisor of C, \((d,Q)=1\), and \(d\ge A^{.388000}\): exponent at most \(-.00159625\) before freely small powers.
* \(m\equiv0\pmod C\) on the same whole regenerated dyad, including the primes shared by C and Q: exponent at most \(-.2603375\) before freely small powers.

For disjoint reporting, assign the full divisibility axis first. Excluding its intersection in the first estimate only restricts the positive integer count used for that estimate, not an upstream signed projection.

## 1. Exact test and a Ramanujan first moment

For fixed tuple and k the arithmetic and Bessel kernel here is
\[
 \frac1Q\sum_{u\bmod Q}^{*}K_Q(u)
 \sum_{\substack{C\asymp C_*\\(C,T)=1}}\frac1{QC\sqrt T}
 \sum_{m,v>0}\Psi_\kappa(m/W,v/V_D;C)\,
 e_{R'}(-\epsilon k\overline{P'}m)e_Q(-\bar u\,v)
 S_{QC}(m,A v\bar T).
\]
Here \(K_Q(u)=\sum_h\omega_H(h)e_Q(-\epsilon h u)\), and \(\Psi_\kappa\) contains the actual joint real integrals with the two Voronoi Bessels and the regenerated same-sign Bessel; it is not refactored or differentiated in a discrete label. The two original Voronoi amplitudes are \(M/(Q\sqrt T)\), \(N_1/(R'\sqrt{P'})\), with the same fixed constants as in the source. All Fourier, cusp and harmonic normalizations are those of that diagnostic. Genuine Poisson on m or v has **not** been performed, so no new factors \(W,V_D\) are inserted other than their literal lengths when counting.

Unfold the original smooth h sum, with its actual sign list, to bound \(Q^{-1}\sum_{u\bmod Q}|K_Q(u)|\ll_*1\). In the \(H\)-normalization this is \(Q^{-1}H\sum_{u\in\mathbb Z}|\widehat\omega(\epsilon H u/Q)|\ll_*1\), since \(H\ll_*S\ll Q\). Restricting to the actual primitive classes does not enlarge that positive bound. The original relative arch on these same dyads has \(X_1\ll_*A^{.0001375}\), as in [the source Fourier envelope](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/d1dc5c97), with the original Fourier test and true \(L_*/J_B\) gates. Truncate the original even \(\kappa\) at \(A^{.000225}\) by the defining \(J_{\kappa-1}\) series in the original holomorphic transform. The remaining normalized Bessel factors are bounded, in fact the integer-order real angular integral has fixed bound. The same single harmonic \(\kappa-1\) sum and fixed arch allowance as in the parent are safely \(A^{.001000}\) here. No additional real separation or post-spectral test cut is used. The support in \(m/W,v/V_D\) is compact, with both indices positive.

For any integer a and any positive dyad length Y, use
\[
 \sum_{0<j\ll Y}|c_\ell(aj)|
 \le \sum_{f\mid\ell} f\, \#\{0<j\ll Y:f\mid a j\}
 \ll Y\,\tau(\ell)(a,\ell).
\]
The count inside is \(O(Y(a,f)/f)\): nonzero multiples in a positive range bounded above by a constant times Y, including the empty case. There is **no** separate zero-mode or endpoint 1. These bounds use only the positive majorant of the actual weighted term after selection.

## 2. Large unitary gcd

Fix the exact \(d=(m,C)\), unitary in C and coprime to Q, as in the first statement. The CRT gives the factor
\[
  S_{QC}(m,A v\bar T)
   = c_d(A v)\,S_{QC/d}(m\bar d,A v\,\overline{T d}).
\]
As \((m,C/d)=1\), the remaining Weil gcd factor is at most \((m,Q)^{1/2}\), including C that shares true primes with Q. The normalized local CRT multipliers are all units. For the actual m progression \(d\mid m\), the total positive m weight is at most
\[
 \sum_{0<m\ll W,\ d\mid m}(m,Q)^{1/2}
 \ll (W/d)\sum_{g\mid Q}g^{-1/2}\ll_ * W/d
\]
by counting the nonzero \(m/d\) multiples (since \((d,Q)=1\)). The v-length with Ramanujan is bounded by \(V_D\tau(d)(A,d)\). After the geometric factor and before the four true prime sums, the resulting arithmetic size is
\[
 \ll_* \frac{W V_D}{S^2}
 \sum_{C\asymp C_*} C^{-1/2}
 \sum_{\substack{d\parallel C,\ (d,Q)=1\\d\ge D_*}}
 d^{-3/2}(A,d),\qquad D_*=A^{.388000}.
\]
The \(S^{-2}\) here is \(\sqrt Q/(Q\sqrt T)\) from the actual geometric denominator and Weil bound. The m selector has been used exactly once, through \(W/d\); the original harmonic and h factors have their status in §1.

As \(C\asymp C_*\) and \(d\le C\), there are \(O(C_*/d)\) positive C multiples including any endpoints; the exact unitary and C-coprimality conditions may enlarge only this positive count. Thus the arithmetic size is
\[
 \ll_* \frac{W V_D\sqrt{C_*}}{S^2}
 \sum_{d\ge D_*} d^{-5/2}(A,d)
 \ll_* \frac{W V_D\sqrt{C_*}}{S^2}D_*^{-3/2}.
\]
For the last step, expand the gcd by a sum of divisors \(f\mid(A,d)\). For \(f\le D_*\), the multiples d-tail contributes \(O(D_*^{-3/2})\) per such f after multiplying by f. For \(f>D_*\), the full multiple sum is \(O(f^{-3/2})\). Sum \(\tau(A)\) at the allowed subpower rate. The formula does not infer anything for nonunitary \(d\) or \(d\) involving Q.

## 3. Full m divisible by C, including shared prime powers

Here \(m=Ct>0\), with genuine \(t\)-aperture \(O(W/C_*)\). In the stated scales its exponent is at most .0037175 (see the ledger), so every nonzero such t is a unit at all true primes. If \(W<C_*\) up to the fixed dyad constants this list is either empty or still bounded by \(O(W/C_*)\); the trivial endpoint 1 is not added.

Write \(C=C_1C_0\), \(C_1=\prod_{\ell\mid Q,\ \ell^e\parallel C}\ell^e\), so \((C_0,Q)=1\). At a true shared prime \(\ell^e\parallel C,\ e\ge1\), the actual modulus in \(QC\) is \(\ell^{e+1}\) and the m-argument has exact valuation e. If \(v_\ell(v)<e\), factor \(\ell^{v_\ell(v)}\) first. The resulting modulus has exponent at least two, with one argument a unit and the other divisible by \(\ell\); summing the final base-\(\ell\) digit of the Kloosterman root gives zero, since the inverse-phase derivative is then nonzero modulo \(\ell\). If \(\ell^e\mid v\), factor \(\ell^e\); the first reduced argument is a unit mod \(\ell\), so the local bound is \(O(\ell^e\sqrt\ell)\). This uses the actual \(A,T\) units at \(\ell\). At a true prime not shared by C the first m-argument is directly a unit; its bound is \(O(\sqrt\ell)\). Thus a nonzero term has \(v=C_1 v'\) on the true shortened positive dyad, and the combined Q-local bound is \(O(C_1\sqrt Q)\). At \(C_0\) the exact factor is \(c_{C_0}(A v')\), since the removed \(C_1,T,Q\) factors are units there. By §1 its v′ sum is at most \((V_D/C_1)\tau(C_0)(A,C_0)\); the factor \(C_1\) is reimbursed by that exact positive shortening. If the shortened list is empty there is no term.

Consequently the pre-prime arithmetic size from this axis is
\[
 \ll_* \sum_{C\asymp C_*}\frac{W V_D\sqrt Q}{Q C^2\sqrt T}
              (A,C_0)\,\tau(C_0)
 \ll_* \frac{W V_D}{S^2 C_*}.
\]
For the last step \((A,C_0)\le(A,C)\) and \(\sum_{C\asymp C_*}(A,C)\ll C_*\,\tau(A)\) by the same actual positive multiples count over divisors of A, including the possible shared Q powers. This proof never assumes \(A\) is a unit mod C.

## 4. Original normalization and exact corners

The original raw exterior coefficient is \(S/(J_B S^4 G)\). Sum the true \(O_*(G)\) signed k count once and the four actual prime counts \(O_*(S^4)\), and multiply by the two original Voronoi scalars. Set
\[
 \omega=\frac{W N_1}{S^6},\qquad \upsilon=\frac{V_D M}{Q^2 T}.
\]
Then the respective normalized bounds before the common \(A^{.001000}\) are
\[
 O_*\!\left(\omega\upsilon\,\frac{S^5\sqrt{C_*}}{J_B D_*^{3/2}}\right),
 \qquad
 O_*\!\left(\omega\upsilon\,\frac{S^5}{J_B C_*}\right).
\]
For example \(M N_1 W V_D=S^6 Q^2T\,\omega\upsilon\) cancels the displayed Voronoi denominators and the \(S^{-2}\) factor just accounted for; it does not create an independent new dual length. The normalization keeps \(C_*\asymp\sqrt{A W V_D}/(Q\sqrt T)\) and \(J_B=\sqrt{AMV}/(S^3 B)\).

Here is a conservative explicit ledger for the same physical dyads. Use
\[
 \sigma=\log_A S\in[.147645,.147655],\quad
 g=\log_A G\in[.027200,.028250],\quad
 b_B=-\log_A B\in[0,.003500].
\]
Let \(w=\log_A\omega,\ z=\log_A\upsilon\) both in \([-.000250,.000250]\); let
\(m_0=\log_A(M/S^3),v_0=\log_A(V/(GS^2))\) both in \([-.000025,.000025]\),
and \(n_0=\log_A(N_1/(GS^2))\in[-.000525,.000250]\) from the actual \(\nu\) gate \([A^{-.000500}V,A^{.000225}V]\). These are only real dyad parameters, not any Fourier label of the rotated matrix. The two exponents including the common .001000 are respectively
\[
 \frac{23}{4}\sigma-\frac14-\frac34g-b_B
 +\frac54(w+z)-\frac14 n_0-\frac34m_0-\frac12v_0
 -\frac32(.388000)+.001000 ,
\]
\[
 5\sigma-1-b_B+\frac12(w+z+n_0-v_0)+.001000 .
\]
Independent extrema give \(-.00159625\) and \(-.26033750\). The \(W/C_*\) exponent used for the actual t endpoint is
\[
 \frac72\sigma-\frac12-\frac12g+\frac12(w-z-n_0+m_0)\le .0037175.
\]
Choose aggregate freely small losses below .000100. The arithmetic unitary gcd, the full divisibility axis, and every scale here are on the literal regenerated fixed term of the cited diagnostic. There is no claim on the remaining generic dual units or ordinary signed covariance.

The companion finite test verifies the exact unitary CRT identity, the shared-prime power vanishing, nonzero shortening/product and rational corners in the displayed scales.
