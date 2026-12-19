# Exact zero-share double-IE term: short basis cancellation and very skew direction obstruction

Structural partial result. Use the actual shared \((h,a)\) positive rank-one covariance of [RankOneSameDirection](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneSameDirection.md), at fixed genuine \(f,d,\nu,a_r\), two **different** rank-one primitive directions, and two right tuples with **zero shared primes**. Keep the signed \(\nu\) frame only on the literal \((\nu,d)=1\) sector for the conclusions below, with fixed \(\mathfrak A,Z_{\rm L}\) d-units, so the canonical signed \(A_0\equiv\mathfrak A\nu\bar Z_{\rm L}\pmod d\) is a d-unit. This note concerns **only \(e=g=1\)** of two exact unit inclusion–exclusions described below; it neither estimates nor deletes the other signed IE terms or changes the original primal rank-one comparison. In particular no nonempty high-skew sector, nor any bound in the generic borderline cycle, is claimed.

Write \(Q,Q'\) for the two true four-prime products and \(N=Q Q'\); \(N\) consists of all eight true distinct primes. Write \(Z\bmod N\) for the CRT of the eight actual signed angular representatives as residues at their own primes. Define \(A_{\rm sc}=a_r E/f,\ T=S^4/X,\ c=f/a_r\). The normalized real caps on the shared \((h,a)\) frame are smooth on \((h-A_0/d)/T,\ a/A_{\rm sc}\), with uniform original mode derivatives and tails. The fixed right weights, palettes and both rank-one direction labels are held, independent of \(h,a\). No smoothing in any right prime, dual angle, \(\nu\), or d is needed.

## 1. Exact signed term and canonical shift

For every p in the two disjoint tuples the local factor at shared \(h,a\) is the true \(1_{p\nmid a}(1_{h-caz\equiv A_0\bar d\ (p)}-1/p)\) from the \(\xi\)-unit angular Fourier expansion. The product of the eight centered parts is exactly \(N^{-1}\sum_{u\bmod N}^{*}e_N(u(h-ca Z-A_0\bar d))\). Open the output a-unit condition by \(e\mid N,\ e\mid a\), and open the genuine Fourier u-unit condition by \(g\mid N,\ g\mid u\), both by their exact \(\mu\) identities. The \(e=g=1\) term has the full a-line and full u-period. In spatial h,a coordinates it is precisely **all eight hits** without an a-unit gate: the full u mean is \(1_{h-ca Z=A_0\bar d\ (N)}\). Thus it is not the whole signed centered expression and does not inherit any previously imposed nontrivial unit mask in h,a.

For this exact single term use ordinary double Poisson in the genuine shared h,a real test \(W\). After the finite angle Fourier, a dual integer pair is
\[
 (R_*,X_*)\in\Lambda=\{(R_*,X_*)\in\mathbb Z^2:
                       R_*+c Z X_*\equiv0\pmod N\}.
\]
The determinant is \(N\), and projection onto \(X_*\) is surjective onto \(\mathbb Z\). The normalized size is \(A_{\rm sc}T/N\) times the lattice sum of the original transformed Schwartz weight at \((A_{\rm sc}R_*/N,T X_*/N)\), with signed coordinate conventions, times
\[
                           e_d(A_0 X_*\bar N).
\tag{1}
\]
Indeed \(h\)-Poisson writes \(X_*=u-nN\). The real origin shift gives \(e((A_0/d)(u/N-n))\). Exact reciprocal expansion of \(e_N(-A_0 u\bar d)\) supplies \(e(-A_0 u/(dN))e_d(A_0 u\bar N)\), leaving exactly (1). This retains the actual real h translation; no assumption \(A_0=0\) or an enumeration of artificial h residue classes was made. The original output a-unit exception and all centered terms must be restored by all \(e,g\) summands if using the full covariance.

## 2. Signed cancellation on a genuinely short basis

Scale \(\Lambda\) by \((A_{\rm sc}/N,T/N)\), and let its successive minima be \(\lambda_1\le\lambda_2\) in any fixed comparable norm. A genuinely reduced lattice basis \(b_1,b_2\) has comparable respective lengths, \(b_1\) shortest up to a fixed constant, and \(\lambda_1\lambda_2\asymp A_{\rm sc}T/N\). Write \(X_i\) for each basis vector's actual second integer coordinate. Since projection of the full lattice onto X is surjective, \(\gcd(X_1,X_2)=1\). Thus at least one of these vectors has nontrivial carrier (1) under the actual nonzero unit \(A_0\). Along such a lattice vector the smooth line length is \(\gg 1/\lambda_i\); exact one-dimensional Poisson at the phase step \(A_0 X_i\bar N/d\) then gives arbitrary-power decay whenever \(\lambda_i d\ll A^{-\epsilon}\), for a fixed \(\epsilon>0\). Remaining parallel line count and all full-frame outside scales are polynomial, so stronger Schwartz orders absorb them. This gives per fixed genuine tuple pair cancellation for \(\lambda_2\ll A^{-\epsilon}/d\), **not** a replacement of every lattice by its Haar mean.

In the opposite very skew case the actually shortest b may be used, regardless of the long basis vector. If \(\lambda_2\gg A^\epsilon\), then \(\lambda_1\ll A_{\rm sc}T/(N\lambda_2)\ll A^{-\epsilon'}/d\) for a fixed \(\epsilon'>0\) on the actual box scales: \(A_{\rm sc}\ll_*E\), \(T=S^4/X\), \(X\) on its original effective scale, \(N\asymp S^8\), and \(d\ll_*A^{.29005}\). Thus a nontrivial phase along b again gives arbitrary-power decay. If the phase along b is trivial, writing \(b=(R_b,X_b)\), the actual unit hypothesis forces \(d\mid X_b\). Lattice primitivity of b also forces \((R_b,d)=1\): if a prime factor of d divided both coordinates then division by it would preserve the N-lattice congruence, because \((d,N)=1\), and give a shorter nonzero lattice vector. In particular \(X_b=0\) is impossible on this short scale since it would force \(R_b\equiv0\pmod N\) and \(0<|R_b|\ll N\).

Now \(a_r\mid d\), so the integral vector
\[
                         v_b=(R_b,X_b/a_r)
\]
satisfies the *original* primal congruences modulo each prime in both tuples, even if its second coordinate is not a right unit. There is no extra \(a_r\) on its first coordinate. The scaled bounds are
\[
       |R_b|\ll T/\lambda_2,\qquad
       |X_b/a_r|\ll (E/f)/\lambda_2.
\]
For each actual primitive original direction \(\omega_i=(r_{0,i},\xi_{0,i})\) its determinant with \(v_b\) is an integer multiple of its true product \(Q_i\), because both vectors satisfy the same homogeneous congruences at every p in that tuple. Its absolute size is at most
\[
 O_*\!\left(\frac{T X+ER/f}{\lambda_2}\right)
                         =O_*\!\left(\frac{S^4}{\lambda_2}\right).
\]
For \(\lambda_2\gg A^\epsilon\), after taking the effective tail exponents small enough relative to \(\epsilon\), this is strictly below \(Q_i\asymp S^4\). Both determinants vanish, contradicting the **different** direction selector. Thus a phase-trivial b cannot occur at those very skew shapes. This is a genuine obstruction, not a claimed quantitative mass of a nonempty signed sector. A direct independent upper bound \(\lambda_2\ll_*a_r\) follows from the independent actual lattice vectors \(Q'(r_{0,1},a_r\xi_{0,1})\), \(Q(r_{0,2},a_r\xi_{0,2})\), so such shapes, if present, require a large actual \(a_r\).

For example the earlier candidate \(\lambda_2\ge A^{.400}/d\) implies \(\lambda_2\gg_*A^{.1099}\) and lies in this obstruction. It should not be advertised as a new quantitatively nonempty high-skew branch in an original comparison. On actual clean dominant widths \(\gamma=E/(fX)\ll_* A^{.02}\), one can also see that the phase-trivial \(v_b\) falls in the genuine common primal rectangle at this threshold, with \(X_b/d\ll_* A_{\rm sc}/A^{.400}\ll S\), hence \((X_b,Q Q')=1\); this is a direct same-direction contradiction, not needed for the determinant proof.

## 3. Borderline actual carrier and remaining issue

For a retained phase-trivial shortest \(b=(R_b,d x)\), reduced basis determinant gives \(R_b X_2\equiv\pm N\bmod d\). Thus the remaining line phase is \(e_d(\pm A_0\overline{R_b})\), with **no right product** in its denominator coefficient. At the actual shared dual h,a and a true all-eight spatial hit (which is this \(e=g=1\) term), eliminating the slope gives
\[
                 N\mid x(dh-A_0)+a R_b .
\]
Whenever \(\lambda_2\) is near \(1/d\) or larger, the right side has size \(O_*(A_{\rm sc}T/\lambda_2)\ll_*N\) in the native first box, so it is exactly zero. This fixes the ambient direction of the auxiliary b at the shared address, not the original rank-one primitive direction of either tuple. At \(\lambda_2\asymp1/d\), the possible b rectangle after the \(d\mid X_b\) restriction and the exact remaining inverse-R phase still has the original critical volume; no signed covariance removal follows. All \(e,g\ne1\) IE terms and the one-shared-prime overlap require their own proof and are not inferred here.
[Exact finite checker](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneZeroShareShortBasisCheck.py).
