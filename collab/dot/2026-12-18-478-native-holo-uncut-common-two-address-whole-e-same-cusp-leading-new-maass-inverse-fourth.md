# #478 clean same-cusp literal weight-two leading: inverse-P fourth moment on the second L-new Maaß spectrum

Use exactly the clean natural transported dyads and original spectral restorations of the [same-cusp holomorphic switch](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-high-x.md), and the literal re-Petersson \(x/2\) piece and **second** same-sign Kuznetsov of the [deep leading note](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-deep-leading.md). In particular clean actual \(e=d=\delta=b=1\), physical \(d_{\rm phys}=E=1\), unit physical \(b\), trivial original/terminal/no auxiliary, four distinct true primes, original same-sign holomorphic weight two, and the natural dual \(N\asymp L/G\) are fixed. Keep the full original transported leading geometric dyad, including its actual unit-axis restorations, until the second spectral expansion. The \(L\)-new selection below is a selection of the **second** Maaß spectrum (not of original forms, not a geometric submask, and not a selection by a Fourier index). This note pays that exact second-spectrum component for \(X\le A^{-.083000}\), or \(X\le A^{-.075000}\) if nonexceptional. Second-spectrum old, Eisenstein and holomorphic terms are not included in this statement.

Set \(D=rt_1,P=st_2,L=DP,B=t_1t_2,C_0=rs\), \(T\asymp S^3\), \(J_0^2\asymp AG/S\), and \(\theta=7/64\). Write \(\sigma_0\) for the unchanged sign of the transported \(\nu'\) phase (and conjugate the whole column if that spectral position is conjugate-first). The k coefficient in the actual \(n'\)-column is
\[
 \alpha_{n'}^+=G^{-1}\sum_{k\ne0}w(k/G)e_P(\sigma_0 k\bar D\, n'),
\]
with \((k,P)=1\) at the true short k cap. There are no \(n'\)-unit masks. The normalized compact test from the deep leading note is \((Xz/2)\eta(\sqrt{vw}/z)F^\vee(v,w)\), \(v=n'/N,\ w=\Theta/T\). Separate both normalized positive variables on this whole compact box before any second spectral split. For each mode this gives a smooth compact \(f(v)\), a smooth multiplier on the original \(\Theta\) column, and a scalar test on the actual spectrum. The scalar Maaß transform is
\[
  O_B\big(X(1+|t|)^{-B}(1+|\log X|)\big)\quad(t\in\mathbb R),
  \qquad
  O\big(X^{1-2\tau}(1+|\log X|)\big)\quad(t=i\tau,\ 0<\tau\le\theta).
\]
These are the already verified transforms of that exact second test. All fixed-order derivatives in the normalized variables have summable exterior separation costs. The \(\Theta\) coefficients have counting norm \(\ll_*S\), by \(\Theta=B h+C_0\ell\) and the injective short h readback, including the prior restored axes. The initial holomorphic Voronoi was of size \(G/S\); keep its full smooth real transform in \(f\) and the original outside factor \(S/J_0\).

## 1. Exact cuspidal inverse-P transport, both signs

Let \(f_j\) be a weight-zero Maaß cusp form at the actual level \(L\) and trivial nebentypus, with \(L\)-new Hecke normalization as used below. Use Fourier convention
\[
 f_j(x+iy)=\sqrt y\sum_{n\ne0}\rho_j(n)K_{it_j}(2\pi|n|y)e(nx).
\]
For the additive numerator \(a_0=\sigma_0 k\bar D\bmod P\) choose \(d_0\equiv(Da_0)^{-1}\pmod P\), \(b_0=(Da_0d_0-1)/P\). The determinant-one matrix
\[
 W=\frac1{\sqrt D}\begin{pmatrix}D a_0&b_0\\DP&Dd_0\end{pmatrix}
\]
represents the same exact-divisor \(W_D\) modulo left \(\Gamma_0(L)\) for every \(a_0\). Indeed for two such matrices \(W,W'\), \(WW'^{-1}\) is integral and has lower-left entry divisible by \(DP\). Put \(C_*=P\sqrt D\). Directly
\[
 W^{-1}(a_0/P+iy)=-d_0/P+i/(C_*^2 y),\qquad
 \partial_x W^{-1}(a_0/P+iy)=-1/(C_*^2 y^2).
\]
In particular \(d_0\equiv\sigma_0\bar k\pmod P\), at both primes, with no \(n'\) restrictions. The exact Voronoi formula is
\[
 \sum_{n'\ge1}\rho_j(n')e_P(a_0 n')F(n')
 =\frac1{C_*}\sum_{\epsilon=\pm}\sum_{m\ge1}
        \rho_{j,W_D}(\epsilon m)e_P(-\epsilon d_0m)
        \int_0^\infty F(x)\mathcal J^\epsilon_{t_j}(4\pi\sqrt{mx}/C_*)\,dx ,
 \tag{1}
\]
where \(\mathcal J^+_t(z)=\pi i(J_{2it}(z)-J_{-2it}(z))/\sinh(\pi t)\) and \(\mathcal J^-_t(z)=4\cosh(\pi t)K_{2it}(z)\). This is the exact-divisor specialization of the [classical Maaß switch, Assing--Blomer--Li Lemma 7.4](https://arxiv.org/pdf/2005.13915#page=25); here it follows directly from the displayed modular transformation. In particular the minus sign is in the **Fourier coefficient at negative m**, not a replacement of the plus twist by its own conjugate with the same coefficient. For a conjugate-first column apply (1) before conjugating, so both output Fourier coefficient and phase are conjugated. A simultaneously negative original real arm was already reflected as in the deep leading note.

For completeness the two modular Mellin identities fix the signs and normalization without a local newvector or an \(n'\)-unit hypothesis. Write \(D_\pm(s;a)=\sum_{n\ge1}\rho(\pm n)e_P(\pm an)n^{-s}\) and \(\gamma(s)=\pi^{-s}\Gamma((s+it)/2)\Gamma((s-it)/2)/4\). The vertical integrals of \(f_j\) and of \(y\partial_x f_j/(2\pi i)\) against \(y^{s-1/2}dy/y\) give \(\gamma(s)(D_++D_-)\) and \(\gamma(s+1)(D_+-D_-)\). On transforming to \(W_D\), both get the common \(C_*^{1-2s}\); the second changes sign because \(y\partial_x W^{-1}=-1/(C_*^2 y)\), and the shifted Mellin factors are \(\gamma(1-s)\) and \(\gamma(2-s)\). Half the difference and half the sum of the two resulting gamma ratios are the Mellin transforms in \(z^2\) of the displayed \(\mathcal J^+,\mathcal J^-\), respectively, by reflection and duplication. More explicitly \(\int_0^\infty \mathcal J^\pm_t(4\pi\sqrt y)y^{w-1}dy\) equals \(2(2\pi)^{-2w}\Gamma(w+it)\Gamma(w-it)\) times \(\cos(\pi w)\) or \(\cosh(\pi t)\), with analytic continuation after smoothing. Both vertical integrals have rapid cusp decay at their two ends, so there is no polar term. At \(t=0\) the first kernel is \(-2\pi Y_0\) and the second \(4K_0\); equivalently the Mellin expressions are regular there. These formulas are valid at \(t=i\tau\) as well.

On \(F(x)=f(x/N)\), put \(V_1=C_*^2/N\asymp GP\asymp GS^2\). The newly switched column has factor \(N/C_*\asymp S/G\). This cancels the original, already retained \(G/S\) to within fixed dyadic factors. The outside factor is \(S/J_0\), **not** \(G/J_0\) times a second uncompensated normalizer. At full \(L\)-new the actual \(W_D\) coefficient equals its \(\infty\) coefficient times one unitary Atkin--Lehner sign, independent of k and m. Negative coefficient signs are the Maaß parity signs. They can be kept in the scalar spectral mode in each of the two genuine (1) arms. The new arithmetic coefficient is exactly
\[
 a_m=G^{-1}\sum_{k\ne0}w(k/G)e_P(-\epsilon\sigma_0\bar k m),
 \tag{2}
\]
and is not an arbitrary sequence or a function of the second Hecke divisor.

## 2. True short inverse dyads; common modes

For \(m\asymp M\) with \(M\ge1\) put \(\lambda=M/V_1\). Before forming spectral norms, separate the normalized smooth \(m/M\) dependence of the whole new Hankel transform. On each compact dyad, the Mellin formula in §1, multiplied by the rapidly decaying Mellin transform of \(f\), gives (after any fixed number of logarithmic derivatives) \(O_*(1)\) for \(M\le V_1A^\varepsilon\) in the regular part, and \(O_*(\max(1,\lambda^{-\theta}))\) in the exceptional part. Indeed use lines \(\Re w=\varepsilon\) and \(\Re w=\theta+\varepsilon\), respectively; Stirling bounds the remaining gamma factors by a fixed polynomial in \(1+|t|+|\Im w|\). For the exceptional line the distance from the first pole is positive and fixed. For large \(M/V_1\), lines \(\Re w\) arbitrarily far to the right give arbitrarily fast power decay, with a fixed polynomial in height absorbed by the outer \(K^{-B}\) on the actual second spectral dyads \(K=1+|t|\). One may discard \(|t|>A^\varepsilon\) by the original separated transform decay first, then discard \(M>V_1A^{O(\varepsilon)}\) using a larger fixed Mellin order. The compact Fourier series in \(m/M\) thus has a summable mode supremum after these stated factors, and every coefficient sequence in the following norms is independent of the form. \(m=0\) is not present in (1).

Since \(\bar k\bmod P\) are distinct on the retained true nonzero signed support (truncate the original Schwartz tail at a subpower allowance), complete P-period Parseval and the pointwise bound \(|a_m|\ll_*\!1\) give
\[
 \|a_{m\asymp M}\|_2
 \ll_*\min\!\left(\sqrt M,\sqrt{(1+M/P)P/G}\right).
 \tag{3}
\]
The same upper bound holds after multiplication by any unit-size separated mode. For \(M\le P/G\) the product of \(\lambda^{-\theta}\) and (3) increases as \(M^{1/2-\theta}\); at the endpoint it is \(O_*(S G^{2\theta-1/2})\). For \(P/G\le M\le P\) use \(\sqrt{P/G}\), and the product decreases. For \(P\le M\le V_1\) use \(\sqrt{M/G}\), and it increases to \(O_*(S)\). Thus the actual small exceptional inverse dyads, including \(M\) comparable to 1 or empty, all satisfy the same uniform \(O_*(S)\) bound after the explicit Hankel factor. Upper subpower allowances and the real-mode dyadic sums are harmless. Also \(1+M^2/L\ll_*G^2\), since \(M\ll_*GP\) and \(D\asymp P\). No \(n'\)-unit deletion or \(m\)-unit assumption has occurred.

## 3. True Hecke fourth norm and the weighted fixed-index quarter power

Work in the orthonormal second-spectrum \(L\)-new block with
\[
 d\omega_j=|\rho_j(1)|^2/\cosh(\pi t_j),\quad
 B_j=\sum_{m\asymp M} a_m^{\,\mathrm{mode}}\lambda_j(m),\quad
 C_j=\sum_{n}b_{a n}^{\,\mathrm{mode}}\lambda_j(n).
\]
Here \(a\mid A\) is from the genuine inverse Hecke expansion of the other column \(A\Theta\), \(n=\Theta/a\). This expansion retains the factor \(\lambda_j(A/a)\); the outside scalar and both Fourier coefficients remain exactly as in the trace. \(\rho_{j,W_D}(\epsilon m)=\rho_j(1)\epsilon_j(D)\epsilon_j^{\,1_{\epsilon=-}}\lambda_j(m)\) in (1), with signs kept outside \(B_j\); the other column has its own \(\rho_j(1)\). Thus there is only one \(d\omega_j\), and no division by an unknown first coefficient. On exceptional forms \(\cosh(\pi t_j)\asymp1\). The exact unramified inverse Hecke expansion at A uses \((A,L)=1\) but does not remove any level-prime factors of \(\Theta\).

For a short coefficient sequence \(\alpha\) on this dyad, use
\[
 \lambda_j(m_1)\lambda_j(m_2)
 =\sum_{\substack{d\mid(m_1,m_2)\\(d,L)=1}}
       \lambda_j(m_1m_2/d^2).
 \tag{4}
\]
At the squarefree ramified primes, newness and trivial character give \(\lambda_j(p^r)=\lambda_j(p)^r\), so there is exactly the displayed prime-to-L divisor restriction, not a missing factor or a unit-index restriction. For each fixed d the multiplicative convolution of \((\alpha_{d v})_v\) with itself has squared norm \(O_*(\|\alpha_{d\cdot}\|_2^4)\) by divisor multiplicity and length \(O((M/d)^2)\). Apply the ordinary nonnegative spectral square bound of [Pascadi Lemma H, including the unweighted exception](https://arxiv.org/html/2404.04239#S3.SS4.ThmlemmaH) to this single d, separately by height/dyad. Use the triangle inequality in the positive spectral square norm over d, then \(\sum_d\|\alpha_{d\cdot}\|_2^2\ll_*\|\alpha\|_2^2\); one must not count all d at a fixed product as divisor-many. After the harmless height powers,
\[
 \left(\sum_{j}d\omega_j |B_j|^4\right)^{1/4}
 \ll_*(1+M^2/L)^{1/4}\|\alpha\|_2 \ll_* \sqrt G\,\|\alpha\|_2 .
 \tag{5}
\]
The separate \(C_j\) second norm is \(\ll_* S\), since its physical support length is \(T/a\ll_* L\) and its counting norm \(\ll_*S\). Standard \(\infty\) scaling gives \(\mu(\infty)=1/L\). Positive norms here can use the full spectral sieve while the **linear** spectral piece under study remains the exact \(L\)-new projection.

Put \(M_A=A/a\), with \((M_A,L)=1\). [Pascadi Lemma G, (3.28)](https://arxiv.org/html/2404.04239#S3.SS4.ThmlemmaG) at the actual level \(L\) and standard \(\infty\) gives, for \(1\le Y_A\ll L^2/A\),
\[
 \sum_{t_j=i\tau}d\omega_j |\lambda_j(M_A)|^2Y_A^{2\tau}
 \ll_*(1+\sqrt{M_A}/L)\ll_*\!1 .
 \tag{6}
\]
Use \(\rho_j(M_A)=\rho_j(1)\lambda_j(M_A)\). This is **one fixed index**; no length \(M_A\) spectral sieve is being used. The real-height analogue without \(Y_A\) has the ordinary subpower or height-polynomial growth. We may use a sufficiently small fixed multiple of \(L^2/A\) since \(8\log_A S-1>0\).

For real \(t_j\), \(Y_A=1\). For exceptional terms take \(Y_A=\min(X^{-4},c L^2/A)\). Their original \(X^{1-2\tau}\) is bounded by
\[
 X Y_A^{\tau/2}\max(1,X^{-4}/(c L^2/A))^{\theta/2}.
\]
After this scalar bound, exact Cauchy separates \(C_j\) from the weighted first-column square. With one factor \(|\lambda_j(M_A)|\ll_*A^\theta\) bounded pointwise inside that square, its square root is bounded by
\[
 \begin{aligned}
 \left(\sum_j d\omega_j |\lambda_j(M_A)|^2 |B_j|^2 Y_A^\tau\right)^{1/2}
 &\ll_* A^{\theta/2}
 \left(\sum_j d\omega_j|\lambda_j(M_A)|^2Y_A^{2\tau}\right)^{1/4}
 \left(\sum_j d\omega_j|B_j|^4\right)^{1/4}.
 \end{aligned}
 \tag{7}
\]
The \(Y_A^{2\tau}\) is used only in the true fixed-index brace (6); the actual product-column fourth moment is unweighted. Apply (3)--(5), including the real/exceptional inverse kernel cost from §2. Multiplying the original outer \(S/J_0\) after the inverse-factor cancellation, the actual relative bound on the geometric leading dyad's \(L\)-new second Maaß part is
\[
 \frac{S^3}{J_0} A^{\theta/2}\sqrt G \,X
 \begin{cases}
  1,&t_j\in\mathbb R,\\
  \max(1,X^{-4}/(c L^2/A))^{\theta/2},&t_j=i\tau .
 \end{cases}
 \tag{8}
\]
Scalar conjugations and the AL/parity signs have modulus one and are kept before (7). The divisor count in the genuine inverse A expansion and the fixed-order separation/switched tails cost only the chosen subpower allowances.

## 4. Exact scopes and corners

The frozen clean corners are \(10^6\log_A S\in[147645,147655]\) and \(10^6\log_A G\in[27200,28250]\). In units \(1/(256\cdot10^6)\), the worst **native** margin (one half of the relative exponent plus .001492) is \(-68608\) at the real-spectrum cutoff \(X=A^{-.075000}\), and \(-37288\) for the exceptional component at \(X=A^{-.083000}\). In the latter calculation the weighted fixed-index brace saturates and the true remaining power is \(X^{1-2\theta}\), so smaller X only helps. Exact corners on both sides of the saturation line are included in the checker. Fixed and subpower cutoff/derivative losses are chosen strictly below these margins. Arbitrarily deep polynomial tails are already paid in the original leading comparison.

This improves the true **full L-new Maaß contribution of the second trace** on the literal restored clean weight-two leading branch; it neither asserts holomorphic projection of a truncated geometry nor bounds original transition X. The comparison is disjoint at the actual second spectral level; old/Eisenstein/second holomorphic require their own estimates, and the \(L\)-new real branch \(X>A^{-.075000}\) and exceptional branch \(X>A^{-.083000}\) are not furnished by (8).

[Exact inverse arithmetic and exponent checker](check_478_uncut_common_two_address_whole_e_same_cusp_leading_new_maass_inverse_fourth.py).
