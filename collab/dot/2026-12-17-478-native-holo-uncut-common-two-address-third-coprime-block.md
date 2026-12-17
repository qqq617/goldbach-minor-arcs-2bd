# #478 corrected high third frequency with a genuine mixed coprime block

Work on the [actual corrected full-period third Poisson chart](2026-12-17-478-native-holo-uncut-common-two-address-third-full-period.md), with the same original weight two, unit physical b, formal physical d=E=1, trivial original Hecke divisor/no auxiliary/terminal, balanced dyads and true nonzero digit h, shifted ℓ, and ν. Keep the actual unmarked gates \(t_1,t_2\nmid\Theta^\sharp\). This note handles **\(1<u<c,\ v=c/u>1,\ (u,v)=1\)**, including repeated primes within either block. The non-coprime split of a prime power is not claimed. The result is the whole exterior spectrum of this source in the ranges below; no \((\nu,c)=1\) or \((A,k)=1\) is imposed.

## 1. The two arithmetic factors are genuinely at different sides of the cusp

Write \(D=r t_1,\ L=r s t_1t_2,\ Q=s t_2|J_1|,\ \sigma_J=\mathrm{sgn}J_1,\ C=uQ=s t_2u^2|J_2|\), where \(J_1=uJ_2\). Since \(u=(c,J_1)\) and \((u,v)=1\), \(v\) is prime to \(C\). The original \((J_1,k_0)=1\) and \((s t_2,k)=1\) also give \((k_0,C)=1\). Thus here \(k'=v k_0\) has a genuine inverse modulo C. Apply (1) of the corrected chart, restoring the restricted x class \(x\equiv a\pmod u\), then put \(x=v k_0 y\) modulo C. The class in y is \(\bar v\alpha\pmod u\). The original passing phase is equivalently
\[
        \nu\alpha^2\equiv\mathcal R\pmod u,\qquad
           \mathcal R=-\sigma_J s\ell A_e\overline{t_1},
\]
using the inverse modulo \(c\) for \(t_1\) when writing \(\mathcal R\). In all congruences we may then use its residue at u or v. The inverse coefficient becomes exactly
\[
 (v k_0)^{-1}\big(uA_0-B_0(v k_0)^{-1}a\big)
   \equiv -\sigma_J A_e\Theta^\sharp\overline{D v^2}
          -Q\ell\gamma A_e\overline{v^2k_0}\pmod C .
\]
To see this, first put the two summands over \(v^2\), then expand \(a=J_1+k_0\alpha\); its \(J_1\) term gives \(s t_2 J_1=\sigma_J Q\), and its \(\alpha\) term recombines \(uvL_\alpha+\gamma\alpha t_1t_2=1\).

The two reciprocal constants must also be retained. The product \(e_C(\bar{k'}B_0)e(-\ell\gamma A_e/(cJ_1))\) is exactly \(e_v(-\sigma_J s t_2\ell\gamma A_e\bar C)\), by \(\bar v/C+\bar C/v\equiv1/(vC)\pmod1\). Likewise the part \(e_C(-\nu \alpha\bar v)\) of \(e_C(-\nu\bar{k'}a)\), combined with \(e(\nu\alpha/(cQ))\) from the literal \(n+\alpha/c\) shift in the original smooth Fourier integral, gives \(e_v(\nu\alpha\bar C)\). The other part is \(e_{u s t_2}(-\sigma_J\nu\overline{v k_0})\). Its u component exactly cancels the local inverse correction \(e_u(-\ell\gamma A_e\overline{v^2k_0}\bar y)\): on \(y\equiv\bar v\alpha\) the correction is \(e_u(\sigma_J\nu\overline{v k_0s t_2})\) by the passing equation. Thus the remaining scalar is \(e_{s t_2}(-\sigma_J\nu\bar k)\). Real hats after the shift are independent of α, as in the [u=c branch](2026-12-17-478-native-holo-uncut-common-two-address-third-u-eq-c.md); the reciprocal phases above, not any smooth translation, are the only extra dependence.

Now sum α over its full unit classes modulo c. Its u-component is completely determined by \(y\bmod u\) and its v-component is a separately complete unit sum. With the unchanged Fourier prefactor one obtains
\[
 \frac{L_n}{Q}\, e_{s t_2}(-\sigma_J\nu\bar k)\,
 S_v(\nu\bar C,\mathcal R\bar C)
 \sum_{y\bmod C}^{*}1_{\nu y^2\equiv\mathcal R\bar v^2\ (u)}
     e_C\big(\nu y-\sigma_J A_e\Theta^\sharp\overline{Dv^2 y}\big). \tag{1}
\]
There is no multiplicity u or v beyond this explicit product. This uses the exact original unit x kernel and the compensated full-period measure; it does not independently choose its two CRT components.

Fix \(w=(\nu,u)\), require \((\mathcal R,u)=w\), and put \(u_1=u/w\). As in the u=c proof, expand the quadratic gate on the **existing** y units in characters \(\psi_u\bmod u_1\); their squared characters \(\chi_u=\psi_u^2\) multiply y and the exact coefficient mass is 1. The two sides of the coefficient are \(\psi_u(\nu/w)\) and \(\overline{\psi_u((\mathcal R/w)\bar v^2)}\), both on units after the two tests, including the \(u_1=1\) convention. Independently the exact v-sum in (1) is
\[
 \frac1{\varphi(v)}\sum_{\psi_v\bmod v}
       \tau_v(\psi_v,\nu)\tau_v(\psi_v,\mathcal R)\,\psi_v^2(C).
\]
Indeed orthogonality opens the product into the unit variables with product \(C^{-2}\pmod v\), giving the two marked terms of the same S_v. Put \(\chi_v=\psi_v^2\). These are even characters, with conductor at most the respective \(u_1,v\). No root density is factored out of the unit y sum. In particular if either squared character has conductor 1, that multiplier is simply absent on its own side; if (u_1=1), the whole u-root projection is the trivial one after its exact gcd gates. The v-Gauss factors always use the original v modulus, including imprimitive or principal ψ_v, and do not disappear merely because χ_v is principal. The ψ_u and ψ_v coefficients are products of separate weights of the same ν and the same packed Θ, not of independently resampled labels. Their masks use only fixed w and the original two indices; hence the coefficient-mass arguments apply in the exact product despite both columns being shared.

## 2. Mixed character geometry and the actual conjugated Hecke factor

After the moving inverses have been removed as above, open the original \((J_2,k_0)=1\) by \(d_{k_0}\mid k_0\). Here \((k_0,u)=1\) follows from \((k_0,J_1)=1\), whereas \((k_0,v)=1\) need not hold. If a prime of v divides \(k_0\), it is already excluded in \(J_2\) by \((v,J_2)=1\), so the Möbius sum over \(d_{k_0}\) uses only the part of \(k_0\) prime to \(v\). It is also prime to u and L. No external unit gate is changed by this removal.

Set \(R=Dv^2,\ B_0=s t_2 u^2d_{k_0},\ q'=RB_0=L c^2 d_{k_0}\), and \(W_R=(R,-b_0;B_0R,Rr_0)/\sqrt R\), \(Rr_0+B_0 b_0=1\). In the canonical mixed cell the raw modulus is \(C=B_0j,\ (j,R)=1\); the actual opposite gates give \((J_2,D)=1\) and the mixed-block condition gives \((J_2,v)=1\), exactly those two parts. The geodesic modulus is \(C\sqrt R\). With lower scaled row \((C,y)\), the bottom-right entry of the underlying group element is \(b_0C+R y\), and the left phase is \(\overline{R y}\). Modulo the u-conductor its bottom right is \(R y\); modulo the v-conductor it is \(j\). Consequently with actual character \(\chi=\chi_u\chi_v\) the canonical multiplier is \(\chi_u(R)\chi_u(y)\chi_v(C/B_0)\). This agrees with (1) up to fixed exterior unit factors. Both cusps are singular and \(\mu=1/q'\) (the factorization into \(R,B_0\) is exact). The geometric and opposite-sign conventions are exactly [Drappeau §4.1/4.5](https://arxiv.org/pdf/1504.05549#page=9).

Under \(W_R\), unramified determinant-\(l\) conjugation preserves both diagonal entries modulo the character conductor on B₀, and swaps them modulo the conductor on R: check the diagonal entries using \(Rr_0+B_0b_0=1\). Integrality and the level condition in this conjugation hold as for the two preceding single-side charts. Thus the right cusp space has character \(\chi_u\bar\chi_v\), and its normalized unramified Hecke eigenvalue is \(\bar\chi_v(l)\lambda_f(l)\). In the trace the left factor is conjugated, so inverse Hecke at infinity and then direct Hecke at the other cusp leave precisely the bounded extra factor \(\bar\chi_u(\theta_0/a)\) before the second join, where \(\theta_0=|\Theta^\sharp|/B\) and \(a\mid(A_e,\theta_0)\), \(B=|\Theta^\sharp|_{q'^\infty}\). The resulting fixed index is \(A_eB/a\) and the other signed index \(\pm|\nu|\theta_0/(a j_1^2)\) for \(j_1\mid(\theta_0/a,|\nu|)\). These operator and adjoint identities are at the actual level on oldspaces, on both cusp signs, in genuine holomorphic weight, and on normalized continuous wavepackets, exactly as for the single-side comparisons. No inference from a trivial-character sign is made.

## 3. Real scale, total exterior weight and strict scopes

The normalization from (1) uses \(L_n/Q=uL_n/C\) and \(u\sqrt R=c\sqrt D\). Its product with \(e/(dS^2)\) is therefore again \(J_0/(dGS)\), and the true geodesic modulus is \(\asymp S^3J_0/e\); the same \(Z^2\asymp(e/d)VT/(GS^5)\) and normalized smooth mode estimates apply. The modulus coordinate is \(C/(s t_2u^2)=|J_2|\); no sharp arch window has been moved past Poisson. Both signs of \(J_1,k,\ell,\nu\) are kept on their original real dyads.

The v-Gauss factors satisfy the exact imprimitive split of the [gate-free exterior comparison](2026-12-17-478-native-holo-uncut-common-two-address-third-c-gt1-gate-free.md): at fixed character of primitive conductor \(f\mid v\), scale the ν-column relative to \(\sqrt f\), so the gcd factor there is \((v/f,\nu)\), and the Θ-column is bounded after scaling by \(\sqrt f/\varphi(v)\). After the outside-level joins, \(j_1\) is prime to every prime of v, and the actual nonzero \(j_1\)-multiple bound for its squared gcd is \(\ll_*(V/j_1)(v/f)\), with no spurious endpoint. Conditions from w only restrict the columns. Thus after the genuine per-character bound, sum \(\sqrt{v/f}\) over \(\psi_v\), costing at most \(v A^{o(1)}\); the u-family costs exactly 1 per w. The total exterior cost is **v**, not c. All factors in the real arch, exterior character values and divisor tests remain on their original signed \(\Theta^\sharp,\nu\) labels.

With \(q_0\le u_1v\le c\), \(B\) unmarked, and physical \(q'=Lc^2d_{k_0}\), the normalized regular floors, exceptional compensation, both cusp sieves and all spectral weights are as in [the exact u=c estimates](2026-12-17-478-native-holo-uncut-common-two-address-third-u-eq-c.md), using the same [Topaçoğulları Theorem 2.6/Lemmas 2.7 and 2.9](https://arxiv.org/pdf/1512.05770#page=9). In particular the first fixed square costs \(1+\sqrt{A_e B}/(L\sqrt c)\), the other \(1+VT/(B L c^{3/2})\); the Maaß exceptional correction is at most \(\max(1,A_bB/(ce^2\mathcal B T S^5))^{7/64}\). Regular real heights, continuous zero and holomorphic are handled by the same exact-height summations. This uses no extra Ramanujan pointwise loss. The only change to the relative u=c exponent ledger is addition of \(z-z_u=\log_A v\), where \(z=\log_A c,\ z_u=\log_A u\). At fixed cap \(z_u\ge U\) we may replace the sum by \(z-U\); check \(z=U,g\) by convexity, with all other endpoints and \(d,e\) reduction as in the u=c argument. This upper bound also covers the fact that at \(z=U\) a strictly mixed block has \(v>1\); it is merely an envelope endpoint.

All rows below are strict, with the same native debt .001492 and denominator \(256\cdot10^6\). “Full” \(T_*\) is the original \(A^{.443100}\) ceiling and “natural” \(V\) is \(GS^2\). Each block of four rows refers, in order, to full h/full T*, short h/full T*, full h/natural V, short h/natural V; short h is \(A^{.006000}\).

| lower \(z_u\) | full h V cap | short h V cap | full h \(T_*\) cap | short h \(T_*\) cap | four worst native numerators |
|---:|---:|---:|---:|---:|---|
| 0 | .213700 | .284400 | .332800 | .404500 | −58432, −74112, −183744, −72064 |
| .020000 | .228500 | .299200 | .347800 | .419300 | −84032, −99712, −183744, −97664 |
| .025000 | .232250 | .303000 | .352000 | .423000 | −84032, −93312, −126144, −104064 |

A cap in the table is an exponent of A, not a new bound on the other column simultaneously. These are genuine whole-spectrum results on the mixed coprime block under the displayed ranges; highest dyads and \((u,c/u)>1\) remain open.

[Exact mixed CRT phases, mixed cusp row and rational corners](check_478_uncut_common_two_address_third_coprime_block.py).