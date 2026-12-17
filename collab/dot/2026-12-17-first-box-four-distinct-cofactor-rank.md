# First-box 56: true low-rank cofactor directions in the four-distinct digit-band lift

This is a subfamily of the **unmasked** positive second moment of [the shared-right digit-band note](2026-12-17-first-box-shared-right-digit-band.md), after its genuine repeated right primes are paid. It does not import any original row gcd, E2, D8 or other mask. Two standalone rank flags are bounded below; the remaining four-distinct dense covariance is not estimated.

## 1. Exact native projection for four distinct primes

Use the exact notation and common smooth nonnegative \(W(k/K)\) of that note, with \(W(0)=0\) and \(K\lesssim H A^{o(1)}\). Retain the actual common \(\ell,t\), with \(u,d,u',d'\equiv t\pmod\ell\) the four left labels. Write
\[
 (u,d,u',d')=(t+\ell a,t+\ell b,t+\ell a',t+\ell b'),
 \qquad p_1,p_2,p_3,p_4=p,r,p',r'.
\]
The four original primes \(p,r,p',r'\asymp S\) are distinct and all the original own units hold. Put \(Q_1=pr,\ Q_2=p'r'\), \(\Delta=Q_2-Q_1\ne0\), and \(\mathcal L=\ell Q_1Q_2\). The exact original \(m_0,m_0'\) classes give the difference numerator \(m_0Q_2-m_0'Q_1\bmod\mathcal L\). Poisson of the common real band has packets
\[
 K\,\widehat W(-K w/\mathcal L),\qquad
 w\equiv m_0Q_2-m_0'Q_1\pmod{\mathcal L}.
\]
In particular \(t w\equiv A\Delta\pmod\ell\), so put \(z=(t w-A\Delta)/\ell\) as an exact integer. For \(a_1,a_2,a_3,a_4=a,b,a',b'\), the remaining CRT conditions are exactly
\[
                   p_i\mid z+a_i w \qquad(1\le i\le4).
 \tag{1}
\]
For example \(u w\equiv A Q_2\pmod p\), since \(w\equiv m_0Q_2\pmod p\); subtracting \(A\Delta\) gives \(\ell(z+a w)\equiv 0\pmod p\). At \(p'\) the corresponding local numerator is \(-A Q_1\), giving the same congruence after subtracting \(A\Delta\). The \(r,r'\) equations are identical with their own left labels. This also shows \(p_i\nmid w\) at every right prime: \(A\), the opposite product, and the own left label are units. This works for negative representatives \(w\) and implies \(w\ne0\). Each \(z+a_iw\) is nonzero: if one vanishes, there is another \(a_j\ne a_i\) since \(a\ne b\), and the true \(p_j>|a_j-a_i|\) would divide the nonzero \((a_j-a_i)w\), impossible. No exceptional zero coefficient needs a divisor bound.

Effective boxes may be taken as \(|w|\ll W_*:=P S^4/K,\ |z|\ll W_*+A S^2/P\); in successive tails the first term is multiplied by \(2^h\) and the Fourier coefficient decays by arbitrary powers of \(2^h\). The sums below are upper bounds for the absolute packet count with uniformly bounded smooth mode coefficients. The original normalized second moment target is \(N^4 S^4/(P^2K)\), from equation (2) of the shared-right note.

## 2. A primitive direction of all four single-prime cofactors

Let \(X_i=(z+a_i w)/p_i\), all nonzero integers. Consider points where the primitive direction of the four-vector \(X\) has height at most \(D\), i.e. write \(X_i=v c_i\) with \(v>0\), \(c_i\) signed, \(\gcd_i(|c_i|)=1\) and \(\max_i|c_i|\le D\). At fixed \((\ell,t,a_i)\), signed \(c_i\), and first two true right primes \(p,r\), put the rational numbers \(Z=z/v,\ J=w/v\). They are uniquely specified by
\[
                       Z+a_i J=p_i c_i,\qquad i=1,2,
\]
since \(a\ne b\). The other two equations determine \(p',r'\) uniquely, each \(c_i\ne0\). Keeping only actual eligible distinct primes can only reduce this count. Then \(v(tJ-\ell Z)=A\Delta\) recovers \(v\) uniquely; the right side is nonzero by unique factorization of the distinct right primes. Every retained \(w,z\) is thereby determined. There is no additional representative sum, in either sign or far tail, after this recovery.

There are \(O(D^4)\) directions and \(O(S^2)\) first right labels. Over the \(O(P^2 F^4)\) common residue and AP labels, the contribution to the second moment is therefore \(\ll A^\epsilon K P^2 F^4 D^4 S^2\). Its ratio to the target is
\[
                    A^\epsilon\,\frac{K^2 D^4}{S^2}.
 \tag{2}
\]
At \(D=A^{.073}\), the signed-band squared exponent is at most \(2(h-\sigma)+.292\le-.00290\). This is a standalone rank flag, independent of whether any left atoms coincide.

## 3. A larger two-cofactor rank direction when the left atom sets coincide

Here impose the actual equality of unordered two-element left sets \(\{u,d\}=\{u',d'\}\); both copies have distinct own left primes. In the ordered matching \(u'=u,d'=d\) let
\[
       X=(z+a w)/(p p'),\qquad Y=(z+b w)/(r r').
\]
The divisibilities from (1) and the distinct true primes ensure these are nonzero integers. Combining their defining relations with \(\ell z=t w-A\Delta\) gives
\[
                  d p p' X-u r r'Y=A g\Delta,\qquad
                  g=(u-d)/\ell\ne0 .
\]
If \((X,Y)=v(b_0,a_0)\) has signed primitive height at most \(D\), fix \(p,p',r\) and \((b_0,a_0)\). The fourth prime satisfies
\[
 r'(a_0 u r v+A g p')=b_0 d p p'v+A g p r.
\]
Its linear coefficient, if nonzero, divides the nonzero integer
\(A g p(a_0 u r^2-b_0 d p'^2)\). This comes from eliminating \(v\) between the coefficient and right-hand side. For \(D<u\) the integer cannot vanish, because equality would force the genuine \(u\) to divide the nonzero \(b_0\) (the primes \(u,d,p'\) are distinct). The same resultant prevents the coefficient itself from vanishing in a solution. Thus divisor-level many signed coefficient values recover \(v\), then \(r'\), then \(w,z\). In the last step subtract the two equations \(z+a w=p p'X,\ z+b w=r r'Y\) and use \(a\ne b\).

For the swapped matching \(u'=d,d'=u\) set \(X=(z+a w)/(p r')\), \(Y=(z+b w)/(r p')\). The corresponding equation for \(r'\) is
\[
 r'(b_0 d p v-A g p')=a_0 u r p'v-A g p r.
\]
The resultant is the nonzero integer \(A g r(a_0 u p'^2-b_0 d p^2)\), with the same argument. This branch has the same divisor-level recovery. Both branches allow both signs of \(v\) or equivalently fix \(v>0\) and use signed directions.

There are only \(O(P^2F^2)\) actual AP labels in these two matchings. Using the \(O(D^2)\) directions and \(O(S^3)\) chosen right labels gives ratio
\[
                         A^\epsilon\,\frac{K^2 D^2}{S F^2}.
 \tag{3}
\]
The squared exponent at \(D=A^{.024}\) is at most \(4q-\sigma-2+.048\le-.001890\). This second rank flag is not a claim for general mixed left atoms or for unrelated rational coincidences. The two flags can be imposed in any specified disjoint order because each proof bounds an absolute nonnegative packet count and restricting its support can only decrease that bound. One must not replace the signed union of arbitrary new masks by its signed pieces without this absolute domination.

[Finite CRT, rank reconstruction and rational corner checks](check-first-box-four-distinct-rank-gcd.py).
