# #478 corrected high third frequency with shared prime powers and one reduced modifier

This is another actual sector of the [corrected full-period third Poisson comparison](2026-12-17-478-native-holo-uncut-common-two-address-third-full-period.md). Keep the same original weight two, unit physical b, formal physical d=E=1, trivial original Hecke divisor/no auxiliary/terminal, balanced smooth dyads, h and shifted ℓ nonzero, actual nonzero full-period ν, and fixed neutral-unmarked \(\Theta^\sharp\). Split c into \(c_R c_E\), where every full prime power of c at a prime dividing \(J_1\) is on \(c_R\), and the other prime powers on \(c_E\). Thus \((c_R,c_E)=1,\ u=(c,J_1)\mid c_R\). This proof treats the true interior shared-prime case \(c_R/u>1\) under the actual arithmetic stipulation
\[
                         c_R/u\mid \ell A_e. \tag{0}
\]
In particular some \(p^a\Vert c_R\) can have \(0<v_p(J_1)<a\), including with \(c_E>1\). This is not a reidentification of the [coprime-block chart](2026-12-17-478-native-holo-uncut-common-two-address-third-coprime-block.md); here u and c/u can genuinely share primes. No \((\nu,c)\) or \((A,k)\) gate is needed. The case where (0) fails remains unproved by the estimates below.

## 1. Complete the actual full period before CRT

Put \(Q=s t_2|J_1|\), \(C=c_RQ\), \(D=r t_1,\ L=r s t_1 t_2,\ \sigma_J=\operatorname{sgn}J_1,\ J_1=uJ_2,\ k=c k_0\). At fixed \(\alpha\bmod c\) let \(w=\alpha+c n\), \(x=J_1+k_0w\). With full \(n\bmod Q\), all α-unit classes together are exactly \(w\bmod cQ\) with \((w,c)=1\); the original \((x,Q)=1\) is retained. The real shift \(n+\alpha/c=\varkappa/g_0\) contributes \(e_{cQ}(\nu\alpha)\), leaving the same smooth hats, independent of α. Combining it with the full-period term and the neutral exterior phase \(e(-\ell\gamma A_e/(cJ_1))\) gives the following exact phase at \(cQ\):
\[
 \nu w-\sigma_J s t_2\ell\gamma A_e
       -\sigma_J c k_0 A_e\Theta_\gamma\overline D\,\overline x,
 \qquad
 c\Theta_\gamma=\Theta^\sharp-\ell\gamma w L,\quad
 \gamma=\overline{w t_1t_2}\pmod c. \tag{1}
\]
The final inverse in (1) only requires the original unit x modulo Q, since its coefficient is multiplied by c. This formula holds for all true signs; the positive ν in the complete exponent is paired with the negative Fourier transform convention.

At modulus \(c_E\), the last term vanishes and \(w\bmod c_E\) remains a free unit. Thus the local sum is exactly \(S_{c_E}(\nu\overline C,\mathcal R\overline C)\), where \(\mathcal R=-\sigma_J s\ell A_e\overline{t_1}\pmod{c_E}\). At modulus C, x is a unit: at all extra \(c_R\) primes this already follows from \(Q\). Also \(k_0\) is a C-unit by the original \((J_1,k_0)=1\), \((s t_2,k)=1\). CRT at C uses the multiplier \(\overline{c_E}\). Substitute the identity in (1), use \(k_0w=x-J_1\) and \(s t_2 J_1=\sigma_J Q\), then set **\(x=c_E k_0y\)**. At every \(p\mid c_R\), \(F=J_1\overline{c_E k_0}\pmod{c_R}\) vanishes modulo p, so y and \(y-F\) are both units; the gate \((w,c_R)=1\) now follows from the original \((x,Q)=1\). Conversely all y units modulo C give admissible \(w\bmod C\). The entire result, including the exterior factor and unchanged measure, is
\[
\begin{split}
 &\frac{L_n}{Q}\ e_{c_R s t_2}(-\sigma_J\nu\overline{c_E k_0})\
 S_{c_E}(\nu\overline C,\mathcal R\overline C)\\
 &\qquad\times\sum_{y\bmod C}^{*}
   e_C\big(\nu y-\sigma_J A_e\Theta^\sharp\overline{D c_E^2 y}\big)\,
   e_{c_R}\big(-\ell A_e\,\overline{c_E^3 k_0 t_1 t_2}\,
                              \overline{y(y-F)}\big). \tag{2}
\end{split}
\]
There is no additional count of root classes: full original \(w\bmod cQ\) gives all pairs of the CRT variables modulo C and \(c_E\) exactly once. At \(c_E=1\), the empty exterior Gauss factor is 1. Equation (2) is valid even without (0); in that case the displaced factor \(F\) genuinely follows the moving modulus.

Under (0), \(c_R\mid\ell A_e F\), so replacing \(\overline{y(y-F)}\) by \(\bar y^2\) in its *weighted exponent* is exact: their difference is \(F\bar y^2\overline{y-F}\pmod{c_R}\). Fix \(r_R=c_R/(c_R,\ell A_e)\), a divisor of u. The remaining modifier is \(e_{r_R}(B_R\bar y^2)\) with \(B_R\) a unit at \(r_R\) and a function of the true h,ℓ only. (Use the canonical conductor-one convention if the modifier is trivial.) Its finite expansion on the actual y-unit group has characters \(\chi_R=\psi_R^2\) modulo \(r_R\), and coefficients \(\tau_{r_R}(\psi_R,B_R)/\varphi(r_R)\). Indeed the argument coupled to the Gauss variable is \(\bar y^2\), so character inversion gives \(\psi_R(y)^2\). At fixed \(r_R\) and unit \(B_R\) the modulus of this coefficient is constant in \(B_R\); its sum over \(\psi_R\) is at most \(\sqrt{r_R}\) by Parseval. The gcd mask defining \(r_R\) is on the packed Θ column, and no ν-root density estimate is taken even where \(A_e\) shares \(c_R\). The remaining ν phase outside (2) is at the fixed modulus \(c_R s t_2\); it stays in that column.

The \(c_E\) sum then has the exact imprimitive exterior Gauss expansion used in the coprime-block proof, with \(\chi_E(C)=\psi_E^2(C)\), and cost \(\ll_* c_E\) after the true squared gcd norm of the ν column. The two expansions at fixed exterior divisors act on the **same** actual ν and packed Θ. Specifically the \(r_R\) coefficient is a bounded or unit factor of Θ after dividing out its constant Gauss modulus, whereas the genuine \(c_E\) imprimitive factors remain separate on ν and Θ. Hence their cost multiplies as \(c_E\sqrt{r_R}\); this is not a multiplication of independently sampled Kloosterman norms.

## 2. Correct raw level and normalizer

For each exterior dyad and retained tag, the true \(J_2\) is prime to \(D c_E\) and to every prime of \(c_R/u\) (at an incomplete prime power \(v_p(J_1)=v_p(u)\)). The \((J_2,k_0)=1\) condition outside the already excluded \(c_E\), exact opposite gates and true \(s,t_2\) unit k can be opened by \(d_{k_0}\mid k_0\) with \((d_{k_0},Lc)=1\). The factors already excluded by \((J_2,c_E D)=1\) are omitted from this Möbius expansion; all \(c_R\) primes are k₀-units. Open \((J_2,c_R/u)=1\) separately by \(i\mid\operatorname{rad}(c_R/u)\), with Möbius sign. This second divisor multiplies the **raw** modulus step. Its loss in level is not replaced by a beneficial change of the physical arch. Before opening it, the condition \(u=(c,J_1)\) at incomplete prime powers is exactly this gate, not an independent second restriction: after substituting \(J_1=uJ_2\), for \(p^a\Vert c_R\) with \(p^b\Vert u,\ b<a\), the remaining exact requirement is \(p\nmid J_2\). At \(b=a\) no condition on \(J_2\) is imposed. In each opened i sum, the original \(p\nmid J_2\) is no longer separately imposed; the signed sum over i reconstructs exactly those valuations.

Thus the actual source after these finite expansions is canonical \(\infty,W_{D c_E^2}\infty\), with
\[
 R=D c_E^2,\quad B_0=s t_2 c_R u d_{k_0}i,\quad
 q'=L c_E^2 c_R u d_{k_0}i,\qquad C=B_0j,\ (j,R)=1 .
\]
The exact coprime divisor and the unit range are genuine; overlapping p powers in \(c_Ru i\) are all on the same side. The lower row reconstruction is unchanged from the previous exact cusp: the bottom-right entry is \(b_0C+R y\), with \(Rr_0+B_0b_0=1\). Therefore the multiplier is fixed factors times \(\chi_R(y)\chi_E(C)\), both cusps singular, \(\mu=1/q'\), and the geometric modulus \(C\sqrt R\). Under the outside-level determinant-\(l\) conjugation, \(W_R\) preserves \(\chi_R\) and switches \(\chi_E\). Thus the true left conjugated Hecke term leaves precisely \(\overline{\chi_R}(\theta_0/a)\) before the right join, as in [the exact mixed-block proof](2026-12-17-478-native-holo-uncut-common-two-address-third-coprime-block.md). The same argument holds on all old, holomorphic and continuous components, and with the negative right trace sign. Both masks and coefficient values are evaluated on the original ν and packed Θ after the actual two joins. The mode smoothness has not been altered.

For normalization \(L_n/Q=(c_R L_n)/C\), and \(c_R\sqrt R=c\sqrt D\). Therefore the geometric prefactor times \(e/(dS^2)\) is exactly \(J_0/(dGS)\), and geodesic scale \(\asymp S^3 J_0/e\), giving the same \(Z^2\asymp(e/d)VT/(GS^5)\). The \(i\) above is a genuine arithmetic gate only; it does not enter \(Z\). This normalized geometry agrees with [Drappeau §4.1 and Lemma 4.5](https://arxiv.org/pdf/1504.05549#page=9).

## 3. New conductor penalties and strict ranges

Use the same actual fixed-index and length bounds at the singular cusps from [Topaçoğulları Theorem 2.6 and Lemmas 2.7/2.9](https://arxiv.org/pdf/1512.05770#page=9), with \(q_0\le c_E r_R\le c_Eu\). For \(M=A_eB/a\) and unmarked B, \((q',M)\le c_E^2 c_Ru d_{k_0}i\). The actual regular and exceptional floors are respectively bounded by
\[
 \frac{\sqrt{q_0(q',M)M}}{q'}\ \le\ \frac{\sqrt{A_e B}}{L\sqrt c},\quad
 \frac{\sqrt{q_0}VT}{Bq'}\ \le\ \frac{VT}{B L c_E^{3/2}c_R\sqrt u},\quad
 X_0^2\ \ge\ \frac{cL^2}{A_e B}.
\]
In these inequalities \(d_{k_0}i\ge1\) only improves the estimate; no coprimality with A is used. The same regular/holomorphic/continuous bounds and true arch summation as in the mixed-block proof apply, including Maaß exceptional compensation on the fixed column. True packed occupancy and its \(\ell^2\) norm stay unchanged or decrease with the new \(r_R\) mask. All divisor labels, including \(i,r_R\), cost only subpower.

For a finite ledger start with the [u=c exponent](2026-12-17-478-native-holo-uncut-common-two-address-third-u-eq-c.md) with fixed and exceptional floor unchanged. Write \(z_R=\log_A c_R,\ z_E=\log_A c_E,\ z_u=\log_A u,\ z=z_R+z_E\). The exterior cost is at most \(z_E+z_u/2\) (using \(r_R\le u\)), and replace the \(3z/2\) improvement in the product floor by \(3z_E/2+z_R+z_u/2\). All the other terms of that relative exponent are unchanged. For \(z_R\ge Z_R\), check the affine polygon \(Z_R\le z_R,\ z_E\ge0,\ z_R+z_E\le g,\ 0\le z_u\le z_R\). The expression is convex on both occupancy pieces \(\xi\le H\) and \(\xi\ge H\); above H the only other count breakpoint is a convex positive part. Thus polygon vertices and the original exact independent corner sets suffice. The native cost .001492 is counted once.

| \(Z_R\) | full h V cap | short h V cap | full h effective \(T_*\) cap | short h effective \(T_*\) cap | four worst native numerators /\(256\cdot10^6\) |
|---:|---:|---:|---:|---:|---|
| 0 | .213700 | .284400 | .332800 | .404500 | −58432, −74112, −183744, −72064 |
| .020000 | .223500 | .294200 | .342800 | .414300 | −84032, −99712, −183744, −97664 |

Exponents refer to complete native dyads in the stated branch. The first two columns use full \(T_*\) (its original ceiling \(A^{.443100}\)); the latter two use natural V. Short h means at most \(A^{.006000}\). These rows do not estimate the unmodified displaced phase in (2) when (0) fails, nor do they give a generic dense high-frequency closure.

[Exact full CRT, displaced and reduced modifiers, prime-power geometry, and rational corners](check_478_uncut_common_two_address_third_shared_prime_reduced_modifier.py).