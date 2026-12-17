# First-box 56: large primitive-content divisor in the four-distinct digit-band lift

Use exactly the **unmasked** four-distinct \((z,w)\) projection of [the native rank note](2026-12-17-first-box-four-distinct-cofactor-rank.md), §1, on the shared-right note's common smooth \(k\)-band comparison. In particular
\[
 \ell z=t w-A\Delta,\quad \Delta=p'r'-pr\ne0,\quad
 p_i\mid z+a_iw,\quad p_i\nmid w,\quad z+a_iw\ne0
\]
for the four genuine different right primes, including signed integer Fourier representatives \(w\). The squared target remains \(N^4 S^4/(P^2K)\). This is not a condition on the original digit's gcd or on an older projected norm.

Set \(d_0=\gcd(|z|,|w|)>0\), \(A_0=(d_0,A)\), and fix a dyadic shell \(d_0\asymp G\), with \(A_0\) fixed for now. Use the primitive signed pair \((z_0,w_0)=(z/d_0,w/d_0)\), with \(w_0\ne0\). It obeys the exact determinant-\(A/A_0\) lattice congruence
\[
                 \ell z_0\equiv t w_0\pmod{A/A_0}.
 \tag{1}
\]
Indeed \(d_0(t w_0-\ell z_0)=A\Delta\); after dividing by \(A_0\), \(d_0/A_0\) is prime to \(A/A_0\). The index in (1) is \(A/A_0\) because \((\ell,A)=1\). At the main box \(|w_0|\ll W_*/G,\ |z_0|\ll Z_*/G\), where
\[
           W_* = P S^4/K,\qquad Z_* = W_*+A S^2/P,
\]
the second width follows from \(|t|\ll P, |\Delta|\ll S^2\). At Fourier tail index \(h\) one can use \(W_{*,h}=2^hW_*\), \(Z_{*,h}=W_{*,h}+A S^2/P\).

A centered box of half side lengths \(U,V>0\) in an index-\(D\) integer lattice contains at most \(O(1+UV/D)\) **ambient primitive** nonzero points. To verify this, scale the rectangle to a unit square, giving a real lattice of covolume \(D/(UV)\). If the contained points span a line through the origin, at most two of their unscaled integer points are primitive. Otherwise a shortest nonzero lattice vector has length \(l=O(1)\) and is primitive in the scaled lattice. The transverse row spacing for its lines is \(s=\operatorname{covol}(\Lambda)/l\); this follows by completing the shortest primitive lattice vector to a basis and projecting onto its orthogonal complement. Since some contained point is not parallel to that vector, \(s=O(1)\). There are \(O(1/s)\) transverse rows meeting the square and \(O(1/l)\) lattice points in each inside it. Their product is \(O(UV/D)\). This argument includes boxes with a side below one or a line through only a single primitive vector.

Apply this to (1); it gives \(O(1+W_{*,h}Z_{*,h} A_0/(G^2 A))\) possible reduced pairs for each \(\ell,t\). For each reduced pair and the actual AP labels \(a_i\), every \(p_i\) divides \(z_0+a_iw_0\): \(p_i\nmid d_0\) because \(p_i\nmid w\). The divisor arguments are nonzero by the original projection, and they give at most divisor-level many right tuples at polynomial sizes. Each fixes \(\Delta\ne0\) and recovers \(d_0\) from
\[
                     d_0(t w_0-\ell z_0)=A\Delta.
\]
There is no further sum over \(d_0\) inside its dyadic shell. This is a positive upper bound after absolute values on the Poisson packets, not on the original p- or k-sum. For the arbitrarily far tails first use the known rapid decay with the original polynomial label counts; elsewhere the divisor estimates are uniform. The tail growth of the volume is at most \(2^{2h}\), absorbed in the decay of \(\widehat W\). The \(\gcd(d_0,A)\) choices are divisor-level and there are only logarithmically many relevant content shells.

Combining the \(P^2 F^4\) actual AP slots and the prefactor \(K\) gives the following ratio to the squared target:
\[
   \ll_\epsilon A^\epsilon\left[
       \frac{K^2}{S^4}
        +\frac{A_0}{G^2}\left(\frac{P^2S^4}{A}+K S^2\right)\right].
 \tag{2}
\]
The estimates at the actual enclosing corners are
\[
 \log_A(P^2S^4/A)\le .725370,\quad
 \log_A(K S^2)\le .753105+o(1),\quad
 \log_A(K^2/S^4)\le -.894680+o(1).
\]
If \(d_0\ge A^{.754}\), then \(A_0\ll G\) and the dominant squared exponent in (2) is at most \(-.000895+o(1)\). If \((d_0,A)=1\), it is enough that \(d_0\ge A^{.377}\), with the same strict margin, because \(A_0=1\). These two flags can be applied in a disjoint order. More finely (2) retains the exact mixed dependence \(A_0/G^2\). The genuine primitive small-content covariance remains unresolved. To combine with the two rank flags one can first charge this content sector, then charge those flags on its complement: their separate absolute packet bounds remain valid when restricted to subsets. Nothing asserts monotonicity of a signed covariance without that domination.

[Finite CRT, rank reconstruction and rational corner checks](check-first-box-four-distinct-rank-gcd.py).
