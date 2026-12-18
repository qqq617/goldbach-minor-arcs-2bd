# Wholly right-unit switched m: full-right holomorphic low product

**Scope.** Use [smooth unit] at the exact same cusp after the single actual small-divisor Möbius expansion \(d\mid ag\). This note estimates the same-sign holomorphic source whose primitive conductor retains **all four right primes**, including its auxiliary old lifts, on the stated original \(|k|,|n|\) dyads. No odd/Maaß argument or sign-pair subtraction is used. The complementary holomorphic high product, even Maaß, and original \(k_{\rm d}\)-no-axis remain open.

Write \(R=rr',\ S=pp',\ Q_*=RS,\ K_0=FD^2,\ Y_0=HD^2\), with the four distinct genuine right primes \(\asymp D\), and take \(K=|k|,\ Y=|n|\) nonzero dyads, \(x=K/K_0,\ y=Y/Y_0\). At level \(Q_*d\), the literal inputs are \(Sk,An\), \(A,k,n\) right-unit; the ordinary \(1/c\) exterior is \(BS\). In the unchanged smooth tests,
\[
 Z=4\pi\sqrt{S|k|A|n|}/(Q_*w),\qquad Z_0^2\asymp_*xy.
\]
In each dyad the coefficient has the common normalized separation in [cuspidal old packets], §1, using the actual \(k,n\) in \(w/N\leftrightarrow Z/Z_0\); the finite \(e_R(-k\overline{ag})\) does not depend on \(w\). Keeping a cutoff on those integer dyad records does not move an arch factor into either arithmetic measure.

Only agreement of the signs of the two inputs has a holomorphic source: for two negative inputs reflect both in the real Kloosterman sum simultaneously to use the same positive-index formula. Keep its original signed/complex coefficient, and handle the two same-sign choices separately in the upper bound. The true common normalized arch at even weight \(\ell\ge2\) is \(4i^\ell\int\phi(Z)J_{\ell-1}(Z)\,dZ/Z\), with the usual matching positive Petersson harmonic weight (cf. [Kuznetsov], §2.5). At \(Z_0\ll1\) it is \(O_*(Z_0)\) after summing the polynomial weight factors: the series bound is \(|J_{\ell-1}(z)|\le (z/2)^{\ell-1}e^{z^2/4}/\Gamma(\ell)\) for real \(z>0\). The actual smallest weight, \(\ell=2\), has \(J_1(z)=z/2+O(z^3)\) and is charged the factor \(Z_0\), not \(Z_0^2\). There is no weight-zero holomorphic cusp term or opposite-sign holomorphic vector, and no need to subtract a signed leading \(J_1\) kernel.

For a true primitive level \(L=Q_*d_f,\ d_f\mid d\), the two \(S\)-primes are each new of exponent one and \(\lambda_f(S)\) has absolute value \(S^{-1/2}\). At all auxiliary primes use exactly the packet expansion in [cuspidal old packets], §2. Two lift shifts \(d_1,d_2\mid d/d_f\) have normalized factor \(O_*((d_f/d)\sqrt{d_1 d_2})\); the first column has \(d_1\mid k\), length and squared norm \(O_*(K/d_1)\). On the other, \(d_2\mid A n\) is \(d_n\mid n\) for \(d_n=d_2/(d_2,A)\). Peel actual bad-prime factors of \(A'=A/(A,d_2)\) at \(L\) by the local geometric Hecke powers (bounded by one); apply the exact inverse Hecke identity with good \(b\mid (A'_{\rm good},n/d_n)\). This leaves a single coprime fixed factor \(\lambda_f(A'_{\rm good}/b)\), bounded by a divisor weight by Deligne, and length \(Y/(d_n b)\) in the other column, with no norm increase. All masks and shortenings remain in the original coefficient arrays and do not shift \(K,Y,Z\) in the test. The factor \(1/\sqrt{d_1}\) cancels the first lift factor; the remaining \((d_f/d)\sqrt{d_2}\le1\). Divisor sums in the real \(d\mid ag\) and these decompositions cost only subpower.

The two ordinary positive holomorphic sieves and Cauchy at the actual \(L\) have length factors bounded by \(1\) up to subpower since \(K_0,Y_0\ll_*D^4\). The true \(n=q_2h_1-q_1h_2\) coefficient norm is \(O_*(H B(Y))\),
\[
 B(Y)=\min\!\left(1,\sqrt{(1+Y/D^2)/H}\right).
\]
This follows by the injection of the actual digits (both signed caps are smaller than their coprime \(q_i\)), then fixing \(h_1\) when counting the \(h_2\) interval. No difference- or product-character estimate is used. The positivity is only in the final two sieve norms, not a termwise enlargement of the signed same-sign source.

With \(PG\ll_*F,\ F=N/B\), sum the actual \(g,d\) and the true right tuples, using \(BS/\sqrt S\) as exterior. Relative to the original \(N^2D^4/P\) target the result at small \(Z_0\) is
\[
 \ll_* \frac{D^2 H\sqrt F}{N}\ x\sqrt y\, B(Y).             \tag{1}
\]
The exact closed-frame worst baseline is \(+.186510\). Thus the original same-sign holomorphic packet
\[
 \begin{cases}
 xy\le A^{-.188}, &Y\ge D^2,\\
 x\sqrt{y/H}\le A^{-.188}, &Y\le D^2
 \end{cases}
\]
is strict, with worst \(-.001490\): in the first range \(B(Y)\ll\sqrt y\), and in the second \(B(Y)\ll H^{-1/2}\). Both conditions really imply \(xy\le A^{-.188}\) (in the second use \(yH\le1\)), as needed for the small arch. In particular the genuine first slot \(x\le A^{-.188}\) is paid uniformly throughout the true second-column support \(y\ll_*1\), with the same soft loss; tails and nonempty dyadic endpoints can be chosen inside the strict margin. Nothing here estimates the remaining same-sign holomorphic high product.

[smooth unit]: first-box-switched-m-unit-smooth-right-w.md
[cuspidal old packets]: first-box-switched-m-unit-same-cusp-old.md
[Kuznetsov]: https://arxiv.org/pdf/1411.4467
[Exact checker](check-first-box-switched-m-unit-holo-low-product.py)
