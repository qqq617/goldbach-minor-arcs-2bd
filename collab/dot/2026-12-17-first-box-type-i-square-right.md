# Type I initial square-divisor cut

Status: an independent **original linear sample** deletion at the start of the smooth-long \(U=Z\) Type I chart, before the short-left-strip right Gram, any Selberg expansion, and any later positive extension. It pays all actual right reduced moduli \(R\) with \(k^2\mid R\) for some integer \(k\ge A^{.0022}\). Thus on the residual, a dominant prime-power factor in the .110 comparison must in fact be prime. No estimate for the generic prime-factor sign.

At fixed true \(\rho=(g,r)\) and the earlier logarithmic \(\delta_0\), use the original reduced samples of 4c805874 §1 and eac18ca2 §2: \(r=\rho R,\ g=\rho g_1,\ c=uR,\ u-d_0=\ell\delta_0\rho g_1,\ x=A g_1\bar d_0\bmod c\) with \(R\asymp V/\rho,\ g_1\ll F/\rho\). Each such \(x\) is an actual unit. Use their fixed common smooth cap modes and original bounded outside weights; the original \((s,A\rho)=1\) stays in the coefficient, and \((s,c)=1\) is the physical unit gate of \(T(c,x)\). The cap in \(h\) has length \(H\ll V\). This is before completing or subtracting any right shifts.

For \(G=A^{.0022}\), the number of \(R\)'s in a given complete dyad satisfying the stated square condition is \(\ll (V/\rho)/G\), by summing \(\lfloor C (V/\rho)/k^2\rfloor\) over \(G\le k\le\sqrt{C V/\rho}\). This is a summation of actual divisor counts starting at integer multiples, not a translated-interval estimate with a separate \(+1\) per k. Thus the number of **original** samples in this block, fixing \(u,\ell,g_1,R\) and then \(d_0\), is \(\ll_* N^2 V/(\rho^2G)\). It is an upper bound even if original primes and gates further remove tuples.

The map of these true samples to \((c,x)\) has divisor-level multiplicity for fixed \(\rho,\delta_0\). Factor \(c\) into \(uR\) at divisor-level cost. With that factorization fixed, equality of \(x\)'s for two true samples implies
\(g_1d_0'-g_1'd_0\equiv0\bmod c\), because \(A\) and \(d_0,d_0'\) are true units. The numerator has size \(O_*(NF/\rho)\ll c\), so vanishes in the integers. Each fraction \(g_1/d_0\) is reduced since \(d_0\sim N\) is prime and \(0<g_1\ll F/\rho\). Hence \(g_1,d_0\) are recovered uniquely and then \(\ell\) from the original nonzero difference. Any allowed original factorization labels already carried by \(\ell\) have divisor-level multiplicity. No injection of artificial unit rows is needed.

Apply fourth Hölder to the **linear original summand** restricted to these labels (at fixed modes) and enlarge only its positive fourth. #573 (1) for arbitrary integer denominators on complete unit classes with modulus size \(NV/\rho\) gives total fourth
\[
         \ll_* ((NV/\rho)^2+V^3H)(VH)^2.
\]
The left Hölder factor uses the actual reduced count to power \(3/4\). With \(\mathcal C=NV\), the resulting fourth power of the relative **linear** contribution is
\[
 \left(\frac{|\mathcal R_\rho^{\rm sq}|}{\mathcal C^2}\right)^4
 \ll_* \frac{H^2}{V\rho^8G^3}
                    +\frac{H^3}{N^2\rho^6G^3}.
\]
The \(G^3\) factor comes exactly once from Hölder's sample factor. The exact enclosing corners give linear exponents \(-.00031625\) and \(-.03208625\) after the fourth root and before the \(\rho^{-2},\rho^{-3/2}\) factors. Both \(\rho\) sums and the logarithmic \(\delta_0\) profiles are harmless. No smallness or positivity of a later signed restriction is used.

For the remaining R, its maximal square-root divisor \(\prod_p p^{\lfloor v_p(R)/2\rfloor}\) is \(<G\). Its **squarefull part**, \(\prod_{p:\,v_p(R)\ge2} p^{v_p(R)}\), is \(<G^3=A^{.0066}\) because \(s\le3\lfloor s/2\rfloor\) for each integer \(s\ge2\), including odd exponents. The same upper bound applies to the squarefull part of any subsequent divisor \(R_0\mid R\). In particular if the later unit comparison has \(bD\rho^2<A^{.0031}\), \(R_0=R/D\) and largest prime-power factor \(Q\) with \(R_0/Q\le A^{.110}\), then \(Q\gg A^{.1862}\) from the prescribed frame, with the usual harmless logarithmic width. Therefore \(Q\) must be an actual prime. The residual R need **not** itself be squarefree. This consequence uses the initial support deletion, not a transfer of the square mask across a later signed comparison.

Finite checker `python -B collab/dot/check_first_box_type_i_square_right.py`: 170 square-count tests, 314 injective actual unit sample records, and exact linear endpoint arithmetic.
