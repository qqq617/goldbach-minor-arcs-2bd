# Synthetic Fricke column at b=1: nonempty exclusions, large A divisors, and the true r-defect

This is the **partial, independently estimated** synthetic contribution in the actual \(a_0=1,b=1\) one-missing leading term. It pays the nonempty k-unit inclusion-exclusion terms, the unrestricted main with inverse A divisor \(d_A>A^{.1}\), and the entire genuine r-divisible defect. The unrestricted main with \(d_A\le A^{.1}\) is **not** estimated in this note; its true short-dual argument is separate. No untwisted smooth sum is assumed negligible at length merely exceeding \(\sqrt{\mathcal L}\). The unmodified physical part is already separately proved in 6734913f. No whole original sampled comparison or \(b>1\)/all-four-new statement is made.

At fixed actual missing prime r, \(\mathcal L\asymp S^3,\ m=r\mathcal L\), the original synthetic weights in each sign are
\[
   M_m^\pm\tau_m^\pm(k)
      =\omega_m^\pm W_\pm(k/T_0)1_{(k,m)=1},\qquad
   \omega_m^\pm=M_m^\pm/\mathcal Z_m^\pm,\qquad
   T_0\asymp KS^2,\quad \mathcal Z_m^\pm\asymp T_0.
\]
The original \(\tau\) normalization is that of the smooth-Fricke comparison; \(W_\pm\) is the actual smooth signed cap away from zero. For one ordered level m, first fix its four actual digit values. The integer \(B_m\) is nonzero by the true right-unit digits; q is an actual divisor \(q\mid B_m\), with only a subpower number of choices. Sum the \(O(K^4)\) digit choices and only lower the count for either sign. Thus, **pointwise** in m, \(|M_m^\pm|\ll_* K^4\) and 
\[
     \sum_m |M_m^\pm|^2/T_0\ll_* S^2K^7 .
\]
The basic positive energy bound \(|M_m^\pm|^2\ll T_0 E_m^\pm,\ \sum_m E_m^\pm\ll_* S^4K^4\) also holds. These are two actual bounds, not a coefficient normalization substituted into an unrelated spectral problem.

On the original true r-unit k support merge the exact leading \(\lambda_f(r)\rho_{f,0}(Ak)=\rho_{f,0}(rAk)\) before opening the k-unit gate. Retain the true remaining Fricke sign \(\eta_\mathcal L(f)\); it may be bounded by one only when we use positive Cauchy below. The original real prefactor is \(-QP_*\sqrt{\mathcal L}\,r/(r+1)^2\), \(Q\asymp S\). The arch is exactly the original \(\phi\) after real separation as in 295833ff, with \(x\asymp Z_0,\ Z_0=4\pi\sqrt{AJT_0}/(N\sqrt{S\mathcal L})\), and genuine nonzero \(|n|\asymp J\lesssim_*F\). Keep both original signs, their parity/Bessel cases and the normalized Hecke coefficients of both holomorphic and Maaß. Expand \(1_{(k,m)=1}\) by \(\sum_{u\mid m,u\mid k}\mu(u)\) only now. Artificial k divisibility in the summands leaves the index \(rAk\) in place.

**Nonempty k-unit exclusions.** Fix the actual subset \(u>1\) of the four right roles, so \(u\gg S\). Use the exact join and inverse at the original primitive \(\mathcal L\) as in 8df79471, \(n=a_nD_X n',\ k=D_Xv_k k',\ R=r k',\ A'\mid A\). The join-divisors are units at all right primes since n is below them, and \(v_k\) is A-supported. Thus \(u\mid k'\) precisely. At each fixed r the squared right coefficient is \(\ll_* E_m^\pm/(D_X v_k u)\) by the actual smooth divided progression; if it is nonempty the constant endpoint is included in the normalized \(1/(D_X v_k u)\). This bound also holds for \(r\mid u\), without using the original r-unit k after opening the mask. Recover r divisor-wise from R before packing, and sum \(D_X\) with its true \(\sqrt{J/D_X}\) and right \(D_X^{-1/2}\). The variable may be a nonunit at the level; the ordinary variable spectral sieve allows this. Fixed \(A'\mid A\) is level-unit, variable length \(\ll JST_0\). Use the original fixed-index exceptional allowance, as in 295833ff:
\[
     Z_0^{-2}\ll N^2S^4/(AJT_0),\qquad
   (\mathcal L^2/A')/Z_0^{-2}\gg S^2 JT_0/N^2
                                          \gg A^{.019+o(1)}.
\]
The original transform is the same, regardless of the new restricted coefficient. The bound relative to \(C^2(SK)^2\) is \(\ll_* (PS/N^2)\sqrt{J/S}(1+JT_0/S^2)^{1/2}\), worst \(-.063540\).

**Unrestricted main, large inverse A divisors.** At \(u=1\) use the exact unramified relation
\[
       \lambda_f(rA|k|)
         =\lambda_f(r)\lambda_f(A|k|)
                               -1_{r\mid k}\lambda_f(A|k|/r).
\]
In the first summand use the inverse at A
\(\lambda_f(A|k|)=\sum_{d_A\mid(A,k)}\mu(d_A)\lambda_f(A/d_A)\lambda_f(|k|/d_A)\).
Fix \(d_A>A^{.1}\), \(j=|k|/d_A\), and split \(\lambda_f(r)\lambda_f(j)=\lambda_f(rj)+1_{r\mid j}\lambda_f(j/r)\) exactly. In the first term r is recoverable from rj after short n-joining, even when \(r\mid j\). At a fixed true join divisor \(D'\mid(n,j)\), the packed coefficient squared is \(\ll_* J E_\mathcal L^\pm/(d_A(D')^2)\) by n support and the exact \(D'\mid j\) sign cap. In the second put \(j=r j'\); here there is no r recovery, so Cauchy over at most \(O(S)\) genuine r's, exactly compensated in-square by the extra \(1/r\) from the true r-divisible normalized sign cap. It gives the same squared coefficient bound on \(D'\mid(n,j')\). \(D'\) triangle is harmonic, and the variable lengths are respectively \(JST_0/d_A\) and \(JT_0/(d_A S)\). The fixed index \(A/d_A\) and original exceptional allowance are exactly those of the parent. Thus the relative powers of these two terms are bounded by \(-.0134475,-.0535825\), from
\[
       \frac{PS}{N^2}\sqrt{J/d_A}
              \left(1+\frac{JT_0}{d_A S^2}\right)^{1/2},
       \qquad
       \frac{PS}{N^2}\sqrt{J/d_A}.
\]
This argument does not replace \(j/r\) by an r-recoverable variable.

**Whole true r-divisible defect by a positive bound, with no old restoration.** The second summand of the initial \(u=1\) split is exactly \(-1_{r\mid k}\lambda_f(A|k|/r)\). It is at the **original primitive** level throughout this bound, with the original spectral \(\eta_\mathcal L(f)\) and original \(\phi\); no altered old-space/cusp projection is used. Put \(k=r\ell\) with the stored sign. Perform the same exact join of n with \(A\ell\) and inverse Hecke division at the genuine fixed A. Thus \(n=a_nD_X n'\), \(k=r (D_Xv_k) j'\), \(A'=A/(D_Av_n v_k)\), \(y=n'j'\), and the actual cap is \(W_\pm(r D_X v_k j'/T_0)\); original n-allocation is retained. The real separation on original \(x,Z_0,n,k,r\), then on \(D_X/D\) if desired, yields common smooth bounded modes for these coefficients before positive Cauchy. The **right r factor is still present in the physical cap length**, even though it is not in y. Therefore at each fixed r and \(a=D_Xv_k\) the right coefficient square is \(\ll_*|\omega_m^\pm|^2 T_0/(r a)\) (nonempty compact sign progression, no fake right units). Pool r by Cauchy with \(O(S)\) labels. Squared norms summed over the actual \(\mathcal L\) give
\[
    \sum_\mathcal L\|g_{\mathcal L,a}\|_2^2
     \ll_* \frac1a \sum_m |M_m^\pm|^2/T_0
     \ll_* \frac{S^2K^7}{a}.
\]
The product convolution \(y=n'j'\) costs only divisor multiplicity, and n support contributes \(J/(a_n D_X)\). Hence the genuine \(D_X\)-sum is harmonic after taking square roots; no r divisor recovery has been used. The variable aperture is \(\ll J T_0/(S a_n a D_X)\le JKS\ll S^3\). The fixed coefficient \(A'\) is still a unit at the level and \(\le A\). The exceptional norm uses the **same original** \(Z_0^{-2}\) and the same fixed-index aperture from the displayed ratio, not a new Bessel allowance computed from \(JKS\). Use ordinary sieve for the shorter variable aperture, whether or not y remains \(\mathcal L\)-unit. Thus the relative bound is
\[
      \ll_* \frac{PS}{N^2}\sqrt J \,\frac{K^{3/2}}{S}
              \le A^{-.074815+\varepsilon}
\]
(the exponent is at most \(2q_*+\sigma-1.5\)). There is no claim of a signed same-cusp reconstruction, and therefore no old lifted-y correction to restore in this proof.

The above exact disjoint algebraic subdivisions estimate all the stated partial synthetic terms. The \(u=1\) main at \(d_A\le A^{.1}\) requires its own true untwisted dual calculation; its original k-length is not a valid cusp-neglect threshold. All other original spectral and b cases remain separate.

[Small scale and normalized corner checker](check_first_box_ell_fixed_index_synthetic_v2.js).
