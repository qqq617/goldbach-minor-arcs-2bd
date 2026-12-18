# The remaining small A-divisor synthetic packet by true short Voronoi dual

This complements the partial synthetic estimate in FirstBoxFactoredEllFixedIndexSyntheticPartialV2.md. It treats only its \(b=1\) unrestricted \(u=1\) **main** summand \(\lambda_f(r)\lambda_f(A|k|)\) at actual inverse Hecke divisors \(d_A\mid(A,k)\), \(d_A\le A^{.1}\). Both sign caps and their literal synthetic \(\tau_m^\pm\) normalization are unchanged. Unlike an invalid \(\sqrt{\mathcal L}\) damping argument, the true untwisted dual length is \(\mathcal L/M\), \(M=T_0/d_A\), and the nonzero dual packet is estimated. Together with the separately stated partial proof this pays the \(b=1\) one-missing synthetic leading term only. All-four-new and \(b>1\) remain open.

## 1. Exact original spectral weights and the level-\(\mathcal L\) functional equation

Work at the original primitive squarefree \(\mathcal L\asymp S^3\), with the original spectral \(\eta_\mathcal L(f)\) from the retained Fricke cusp. The actual r-branch scalar is \(-QP_*\sqrt{\mathcal L}\,r/(r+1)^2\). The genuine synthetically subtracted coefficient at sign \(\pm\) is \(\omega_m^\pm W_\pm(k/T_0)\) in this unrestricted \(u=1\) summand, where \(\omega_m^\pm=M_m^\pm/\mathcal Z_m^\pm,\ \mathcal Z_m^\pm\asymp T_0,\ T_0\asymp KS^2\). At each **fixed original m** and original digit tuple, \(B_m\neq0\) and \(q\mid B_m\). Therefore \(|M_m^\pm|\ll_*K^4\) by seeing q as a true divisor after each of the \(O(K^4)\) tuples. Summing m gives
\[
        \sum_m \frac{|M_m^\pm|^2}{T_0}\ll_* S^2K^7 .
\]
This savings is specific to the literal synthetic mass; no corresponding pointwise statement on the physical packed output is inferred.

For each fixed inverse \(d_A\), write \(j=|k|/d_A\); the actual product is \(\lambda_f(A/d_A)\lambda_f(r)\lambda_f(j)\) beside the original normalized n-coefficient and stored sign/parity. The original real separation of 295833ff, on \(|n|\asymp J,\ |k|\asymp T_0,\ r\asymp S\), gives a compact common Bessel test \(\phi\) with \(x\asymp Z_0=4\pi\sqrt{AJT_0}/(N\sqrt{S\mathcal L})\) and summable mode coefficients. The original sign bump at \(j/M\), \(M=T_0/d_A\), is now a smooth compact \(\Psi(j/M)\) multiplied by its exact logarithmic mode. In particular \(\Psi\) for each such mode is independent of r and f. The mode coefficients may be truncated beyond \(A^{\eta}\) to negligible error by their rapid envelopes and polynomial original spectral norms, for sufficiently small fixed \(\eta>0\). The actual original compact \(\phi\) is supported at \(Z_0\ll_*\!1\); by its scaled derivative bounds, Bessel integration by parts and original spectral large sieve, high real spectral heights and holomorphic weights beyond a small fixed power of A (with a larger exponent than the real-mode truncation) are negligible to arbitrary power. Use these original bounds **before** inserting any new dual estimates. Exceptional parameters are bounded by \(7/64\). The original \(\eta_\mathcal L\) is kept in this operation.

For the untwisted primitive cusp \(L(s,f)\), use its standard normalized functional equation
\[
 L(s,f)=\eta_\mathcal L(f)\epsilon_\infty(f)\,
        \mathcal L^{1/2-s}\,
        \frac{\Gamma_{\widetilde f}(1-s)}{\Gamma_f(s)}
                          L(1-s,\widetilde f).
\]
Here \(\epsilon_\infty(f)\) is the usual unit archimedean parity/weight scalar. This is the full Fricke functional equation in the trivial character unitary normalization (see e.g. [Assing–Corbett, §§4–6](https://arxiv.org/pdf/1904.02025)); at this trivial central character the normalized finite Hecke eigenvalues of the dual are the original real \(\lambda_f\). Multiplying by the original \(\eta_\mathcal L(f)\) really cancels the two Fricke signs, leaving the bounded archimedean sign; no time is spent claiming that either sign itself was one. We will use positive spectral Cauchy after this exact identity, not an untracked opposite-to-same-cusp test.

By Mellin inversion for the smooth \(\Psi\) and the entire cusp L-function, the exact resulting dual expression is
\[
  \sum_{j\ge1}\lambda_f(j)\Psi(j/M)
  =\eta_\mathcal L(f)\epsilon_\infty(f)
          \frac M{\sqrt{\mathcal L}}\sum_{j^*\ge1}
                \lambda_f(j^*) V_f(Mj^*/\mathcal L),
 \quad
 V_f(u)=\frac1{2\pi i}\int_{(2)}
       \widecheck\Psi(1-z)\frac{\Gamma_{\widetilde f}(z)}
                                   {\Gamma_f(1-z)}u^{-z}\,dz .
\]
In this expression \(\widecheck\Psi(s)=\int_0^\infty\Psi(x)x^{s-1}dx\). The initial line 2 follows by moving the original cusp Mellin integral to \(\Re s=-1\), using the exact functional equation, and expanding \(L(z,\widetilde f)\) on its absolutely convergent line \(z=1-s\). Thus no unknown Bessel composition is used. The **true** effective length is \((\mathcal L/M)A^{O(\eta)}\), by moving \(V_f\) to a sufficiently large fixed \(\Re z\) for the arbitrarily decaying tail: the mode/height truncation and Stirling bound pay only small powers of A per bounded derivative. The Mellin frequency outside a fixed larger small-power interval has arbitrary saving from the genuine \(\widecheck\Psi\) derivative bounds. Since \(d_A\le A^{.1}\), \(\mathcal L/M\ll d_A S/K\) has exponent at most .2500925. Thus even after the indicated fixed small-power effective extension \(j^*\) is **strictly below every true r**. No event is counted by treating \(\mathcal L/M\) as \(\sqrt{\mathcal L}/M\).

## 2. Mode separation at the correct length and standard fixed-index Cauchy

For each actual finite dyad \(j^*\asymp H^*\) below that truncation (with \(H^*\ge1\)), move its already-defined \(V_f\) to \(\Re z=1/2+\varepsilon_1\). The numerator gamma has no pole in this strip (also for the actual exceptional parameters \(|\Im t_f|\le7/64\)); the reciprocal denominator only introduces zeros. After writing \(j^*=H^*(j^*/H^*)\), the factor
\[
    \frac M{\sqrt{\mathcal L}}
            (M H^*/\mathcal L)^{-1/2-\varepsilon_1}
\]
is common on the mode; the remaining \((j^*/H^*)^{-1/2-\varepsilon_1-i\xi}\) is a fixed bounded coefficient, independent of the spectral f. The \(\Gamma\)-ratio is a scalar depending only on f and the chosen Mellin mode, not on n, r, \(j^*\), or the original m within this level. Stirling on this line with the actual truncated heights and Mellin frequencies gives a subpower bound for this scalar, with the usual small-\(\eta,\varepsilon_1\) choices and integrable \(\widecheck\Psi\) moments. Its dependence is allowed inside the **absolute** spectral estimates, not treated as a mode-independent geometric test. In particular the true squared coefficient size of the dual dyad is at most
\[
        \left(\frac M{\sqrt{\mathcal L}}\right)^2
        (M H^*/\mathcal L)^{-1-2\varepsilon_1}\,H^*
             \ll_* M .
\]
This is the exact norm cancellation, with no mode-dependent arithmetic tilt or hidden factor \(H^*\). The mode-phase multipliers in r,n remain bounded and separate. 

At the effective dual support \(r\nmid j^*\), so the actual remaining \(\lambda_f(r)\) merges by the genuine Hecke identity into \(\lambda_f(rj^*)\). Then join with the original n via the ordinary Hecke divisor \(D'\mid(n,j^*)\) (n is r-unit), keeping \(A/d_A\) as the fixed column. At every such \(D'\), n and \(j^*\) have their true divided lengths \(J/D'\), \(H^*/D'\) on the nonempty dyads. The output \(r(n/D')(j^*/D')\) recovers r divisor-wise and the remaining factorizations with polynomial-height divisor multiplicity. The packed physical **synthetic** coefficient square summed over \(\mathcal L\) is consequently
\[
        \ll_* \frac{J}{(D')^2}
                    \sum_m |\omega_m^\pm|^2 M
        \ll_* \frac{J}{(D')^2 d_A}\,S^2K^7 .
\]
The \(D'\)-triangle is harmonic; using the actual d-choice \(d_A\mid A\) costs divisor multiplicity. In this proof the small dual gives the actual variable aperture
\(J S (d_A S/K)A^{O(\eta)}\ll A^{.578+O(\eta)}\ll \mathcal L\).
Thus ordinary variable spectral sieve at the actual primitive level costs \(O_*(1)\). The fixed index \(A/d_A\) is level-unit. Its exceptional weighted sieve uses **the same original** \(Z_0\) as in 295833ff; the additional gamma ratio has already been bounded on the retained heights and contributes no new \(Z_0\) dependence. In particular \((\mathcal L^2/(A/d_A))/Z_0^{-2}\gg S^2 JT_0/N^2\) with strict slack; no exceptional allowance is imported from a different dual norm.

After Cauchy over the actual \(O(S^3)\) level triples and the original prefactor, the bound relative to \(C^2(SK)^2\) is
\[
          \ll_*\frac{PS}{N^2}\sqrt J\,\frac{K^{3/2}}{S}
                      \ll A^{-.074815+\varepsilon}.
\]
The last upper exponent is \(2q_*+\sigma-1.5\). The arbitrary-decay discarded high-mode tails and genuinely effective dual tails are smaller than this. Together with the nonempty IE, large inverse d, and r-defect estimates in the separate partial note, this gives the original **entire synthetic \(b=1\) one-missing leading** bound, but no wider theorem.

[Exact scale bounds and dual normalization checker](check_first_box_ell_fixed_index_synthetic_v2.js).
