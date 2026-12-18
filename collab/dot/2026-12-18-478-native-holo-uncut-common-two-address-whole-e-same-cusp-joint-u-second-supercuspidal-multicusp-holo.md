# #478 supercuspidal middle cusps: genuine common-k holomorphic norm

Keep the entire exact [supercuspidal middle-cusp comparison](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-supercuspidal-middle.md), its nonzero original p-unit aliases and all original gates, with \(p=s\), actual \(I=1,r\), and each fixed original \(a\mid k\) in its own space. Here \(0<|k|\le K_k\ll_*G\) is an optional **original k window** (not a new frequency restriction). We prove a joint holomorphic right norm for the actual different middle cusps at this same level. Maaß is not asserted; this is not an orthogonality statement across any varying level.

## 1. True common modes at fixed a

Use the signs fixed as in the middle-cusp identity and the compact real Fourier/Mellin separation of the [literal common-k derivation](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-common-k.md), §1 through the actual smooth separation. Its real argument applies separately at each fixed a: the Möbius condition changes only the integer lower modulus \(a\mid n_0\) and the external finite gate \(a\mid k\), not the uncut real \(n_1=N_0/t_2+k U_0 w\) and \(J=t_2U_0w\) windows. The original \(1/k\) Fourier center has canceled exactly and the remaining phase \(e(-\nu U_0w/(IQ))\) contains no k. In every fixed separated real mode the coefficients on the left are independent of k, including the exact inverse-Hecke \(a_0\mid(A,\xi)\). The test is still the original one with its own compact normalized argument, its k-independent spectral transform and its original X/second \(Z\) factors. The k selection is an integer mask on the original sum after retaining the smooth mode coefficients, not a nonsmooth differentiation through that test. The true compact mode constants and all their fixed derivative losses are summable just as in the parent. We do not borrow the original a=1 character/length estimate at a>1; the positive norm below is derived at each actual N.

Put \(R_0=r t_2 I,\ M=t_1 a,\ N=p^2 R_0 M,\ q_0=R_0 M\) (here \(q_0\) is only an auxiliary integer, not the trivial character conductor). \(Q_0=N/p=pq_0\). As in the middle-cusp identity write
\[
 \sigma_k=\sigma_0 L_k^{-1},\quad \sigma_0={\cal R}^{(0)}/\sqrt{R_0},
 \quad D_p=\operatorname{diag}(p,1),\quad L_k=D_p^{-1}U_kD_p ,
 \quad U_k\equiv w n(c_k)\pmod p,\quad U_k\equiv1\pmod{q_0},
\]
where \(c_k=\eta\operatorname{sgn}(\xi) k t_2 I\) is the exact p-unit middle-cusp mark. \(\sigma_0\) is the exact-divisor \(R_0\) normalizer, so this relation belongs to the same level \(\Gamma_0(N)\); each \(\sigma_k\) has the same true \(\mu=p/N\), unit scaled width and trivial multiplier. In particular the original away-p phases from the three r options remain in the right coefficients. With \(N_a=\#\{k\text{ actually present with }a\mid k\}\), the desired positivity is the holomorphic harmonic square of
\[
                 \sum_{k}\sum_{\nu}\beta_{k,\nu}\,
                        \sqrt{\nu}\rho_{f,\mathfrak a(k)}(\nu),
            \qquad \nu\asymp V,\quad p\nmid\nu,\quad
                       |\beta_{k,\nu}|\ll_*1.
\tag{1}
\]
Use the same positive index sign for holomorphic; the original opposite-sign trace is absent. All exterior \(k,\nu\) complex phases remain in (1). Only after forming its positive square enlarge the common compatible supercuspidal family to the full trivial-character holomorphic spectrum at this same N.

## 2. Exact diagonal and prime-power right Gram

Conjugating \(\Gamma_0(N)\) by \(D_p\) makes \(\Gamma'\) the integral determinant-one group with upper-right divisible p and lower-left divisible \(p q_0\). Thus
\[
  D_p(\sigma_k^{-1}\Gamma_0(N)\sigma_{k'})D_p^{-1}
      = U_k \Gamma' U_{k'}^{-1}.
\]
The right side consists precisely of integral determinant-one matrices which, away p, satisfy lower-left \(0\bmod q_0\), and modulo p have form
\[
    w n(c_k)\begin{pmatrix}t&0\\0&t^{-1}\end{pmatrix}
            n(-c_{k'})w^{-1}
        = \begin{pmatrix}t^{-1}&0\\ c_{k'}t-c_k t^{-1}&t\end{pmatrix},
       \qquad t\in\mathbb F_p^\times.
\tag{2}
\]
There is no stronger p-power condition in \(\Gamma'\); CRT at the true \(q_0\) keeps every a-power. Thus a matrix in the original normalized mixed double coset is integral, with modulus \(C_*=p d>0,\ q_0\mid d\). For such a modulus the literal Kloosterman factor in the Petersson formula (the same normalization as [Drappeau (4.26)](https://arxiv.org/pdf/1504.05549#page=14), with the Poincaré series based at one cusp and its Fourier coefficient taken at the other) is
\[
 \sum_{u\bmod C_*}^{*}
     1_{\,d\equiv c_{k'}u-c_k\bar u\ (p)}
                e_{C_*}(m\bar u+n u).
\tag{3}
\]
Indeed integrality and determinant one impose \(A\equiv\bar u,\ D\equiv u\bmod C_*\), the upper-right is then \((AD-1)/C_*\), and (2) is exactly the remaining membership check. Left/right original scaled parabolic translations change A or D by \(C_*\) as usual, so the unit u has one double-coset representative with no missing factor p. Depending on which column is conjugated the Petersson expansion may conjugate (3) or exchange the entries and the two cusps; the bounds use each corresponding unsigned norm, not any change of weight or index.

For \(C_*=0\), these matrices are upper triangular integral with determinant one, \(A=D=\pm1\). Then (2) requires \(c_k=c_{k'}\), equivalent to \(k=k'\) since the true signed aperture \(O_*(G)\) is shorter than p and the multiplier t2 I is a p-unit. For \(k=k'\) the same scaling representative is used twice, so the diagonal is exactly \(m=n\), with standard multiplicity one and no translation phase. Consequently the complete diagonal of the positive right norm contributes precisely the same-measure scalar times \(\sum_{k,\nu}|\beta_{k,\nu}|^2=O_*(N_a V)\).

For \(e=v_p(C_*)\ge1\), the local selection is the p-unit quadratic \(c_{k'}u^2-d u-c_k=0\bmod p\), so at most two roots. If \(e=1\) the entire local sum has size at most two. If \(e\ge2\), for each root introduce its normalized additive detector \(p^{-1}\sum_{j\bmod p} e_p(j(u-u_0))\). The p-adic Kloosterman at modulus \(p^e\) has its actual linear unit argument shifted by \(j p^{e-1}\); both indices m,n in (1) are p-units, and all these shifts preserve that fact. Thus Weil gives size \(O(p^{e/2})\), not an extra factor p, including repeated quadratic roots (each residue counted once). The away-p factor is the ordinary CRT-rescaled Kloosterman and has bound \(O_*(C_{\rm away}^{1/2}(m,n,C_{\rm away})^{1/2})\), \(C_{\rm away}=C_*/p^e\). This proves the uniform bound \(O_*(C_*^{1/2}(m,n,C_*)^{1/2})\) for (3); no independent enlargement of either determinant condition was used.

## 3. Positive spectral sum and the physical gains

Use Petersson in the standard normalized coefficients \(\sqrt n\,\rho_{f,\mathfrak a}(n)\), harmonic \(\Gamma(\ell-1)\) at fixed even holomorphic weight \(\ell\ge2\). The weight-\(\ell\) Bessel at any modulus in (3) satisfies \(|J_{\ell-1}(4\pi\sqrt{mn}/C_*)|\ll V/C_*\), uniformly (these arguments are polynomially small). Thus the bound includes the actual weight 2, not a faster Bessel artificially substituted there. If the harmonic convention uses \(\Gamma(\ell)\) rather than \(\Gamma(\ell-1)\), the difference is \(\ell-1\) and the original rapidly decreasing weight summation pays it. Use the elementary uniform positive gcd average
\(\sum_{m,n\ll V}(m,n,C_*)^{1/2}\ll_* V^2\), since for \(d\mid C_*,d\le O(V)\) there are \(\ll V/d\) actual **nonzero** multiples in each interval and \(\sum_d d^{-3/2}\) converges. Then the off-diagonal sum in (1) is at most
\[
            O_*(N_a^2 V^3 Q_0^{-3/2}),\qquad
                 \sum_{C_*\in Q_0\mathbb Z_{>0}} C_*^{-3/2+\varepsilon}
                        \ll Q_0^{-3/2+\varepsilon}.
\]
It is bounded by the size \(N_a V\) of the diagonal: if \(N_a=0\) both vanish; otherwise the ratio is \(O_*(G V^2/S^{3(4+i)/2})\), with exponent \(3g+(-2+i/2)\sigma\le-.1367175\) across both I. This proves the true joint normalized norm \(O_*(\sqrt{N_a V})\), even for an aperture shorter than p, retaining all complex phases. The common left \(O_*(S^{3/2}\sqrt K)\) norm uses the original infinity Petersson length sieve, and the one fixed unramified eigenvalue uses Deligne as in the single-k proof.

The two algebraically restored oscillators from the ψ completion are not assigned new middle cusps. At each k separately they are bounded at the true exact-divisor cusp with their factors \(1/(p-1)\) and \(\sqrt p/(p-1)\); summing them costs \(O_*(N_a\sqrt{V/p})\ll_*\sqrt{N_a V}\) since \(N_a\ll_*G\ll p\). Any model epsilon factor is a unit spectral multiplier and Gauss/additive phases stay in those true per-k coefficients. Hence the asserted signed comparison including those two subtractions uses the same joint bound. We have not mixed in another ψ family or treated a k-dependent sign as arbitrary on a positive joint norm.

Let \(g=\log_A G,\ \ell_k=\log_A K_k,\ \alpha_a=\log_A a,\ D=(7\sigma-1)/2,\ x=-\log_A\min(1,X)\), and \(\Delta=\log_A(S^3/K)+\log_A(IGS^2/V)\). At fixed a, \(N_a\le 2K_k/a\) exactly (otherwise the term is empty); replacing the earlier G count by \(\sqrt{N_a}\) gives exponent
\[
   D-g+\tfrac12(\ell_k-\alpha_a)-\Delta-2x .
\tag{4}
\]
Here the two real factors are still the single original X gain and the genuine second holomorphic Z test including weight two. For a sum over the literal family \(1\le a\le H_a\), all spectral work was done at its separate fixed a; use only the scalar estimate
\(\sum_{a\le H_{\rm eff}}\sqrt{K_k/a}\ll \sqrt{K_k H_{\rm eff}}\), \(H_{\rm eff}=\min(H_a,K_k)\), \(\mu(a)\) included by absolute value. With \(h_a=\log_A H_{\rm eff}\), this aggregate has the exponent (4) with \(-\alpha_a\) replaced by \(+h_a\). This covers the empty-family convention when \(K_k<1\). Neither statement infers \(\sqrt G\) across the full a range.

In particular:
* At literal \(a=1\), full \(K_k\ll_*G\) is paid whenever \(\Delta+2x\ge .003800\), so throughout the full natural aliases if \(x\ge.001900\) with the stipulated soft edge. This is a strict improvement of the actual compatible supercuspidal holomorphic wedge.
* At \(a=1\), \(K_k\le G A^{-.007600}\) pays the whole natural aperture at ordinary bounded X (no restriction on \(\Delta\) beyond its natural subpower seam).
* In the selected sum \(a\le H_a\), it is sufficient that \(\Delta+2x+\tfrac12(g-\ell_k-h_a)\ge.003800\). At individual fixed \(a\) replace \(-h_a\) by \(+\alpha_a\). For every listed condition the worst exponent is \(-.0006075\) before small aperture and mode losses.

This is only the genuine supercuspidal holomorphic comparison at the displayed physical choices. The larger ordinary k phase, generic varying-a and Maaß signed top are not claimed.

[Exact two-cusp CRT, diagonal, and exponent checker](check_478_uncut_common_two_address_whole_e_same_cusp_joint_u_second_supercuspidal_multicusp_holo.py).
