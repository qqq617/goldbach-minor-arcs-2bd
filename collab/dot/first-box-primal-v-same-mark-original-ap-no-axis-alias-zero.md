# Original full AP: the zero outer alias is structurally absent on the direct no-axis completion

**Scope.** In [AP complete], use the original restricted-\(u\) four-distinct full-AP complete expression with \((u,Q_4)=1\). The support of its outside real smooth factor \(\mathcal W(v/N,g/G)\) has \(g>0\) in its true shell, and its compact extension can and does vanish at the normalized coordinate \(g/G=0\). This note records an exact Fourier identity for the **ordinary no-axis** right-unit \(k_{\rm d}\) comparison. It removes no nonzero-\(j\) contribution and is not an estimate of the no-axis.

Keep the true indicator \((k_{\rm d},Q_4)=1\) by finite \(d\mid Q_4\) inclusion-exclusion, \(k_{\rm d}=d k\) in each term. Write \(P_2=pp'\), \(R=rr'\), \(d_p=(d,P_2)\), \(d_r=(d,R)\), \(P_0=P_2/d_p\), \(c=uQ_4/d\). Then the original finite selector \(a k_{\rm d}+\ell_{\rm d}R\equiv0\bmod P_2\) is equivalent to
\[
 \ell_{\rm d}=d_p z,\qquad z\equiv-a d_r\bar R\, k\pmod{P_0}.
\]
The two actual smooth arguments are \(kN/c,zG/P_0\). In the expanded Kloosterman \(S_{uQ_4}(d k,-An)\), \(x\) remains a unit modulo the **full** \(uQ_4\); the additive \(k\)-frequency is \(e_c(kx)\), and the inverse phase remains at its original full modulus. No change in a local Kloosterman normalization, unit gate, or digit \(n\) is made in this IE operation.

Write \(\widehat{\mathcal W}(y,z)=\iint\mathcal W(v_0,g_0)e(-v_0y-g_0z)\,d v_0\,d g_0\). Apply Poisson first to the exact \(z\)-progression, and then to unrestricted \(k\), at fixed \(x\). This gives coefficients
\[
 \frac{c}{NG}\ \mathcal W(\nu/N,-j/G),\qquad
 \nu\equiv x-(c/P_0)\,j a d_r\bar R\pmod c .
\]
In detail, the \(z\)-Poisson introduces \(j\), \(e_{P_0}(-j a d_r\bar R k)\), prefactor \(1/G\), and Fourier argument \(-j/G\) in the \(s\)-variable of \(\widehat{\mathcal W}(kN/c,s)\). The second Poisson, with prefactor \(c/N\), puts \(+\nu/N\) in the first Fourier inversion and gives the displayed congruence. Combining them is ordinary two-dimensional Fourier inversion; it is not a replacement of the two modal tests by independent signed envelopes. The original outside \(NG/(uQ_4)\) leaves the stated \(1/d\) times \(\mathcal W\). If \(P_0=1\) the first congruence and its phase are simply trivial and the exact formula is the same.

Thus **the \(j=0\) term vanishes identically for every \(d\)-branch**, before any digit manipulations, because the smooth positive \(g\)-shell is disjoint from zero. There is no need to compensate artificial \(h_1=0\) or \(h_2=0\) at \(j=0\): the coefficient vanishes for every digit value even if such a value has been formally inserted in another order. Also \(\nu=0\) at \(j=0\) is impossible from the true unit \(x\) and \(c>1\). If one instead keeps \(k_{\rm d}=0\) as a separate earlier axis, its selector has \(\ell_{\rm d}\equiv0(P_2)\) and its own \(z\)-Poisson zero likewise vanishes by the integral of \(\widehat{\mathcal W}(0,s)\) against the zero \(g\)-coordinate. This identity is specific to literal outer Fourier inversion; a different artificially reweighted spectral/masked comparison need not have the same zero-alias statement. The actual remaining original right-unit no-axis term lies at nonzero \(j\), unestimated by this note.

[AP complete]: first-box-primal-V-same-mark-original-ap-complete.md (7eb06280)
