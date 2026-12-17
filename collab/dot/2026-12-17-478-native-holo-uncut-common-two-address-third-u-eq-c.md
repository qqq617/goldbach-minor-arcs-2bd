# #478 corrected high third frequency with u=c: quadratic gate on the raw cusp

This concerns the [corrected full-period third Poisson chart](2026-12-17-478-native-holo-uncut-common-two-address-third-full-period.md), not its withdrawn predecessor. Keep the same balanced arch, original weight two, unit physical b, formal physical d=E=1, original Hecke divisor one and trivial terminal/no auxiliary, both actual nonzero h and shifted ℓ, and the true real and prime gates of that chart. Internal d,e,c are retained. We prove the four ranges and four larger-c ranges below for the **whole u=c>1 third-frequency branch with nonzero ν and neutral-unmarked Θ**, not for an exterior character projection. No (ν,c)=1 or (A,k)=1 gate is imposed. Genuine 1<u<c, neutral-marked u=c, and the highest unmarked frequency/numerator combinations are not claimed.

## 1. Transfer the α condition into an exact quadratic gate

Use the fixed notation of the corrected chart. In particular let σ_J=sgn J₁, D=r t₁, L=r s t₁ t₂, Q=s t₂|J₁|, g₀=e c, k=c k₀, Aₑ=A_b/(de), a=J₁+k₀α, x=a+kn, and K₀=k₀Aₑ. In this actual branch J₁=c J₂ with J₂ signed and nonzero. The original gates give (J₁,k₀)=1 and (s t₂,k)=1, so k₀ is a unit on C=cQ. Indeed no prime of C is outside c s t₂ J₂. Also c is coprime to all four true primes. Write
\[
 \Theta^{\sharp}=c d h bL_\beta t_1t_2+\ell rs,\qquad
 \Theta_\alpha=d h bL_\beta t_1t_2+\ell L_\alpha rs.
\]
Here γ is the selected inverse of α t₁t₂ modulo c and cLα=1−γα t₁t₂. Put \(\mathcal R=-\sigma_J s\ell A_e\overline{t_1}\pmod c\). All statements about residues modulo c include repeated primes; no squarefree restriction occurs.

In formula (1) of the corrected chart, first undo only the finite λ average as the exact physical class x≡a mod c. Choose K′ equal to the genuine inverse of k₀ modulo C, then put x=k₀ y modulo C. The restricted class is y≡α mod c. The passing condition is exactly
\[
              \nu\alpha^2\equiv\mathcal R\pmod c. \tag{1}
\]
In fact \(a\equiv k_0\alpha\) and \(B_0=\sigma_J s t_2\ell\gamma k_0 A_e\), so \(\nu=-B_0\bar a=-\sigma_J s t_2\ell A_e\gamma\bar\alpha\pmod c\). The actual inverse coefficient in the restricted sum is
\[
 \overline{k_0}(cA_0-B_0\overline{k_0}a)
    \equiv-\sigma_J A_e\Theta^\sharp\overline D
                   -Q\ell\gamma A_e\overline{k_0}\pmod C. \tag{2}
\]
This follows upon expanding a: its \(J_1\) term uses \(s t_2 J_1=\sigma_J Q\), and its \(k_0\alpha\) term uses \(cL_\alpha+\gamma\alpha t_1 t_2=1\). A₀ can be any representative modulo Q because it is multiplied by c.

All exterior phases cancel as follows. The \(e_C(\bar{k_0}B_0)\) exactly cancels \(e(-\ell\gamma A_e/(cJ_1))\), and \(e_C(-\nu\bar{k_0}a)\) then gives
\[
             e_{c s t_2}(-\sigma_J\nu\bar{k_0})e_C(-\nu\alpha).
\]
In the literal full Fourier integral the substitution \(n+\alpha/c=\varkappa/g_0\) produces \(e_C(+\nu\alpha)\); all the remaining smooth factors are in \(\varkappa\), \(J'\), the same real neutral center, and the same original parameters, independent of α after this substitution. Conventions here are \(\widehat F(\xi)=\int F(x)e(-x\xi)\,dx\) and \(+\nu n\) in the complete sum. On the passing class the final term of (2) gives
\[
   e_c(-\ell A_e\overline{k_0t_1t_2}\bar\alpha^2)
                  = e_c(\sigma_J\nu\overline{k_0 s t_2}),
\]
by (1). This cancels, **not just in modulus**, the c component of the indicated exterior \(e_{c s t_2}\). What remains is \(e_{s t_2}(-\sigma_J\nu\bar k)\), independent of α and of \(J_2\) at its fixed sign.

The full α sum now gives the following real-hat coefficient times **one restricted Kloosterman sum**, with no c multiplicity:
\[
 e_{s t_2}(-\sigma_J\nu\bar k)
 \frac{L_n}{Q}
 \sum_{\substack{y\bmod C\\(y,C)=1}}
   1_{\nu y^2\equiv\mathcal R\ (c)}
    e_C\bigl(\nu y-\sigma_J A_e\Theta^\sharp\overline{D y}\bigr),
 \qquad C=s t_2 c^2|J_2|. \tag{3}
\]
The full-period count was already absorbed into the lifted x classes in the corrected chart. Each unit y supplies exactly one α in the final sum. The y-unit gate is integral to (3). The other original unit gates give (C,D)=1 and \((Q,k_0)=1\); all are kept before any modulus expansion. The last one can be opened exactly as \(\sum_{d_{k_0}\mid(k_0,J_2)}\mu(d_{k_0})\) once (2) has eliminated the k₀ inverse from the moving modulus. Its choices are coprime to \(Lc\). The exterior inverse in (3) is only at the fixed s t₂.

Fix the divisor \(w\mid c\) from the exact test \((\nu,c)=w\). The term is zero unless \((\mathcal R,c)=w\), the second exact test. On the passing classes put \(c_1=c/w\), \(n_1=\nu/w,\ b_1=\mathcal R/w\bmod c_1\). Both are units modulo \(c_1\), and division is independent of the chosen lift of \(\mathcal R\) because \(w\mid c\). On the **existing** unit y sum we have
\[
   1_{\nu y^2=\mathcal R\ (c)}
    =\frac1{\varphi(c_1)}
      \sum_{\psi\bmod c_1}\psi(n_1)\overline{\psi(b_1)}\,\psi^2(y). \tag{4}
\]
The c₁=1 term is the trivial convention, including both exact gcds equal to c. This is not a bound by a density of roots in an unrelated sample. It is the exact character expansion on the original y-unit group, with total coefficient mass 1 per w. The divisibility masks and the two factors separate between ν and the original packed Θ (which uniquely determines h,ℓ at fixed exterior labels). Thus their actual \(\ell^2\) column bounds only improve from the extra masks; there is no separate multiplication by \(\sqrt c\) or c. All \(\chi=\psi^2\) are even.

## 2. Canonical mixed geometry, multiplier, and outside-level joins

For a fixed inclusion-exclusion tag \(d_{k_0}\), take \(B_0=s t_2 c^2 d_{k_0}\) in this section only (it is not the inverse-slope B₀ of §1), level \(q'=D B_0=Lc^2d_{k_0}\), and the normalized \(W_D=(D,-b_0;B_0D,D r_0)/\sqrt D\), where \(D r_0+B_0 b_0=1\). The level is **not** \(D c^2\) on the opposite side: c² is on the raw-modulus side. In \(\Gamma_0(q')W_D\) the geodesic moduli are \(C\sqrt D,\ C=B_0 j,\ (j,D)=1\). For a lower row \(C\sqrt D,y\sqrt D\), the original integer group element has bottom-right entry \(b_0C+D y\). Conversely a unit y modulo C determines that primitive integer row, since the lower-left entry is \(D r_0 C-q'y\) and the gcd of the row entries equals \((b_0C+D y,C)=1\). Its determinant-one completion gives upper-left entry of the scaled matrix divided by \(\sqrt D\) congruent to \(\overline{Dy}\pmod C\). The multiplier is therefore exactly \(\chi(D)\chi(y)\) for χ in (4), since \(c_1\mid B_0\). The factor \(\overline{\chi(D)}\) converting (3) to the canonical mixed sum is fixed. This is the geometric/Kloosterman convention in [Drappeau §4.1 and Lemma 4.5](https://arxiv.org/pdf/1504.05549#page=9). Both cusps are singular: infinity by its parabolic stabilizer, and the exact divisor cusp \(1/B_0\) because \((D,B_0)=1\) makes its canonical stabilizer multiplier trivial. Both parameters \(\mu\) equal \(1/q'\). The moduli and unit classes agree exactly, not only for units of ν. If the inverse index has negative sign, \(y\mapsto-y\) makes it positive, switches the right sign, and preserves \(\chi(y)\) and the quadratic gate.

The \(W_D\) matrix has D invertible and \(B_0\equiv0\pmod{c_1}\). Direct determinant-\(l\) conjugation for \((l,q')=1\) fixes both diagonal entries modulo \(c_1\); its upper-left entry has residue a, since \(D r_0\equiv1\pmod{c_1}\), and both terms containing \(B_0\) vanish. The conjugate correspondence remains integral with lower-left divisible by \(q'\). Thus the \(\chi\) space and its normalized outside-level eigenvalues are preserved by \(W_D\); we do **not** use the conjugating eigenvalue of the u=1 geometry. If \(B=|\Theta^\sharp|_{q'^\infty}\), \(\theta_0=|\Theta^\sharp|/B\), use inverse Hecke with \(a\mid(A_e,\theta_0)\) at infinity and normal Hecke at \(W_D\infty\) with \(j\mid(\theta_0/a,|\nu|)\). The left coefficient is conjugated in the same and opposite traces, so before the second join replace \(\overline{\lambda_f(\theta_0/a)}\) by \(\overline\chi(\theta_0/a)\lambda_f(\theta_0/a)\), from the normalized unramified Hecke adjoint. The additional unit factor depends only on the packed Θ and a; it remains in that column. The resulting fixed left index is \(M=A_eB/a\) and the right index is \(\pm|\nu|\theta_0/(a j^2)\). This argument acts on actual oldspaces and continuous wavepackets as well as cusp forms, by the same normalized unramified correspondences. The holomorphic spectral term only occurs in the same-sign case. Use the \(\sqrt{|n|}\)-normalized coefficients and original gamma/continuous measures throughout, as in the [gate-free u=1 comparison](2026-12-17-478-native-holo-uncut-common-two-address-third-c-gt1-gate-free.md).

## 3. Native norm and spectral ledger

The real test and Fourier scale have not been altered. In (3), \(L_n/Q=(cL_n)/C\), \(cL_n\asymp J_0/(Ge)\). Conversion from \(1/C\) to \(1/(C\sqrt D)\), together with the original digit-neutral \(e/(dS^2)\), gives precisely \(J_0/(dGS)\). On the physical dyad \(C\asymp S^2J_0/e\), so the literal cusp test has
\[
 Z^2\asymp \frac{e}{d}\frac{VT}{GS^5},\qquad T\asymp|\Theta^\sharp|.
\]
The whole smooth ν Fourier hat is retained until this exact conversion. Multiplication by \(c^2\) changes only the dyadic modulus coordinate from \(J_2\) to \(C\); smooth derivative orders in the normalized modulus are unchanged. The independent x-support and exterior phase from the parent comparison are unchanged in \(\Theta^\sharp,\nu\). Real modes separate as in the [original exterior decomposition](2026-12-17-478-native-holo-uncut-common-two-address-third-c-gt1-principal.md), now with (4) as a separable arithmetic coefficient. Thus no artificial loss \(u\) or \(c\) enters the transform or the summation.

For neutral-unmarked Θ, \(r,s,t_1,t_2\nmid B\); thus \((q',M)\le c^2d_{k_0}\). At fixed B the true count and norm are
\[
 M_\Theta\ll_* \min\{T/B,H_\flat(1+T/(B S^2))\},\qquad
                  \ll_*\sqrt{V M_\Theta}
\]
respectively. The first count is from nonzero B-multiples and from the true fixed-h step \(B rs\). The norm after the two joins uses divisor multiplicity and \(O(V/j)\) actual nonzero ν multiples; extra fixed w-divisibility only decreases it. At fixed packed entries the additional unit factor from the Hecke adjoint is bounded. Sum these estimates over \(\psi\) after the fixed-character estimate using coefficient mass 1, then over divisor tags, including w and B, with only subpower losses (B is supported on \(c d_{k_0}\)). No signed sums from different χ spaces are identified.

[Topaçoğulları Theorem 2.6 and Lemmas 2.7/2.9](https://arxiv.org/pdf/1512.05770#page=9) at the actual singular \(\mu=1/q'\) cusps apply with \(q_0=\operatorname{cond}(\chi)\le c_1\). The true first fixed \(q'\)-gcd floor in the square is \(\sqrt{q_0(q',M)M}/q'\); the product-length floor is \(\sqrt{q_0}VT/(B q')\). After enlarging \(q_0\le c\), they are bounded by \(\sqrt{A_e B}/(L\sqrt c)\) and \(VT/(B L c^{3/2})\). The allowable first exceptional weight has \(X_0^2\gtrsim cL^2/(A_e B)\) in the square. Applying it with the unchanged \(Z\) from the true mixed test costs at most \(\max(1,A_bB/(ce^2 \mathcal B T S^5))^{7/64}\), where \(\mathcal B=V/(GS^2)\). When \(X_0<1\) use the unweighted exception on the same norm. Drappeau's Lemma 4.4 gives summable large real-height bounds, including the holomorphic series, and a bounded even continuous-height zero limit; the small-\(Z\) real logarithm and fixed smooth separation are subpower. Both regular columns and the other exceptional column use the ordinary spectral sieve. No \(A^{7/64}\) pointwise Hecke bound is taken.

Equivalently start with the relative exponent of the [even-character ledger](2026-12-17-478-native-holo-uncut-common-two-address-third-c-gt1-maass.md), and remove **only** its leading exterior cost \(z=\log_A c\); the three positive-part appearances of z remain. Explicitly use \(H=\log_A H_\flat,\ v=\log_A V,\ g=\log_A G,\ \sigma=\log_A S,\ \beta_V=v-g-2\sigma,\ \chi_0=\log_A(\delta b)\), \(\xi=\log_A(T/B),u_B=\log_A B,\mathfrak d=\log_A d,\mathfrak e=\log_A e\). The relative exponent is at most
\[
\begin{aligned}
-\mathfrak d+\tfrac12\big[5\sigma-1+\chi_0+\beta_V
 +\min(\xi,H+(\xi-2\sigma)_+)
 +(v+\xi-4\sigma-\tfrac32 z)_+\\
 +(\tfrac12(1-\chi_0-\mathfrak d-\mathfrak e+u_B)-4\sigma-\tfrac12 z)_+\big]
 +\tfrac7{64}(1-\chi_0-2\mathfrak e-\beta_V-\xi-5\sigma-z)_+ .
\end{aligned}
\]
For effective \(T_*=eT/d\le A^{T_{\max}}\) the established d/e monotonicity reduces to \(\mathfrak d=\mathfrak e=0,u_B=T_{\max}-\xi,0\le\xi\le T_{\max}\): after substituting \(u_B\le T_{\max}+\mathfrak d-\mathfrak e-\xi\), the only adverse \(\mathfrak d\) effect is length extension in the two individually 1-Lipschitz terms, paid by the outside \(d^{-1}\). The fixed and exceptional terms favor larger \(\xi\) and \(\mathfrak e\). Check endpoints in \(\xi,v,z,\chi_0\), also \(\xi=H\) because of the count minimum. The expression decreases in z, so a lower bound for c is kept even after the other reductions.

The following rows give the worst **native** exponent after dividing the relative exponent by two and adding the unchanged native cost .001492. Thresholds refer to complete retained dyads, with natural \(V\) scale \(GS^2\) and the original \(T_*\) ceiling \(A^{.443100}\) when called full.

| c condition | h aperture | V cap | effective \(T_*\) cap | native numerator /\(256\cdot10^6\) |
|---|---|---|---|---:|
| \(u=c>1\) | all | \(A^{.213700}\) | full | −58432 |
| \(u=c>1\) | \(A^{.006000}\) | \(A^{.284400}\) | full | −74112 |
| \(u=c>1\) | all | natural | \(A^{.332800}\) | −183744 |
| \(u=c>1\) | \(A^{.006000}\) | natural | \(A^{.404500}\) | −72064 |
| \(u=c\ge A^{.020000}\) | all | \(A^{.228500}\) | full | −84032 |
| \(u=c\ge A^{.020000}\) | \(A^{.006000}\) | \(A^{.299200}\) | full | −99712 |
| \(u=c\ge A^{.020000}\) | all | natural | \(A^{.347800}\) | −183744 |
| \(u=c\ge A^{.020000}\) | \(A^{.006000}\) | natural | \(A^{.419300}\) | −97664 |

These are full-spectrum signed bounds on the actual corrected u=c neutral-unmarked portion. No news for the untreated 1<u<c blocks or for the remaining highest u=c unmarked combinations.

[Exact finite full-period, quotient, cusp-row and native corners](check_478_uncut_common_two_address_third_u_eq_c.py).
