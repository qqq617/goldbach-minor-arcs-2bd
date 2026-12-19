# Borderline unit restoration with one common extremal slope-lattice vector

Exact reduction and a restricted different-direction estimate. Follow the shared \((h,a)\) dual covariance of [RankOneSameDirection](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneSameDirection.md) and the exact reciprocal normalization of [RankOneZeroShareShortBasis](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneZeroShareShortBasis.md). It is **not** a bound for the primitive-shortest-vector critical cross and does not cover nontrivial left phase along the shortest vector. No arithmetic occurrence of a particular asymptotic successive-minimum dyad is asserted.

Fix an original \(f,d,\nu,a_r\) frame, true colors, real modes, and two eligible right tuples. Put \(c=f/a_r,\ A_{\rm sc}=a_r E/f,\ T=S^4/X\). In zero-share use its whole centered product at the eight distinct right primes, with active product \(N\). In exactly-one-share with **unequal genuine signed angles** at the shared p, first use the exact local identity
\[
 D_p(z)D_p(z')=-p^{-1}(D_p(z)+D_p(z'))-p^{-2},
 \qquad z\ne z',
\]
on the original output-a-unit frame (two spikes cannot coincide on their organic \(o(p)\) supports). The two linear pieces have seven active primes \(N\) and the constant piece has six active primes, with the shared prime \(p_{\rm sh}\) still in the actual output a-unit set \(P_{\rm out}\). Here \(P_{\rm out}\) denotes the product of all distinct right primes in the tuple-pair; \(N\mid P_{\rm out}\). The actual a,h real cap and coefficient weights are held as before. In the signed shared covariance, the two copies give smooth factors in \(a/A_{\rm sc}\) and \((h-A_0/d)/T\), up to the original separated mixed smooth modes. Products and conjugates preserve all fixed mixed seminorms by Leibniz, uniformly in the fixed tuple. The outer shift \(A_0/d\) is held fixed.

For each piece let \(Z\bmod N\) be the true CRT of the active angles. Define the **common** lattice
\[
      \Lambda_N=\{(R,X)\in\mathbb Z^2:
                              R+c Z X\equiv0\pmod N\}
\]
and scale its coordinates by \(A_{\rm sc}/N,\ T/N\). Choose a reduced actual basis \(b=(R_b,X_b), b_2\), with b a shortest primitive lattice vector and scaled lengths \(\lambda_1,\lambda_2\); in this orientation \(\lambda_1\lambda_2\asymp A_{\rm sc}T/N\) and the angle of a reduced basis is bounded away from zero. Retain precisely the tuple rows with
\[
            \lambda_2\asymp_*1/d,\qquad d\mid X_b,\qquad X_b\ne0 .
\tag{1}
\]
Use soft effective dyads so that their losses in this borderline condition and smooth widths are smaller than the actual gap \(E/S^2\ll_*A^{-.00109}\). The orientation convention and tie-breaking for shortest b are fixed before summing h or a. The conclusion holds with the actual existing \(A_0\ne0\bmod d\); if \(\nu\) is a d-unit, \(d\mid X_b\) is exactly the trivial-left-phase condition along b. We do not silently impose that unit condition on every original \(\nu\) row.

## 1. Restore X units on the same lattice basis for every a-unit tag

Expand the output \((a,P_{\rm out})=1\) by the genuine \(\mu(e)\), \(e\mid P_{\rm out}\), \(a=e a'\). For each such e, completing h and a' before opening X units gives the exact prefactor \(A_{\rm sc}T/(eN)\), left phase \(e_d(A_0 X\bar N)\), and residual positions in the \(e\) horizontal cosets
\[
 \bigcup_{j\bmod e}\bigl((jN/e,0)+\Lambda_N\bigr).
\tag{2}
\]
The R coordinate may be rational in these intermediate cosets. To verify (2), write the original integral a-dual \(R_e\equiv-e c Z X\pmod N\), then \(R=R_e/e=-cZX+(N/e)v\); split the true integer v modulo e. This holds even if e includes the inactive shared prime outside N. The genuine X-unit gate is \((X,N)=1\), exactly the finite local spectrum of the active centered factors. The same real Fourier shift \((h-A_0/d)\) cancels by (2) of ShortBasis, independent of e or the horizontal coset. All cosets have the **same** b direction and same b₂, not a shortest vector chosen independently after each IE tag.

Let \(k_b=(X_b,N)\). Since \(b\) is lattice primitive and \(N\) squarefree, \(\gcd(R_b,X_b)=k_b\): every common factor must divide N, and no common p-factor can have valuation at least two because division by p would still satisfy the congruence at each prime and shorten the vector. Conversely \(p\mid(X_b,N)\) implies \(p\mid R_b\). Also \((R_b,d)=1\) on (1): a common factor of \(R_b,X_b\) lying in d would be coprime to N, contrary to lattice primitivity. In particular \(R_b\ne0\). For fixed horizontal coset and coefficient \(n\) of \(b_2\), a b-line has X coordinate \(nX_2+m X_b\). At a prime dividing \(k_b\), its X-unit condition is constant along the line; retain it **exactly**. At all other primes of N any divisor condition \(g\mid X\) is one genuine arithmetic progression in m. Along this line the phase (1) is constant, by \(d\mid X_b\).

For the actual smooth line profile at scale \(1/\lambda_1\), each such progression's sum equals \(g^{-1}\) times its line integral plus \(O_D((1+|n|\lambda_2)^{-D})\), uniformly including progression endpoints and over the horizontal coset after centering the reduced basis coordinates. This follows from the elementary total-variation bound \(\big|\sum_{m\equiv r(g)}F(m)-g^{-1}\int F\big|\le \int |F'|\), valid for complex weights and with the constant phase here pulled out. One may instead use the same bound relative to \(g^{-1}\sum_m F(m)\). Translate the horizontal coset representative by a lattice vector if needed so the coefficient in the long direction is centered within a bounded shift; a reduced basis has uniform transverse Schwartz decay. Inclusion–exclusion of the other p factors gives the factor \(\varphi(N/k_b)/(N/k_b)\) and an \(O_*(1)\) line error (at most \(2^8\) terms). Summing the true \(O_*(1+1/\lambda_2)\) b₂-lines and e horizontal cosets against \(A_{\rm sc}T/(eN)\) gives exact signed error \(O_*(\lambda_1(1+\lambda_2))=O_*(\lambda_1)\) on (1), uniformly in e. Sum the finite signed e tags. The resulting leading term restores the **whole true output a-unit** and retains the Fourier X-unit only at primes of \(k_b\), times the bounded factor \(\varphi(N/k_b)/(N/k_b)\). The error estimate does not replace a unit condition by its expected mean without the error just proved.

Under the actual first-box width gap, \(k_b\) is either 1 or a single right prime: (1) and the short-vector bounds give
\[
                      0<|X_b/d|\ll_* A_{\rm sc}\ll_*E\ll_*S^2
\]
with power slack for the organic \(\ll_*\) losses. Since d is a right unit, any right prime in \(k_b\) divides \(X_b/d\). This rules out two distinct right prime factors in \(k_b\) here.

## 2. Exact spatial line, and what is or is not canceled

Put \(b=k_b(R_0,d x_0)\); then \((R_0,x_0)=1\), \(R_0\) remains a d-unit. The leading term from §1 in the original h,a spatial variables has all active primes outside \(k_b\) **spikes**, and at \(k_b\) it retains the genuine centered h-factors. If \(p_*\) is the single prime content \(k_b\), the lattice relation b imposes the corresponding slope only modulo all primes outside \(p_*\) on \(b/p_*\). Combine those original spikes with the exact short-vector congruences. They force
\[
              N/k_b\ \mid\ x_0(d h-A_0)+a R_0 .
\]
The carrier has magnitude \(O_*(A_{\rm sc}T/(k_b\lambda_2))\). On (1) this is \(O_*(d A_{\rm sc}T/k_b)\), strictly smaller than \(N/k_b\) even for six active primes: \(d A_{\rm sc}T\ll_*A^{1.640}\) on the native dominant \(A_{\rm sc}T\ll_*A^{1.350}\), whereas \(N\gg_*A^{1.79934}\) at six primes. Here the genuine clean dominant normalization \(X\asymp_*\alpha K U_{\rm phys}/H\) has \(\alpha\asymp_*1\), and \(A_{\rm sc} T\le E S^4/X\asymp_* H^2 B_{\rm left}^2 S^3/(\alpha b^2 K)\), whose upper corner using \(K\gg_*\sqrt S\) is \(.017+.580600+.7504625=1.3480625\); the displayed \(1.350\) includes the soft slack. No such cap is asserted for a different source with tiny \(\alpha\). Thus the common signed line is **exact**:
\[
                 a=j x_0,\qquad dh-A_0=-j R_0 .
\tag{3}
\]
At least one of the two coordinates of b has its true shortest-vector scale; the caps and (1) imply \(|j|\ll_*k_b\), including both signs and the ordinary subunit exclusions.

If \(k_b=1\), there is no remaining centered active factor in this leading term. The active product's right-unit \(x_0\) and \(|j|\ll_*1<S\) make a automatically unit at all active primes on (3). If \(p_{\rm sh}\) is inactive in the shared constant branch, its separate output a-unit still remains, not artificially inferred. In the zero-share case, the restored leading term is literally \(\varphi(N)/N\) times the original all-spike \(e=g=1\) packet on the spatial line, with a polynomially controlled error. Thus restoring these unit tags does **not** by itself cancel the critical primitive-b contribution. At fixed \(\nu,j,R_0\), (3) yields \(d\mid Z_{\rm L}jR_0-\mathfrak A\nu\); the generic nonzero carrier divisor readback suffers the actual enlarged \(R_0\) window \(dT\) and the true f congruence. No missing cancellation on this line is asserted.

If \(k_b=p_*\), the remaining one genuine centered factor at p* has exact value **\(-1/p_*\)** on the actual output-a-unit line (3). Indeed the carrier at p* on (3) is \(-j(R_0+d c z x_0)\). The a-unit condition implies \(p_*\nmid jx_0\). The second factor cannot vanish modulo p*: otherwise \(b/p_*\) satisfies the original slope congruence at p* too (it already does at all other primes of N), contradicting shortest-vector primitivity. This is the true signed harmonic, not an artificial estimate of the unprojected p* phase.

## 3. Quantitative covariance bound on the prime-content subcase

Fix \(f,d,\nu,a_r\) and given right content prime \(p_*\). With \(A_{\rm sc},T\) fixed, the number of candidate integer \((R_0,x_0)\) is \(O_*(d A_{\rm sc}T/p_*^2)\) from the shortest-vector caps and \(x_0\ne0\); \(R_0\ne0\) is a d-unit. For each such record every active prime other than p* is recovered divisor-many from the true carrier \(R_0+d c z x_0\ne0\) at each fixed signed angle (nonzero follows modulo d). p* is fixed and belongs to an actual active role. Any inactive shared prime is summed with its exact harmonic weight. Thus all true tuples with this record have their total angle factor \(O_*(P_\theta^2)\) before shared role constants. The integer j in (3) has \(|j|\ll_* p_*\), and \(jR_0\equiv A_0\pmod d\) gives one actual progression with at most \(O_*(p_*/d)\) entries because right \(p_*\gg_*S\gg_*d\). Each j fixes h,a, and the exact remaining weight is \(1/p_*\) in absolute value. Summing the actual p* primes gives leading \(O_*(A_{\rm sc}T P_\theta^2/S)\). For a genuine one-share unequal-angle piece the shared \(1/p_{\rm sh}\), or the shared constant \(1/p_{\rm sh}^2\) summed over its free prime, supplies a further \(O_*(1/S)\). The two copies of the shared angle retain their actual \(L\)-widths in this upper bound; no artificial equality or spike at the removed shared prime.

For the quadrature error, the same b-record count with no j choices, and the exact scalar \(\lambda_1\ll A_{\rm sc} T d/N\) on this borderline, give total \(O_*(A_{\rm sc}T P_\theta^2(d\lambda_1)/S)\), with another \(1/S\) in the one-share slice just as above. At seven active primes \(d\lambda_1\ll_* A^{.58010+1.350-2.09923}\) is small. At six active primes its worst exponent is \(+.13076\), still covered by the two true S savings. Relative to the same positive comparator the one-share unequal-angle prime-content part therefore has covariance saving at least \(2(.299890)-.13076=.46902\) in the weaker error, and \(2(.299890)\) in the leading term. The original linear exponent base is at most \((.0085-.1340)/2+.1500925=.0873425\); the covariance saving is fourth-rooted. Thus this exact **different-direction one-share unequal-angle prime-content, phase-trivial borderline** slice is strictly paid, with the worst enclosing exponent \(-.0299125\), on the stated native dominant boxes and both restored unit gates. There is no nonemptiness assertion for this precise arithmetic sector.

For zero shared primes the \(\lambda_1\) restoration error is strictly harmless but the leading single \(S^{-1}\) saving alone is not enough at the unchanged threshold. The **ambient primitive** shortest vector case, the nontrivial left phases along b, and all complement covariance pieces remain open. This result is not a deletion in the primal/linear rank-one sum, and cannot be used to restrict a covariance before its defining positive comparison.
Pinned parameter sources: [left (B) box](FirstBoxFactoredEllLowH1CleanLinkedDualZero.md), [actual low-H gap](FirstBoxFactoredEllLowH1CleanLinkedFullyCenteredMarkedB.md), [clean Farey left scale](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalFareyT.md), and [common real modes](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalHighFQCommon.md).

[Exact finite checker](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneBorderlineUnitRestorationCheck.py).
