# #478 corrected c>1, u=1: gate-free all-spectrum extension at the proved unmarked scales

Continue the [corrected u=1 exterior character decomposition](2026-12-17-478-native-holo-uncut-common-two-address-third-c-gt1-principal.md) on the same genuinely neutral-unmarked \(\Theta^\sharp\) branch, \(t_1,t_2\nmid\Theta^\sharp\), with both original h and shifted \(\ell\) nonzero. The same balanced smooth dyads, original weight two, unit physical b, formal physical \(d=E=1\), original Hecke divisor one and trivial terminal/no auxiliary are retained, with all actual internal \(d,e,c,\delta,b\). The following lifts the \((\nu,c)=1\) hypothesis of the [even-character Maaß fixed-index bounds](2026-12-17-478-native-holo-uncut-common-two-address-third-c-gt1-maass.md) and proves **all three spectral components** on those same four scopes, without adding the \((A,k)=1\) requirement of the earlier larger separate holomorphic/continuous estimate. A second, broader scope below concerns the **principal exterior projection only**. None concerns the high \(u>1\) arm or the dense unmarked highest dyads.

## 1. Exact imprimitive Gauss weights and true ν norm

In the exact α-summed expression of the preceding notes, each character \(\psi\bmod c\) gives multiplier \(\chi=\psi^2\) and coefficient
\[
       \frac{\tau_c(\psi,a_0)\tau_c(\psi,b_0)}{\varphi(c)},\qquad
    a_0=\varsigma\nu\,\overline{s t_2},\quad
    b_0=-\ell A_e\,\overline{t_1t_2}\pmod c.
\]
Both mod-c inverses are units from the fixed original primes, regardless of \(\nu\). These are still **separate** arithmetic coefficients in \(\nu\) and the actual packed signed \(\Theta^\sharp\), since \(\Theta^\sharp\) determines \((h,\ell)\) at fixed exterior tags by the injectivity already proved. We do not replace \(\tau_c(\psi,a_0)\) by a unit-class formula when its argument is nonunit. Let \(f_\psi\mid c\) be the true primitive conductor, \(J_\psi=c/f_\psi\). Opening omitted-prime unit conditions gives exactly
\[
 \tau_c(\psi,a)=
  \sum_{\substack{d\mid\operatorname{rad}(c)\\(d,f_\psi)=1}}
   \mu(d)\psi^*(d)\,1_{c/(d f_\psi)\mid a}
    \frac{c}{d f_\psi}\,
    \tau_{f_\psi}\!\left(\psi^*,\frac{a}{c/(d f_\psi)}\right).
\]
All divisors d in this expression are independent of \(a,\nu\), and \(c/(d f_\psi)\) is an integer as stated. The primitive Gauss sum has modulus at most \(\sqrt{f_\psi}\), including the conductor-one convention. Hence the two columns together are bounded by \(A^{o(1)}\gcd(J_\psi,\nu)\), uniformly in the genuine \(b_0\), since the other gcd is at most \(J_\psi\). More precisely write the separable scaled factors \(\tau_c(\psi,a_0)/\sqrt{f_\psi}\) and \(\sqrt{f_\psi}\tau_c(\psi,b_0)/\varphi(c)\); their separate bounds are \(A^{o(1)}\gcd(J_\psi,\nu)\) and \(A^{o(1)}\).

After the exact outside-\(q'\) Hecke joins, \(j\mid\nu\) and \((j,q')=1\); in particular \((j,J_\psi)=1\). Therefore for the first factor at fixed \(j\)
\[
 \sum_{\substack{0<|\nu|\ll V\\ j\mid\nu}}
          \gcd(J_\psi,\nu)^2
       \le \sum_{a\mid J_\psi}a^2
                \#\{0<|\nu|\ll V:ja\mid\nu\}
       \ll_* (V/j)J_\psi .
\]
This is the actual nonzero-multiple count, with no \(+1\) even if \(ja>V\), and not a positive replacement of a joint Gauss sum before it factors. The same divisor multiplicities and j-Cauchy as in the even-character Maaß note give the joint coefficient upper \(\ll_* \sqrt{V J_\psi M_\Theta}\) for each \(\psi\), with unchanged merged length \(VT/B\). Sum these bounds **after** the actual per-character spectral estimates. The true primitive conductors give
\[
      \sum_{\psi\bmod c}\sqrt{J_\psi}
         \le \sum_{f\mid c}f\sqrt{c/f}
         \ll_* c.
\]
This is exactly the cost c in the previous ν-unit comparison. The finitely many \(\psi\) with \(\psi^2=1\) instead have total \(\ll_*\sqrt c\). Neither estimate identifies spectral spaces of different multipliers or changes the canonical exterior coefficient.

## 2. The same cusp Hecke joins on all three spectra

Use the previously audited \(q'=Lc^2d_k\), canonical \(\infty,W_{D c^2}\infty\) and actual \(\chi=\psi^2\) even. The nonsquarefree exact divisor \(D c^2\) contains the conductor; both cusps are singular and have \(\mu=1/q'\). For any spectral vector use the **same normalized** \(R_\infty,R_{\mathfrak b}\) as in [Drappeau’s (4.15)–(4.19)](https://arxiv.org/pdf/1504.05549#page=12), including the holomorphic \(\sqrt n \rho(n)\) factor and continuous Plancherel measure. The left coefficient is conjugated in all displayed traces; the right coefficient is positive for same-sign and negative for opposite-sign. The holomorphic term occurs only in same-sign. At weight zero and at the true holomorphic weight the slash action is the same group representation for the purposes of the unramified double coset, with the corresponding weight-\(\kappa\) normalization. As already proved by explicit determinant-l conjugation in the Maaß note, \(W_{D c^2}\) swaps the upper-left and lower-right entries modulo c inside the unramified Hecke correspondence. It takes the space with multiplier χ to that with \(\bar\chi\), and transforms the normalized \(T_l\) by \(\overline\chi(l)\). This applies also to compact normalized Eisenstein L² wavepackets; decomposing by spectral parameter gives the same formula in each simultaneous unramified Hecke eigenchannel. Equivalently one can use the character-pair oldclass basis of [Young §§4, 8 and 9](https://arxiv.org/pdf/1710.03624); outside the full level the Hecke action is the unitary principal-series action. In every spectrum the Hecke adjoint gives \(\overline{\lambda_f(l)}=\bar\chi(l)\lambda_f(l)\); thus the right piece \(f|W_{D c^2}\) has exactly the eigenvalue needed to merge the **conjugated** left \(\lambda_f\), independently of the right Fourier sign.

Use \(B=|\Theta^\sharp|_{q'^\infty}\), \(\theta_0=|\Theta^\sharp|/B\), and the genuine inverse divisors \(a\mid(A_e,\theta_0)\), followed by \(j\mid(\theta_0/a,\nu)\), just as in the Maaß note. This gives the fixed left index \(A_e B/a\) and the right signed index \(\pm|\nu|\theta_0/(a j^2)\), with bounded characters on a,j and the actual divisor multiplicity. This is a joint Hecke merge; it does **not** take a pointwise bound for \(\lambda(A_e/a)\) and does not presume that \(A_e\) is prime to q′. On holomorphic and continuous spectra the same regular fixed-index and true-sequence norm estimates of [Topaçoğulları Theorem 2.6 and Lemma 2.7](https://arxiv.org/pdf/1512.05770#page=9) have the correct normalized Γ- and \(\cosh\)-weights. The actual real height transforms are summable by Drappeau Lemma 4.4; continuous parameter zero uses the even limit. For Maaß exceptional use exactly the existing Lemma 2.9 fixed index compensation, with actual \(q_0=\operatorname{cond}(\chi)\) (never greater than c) and the same unweighted right sequence norm. No new primitive/old spectral projector or changed geometric diagonal is invoked.

Consequently the same three factors, true real smooth scales, merged length and fixed-index exponent as the even-character Maaß note apply to the **full** spectral expansion. The coefficient mass c is unchanged by §1. The same four checked scopes therefore hold with neither \((\nu,c)=1\) nor \((A,k)=1\):
* full h, natural V and effective \(T_*\le A^{.326700}\), worst native \(-.000236375\);
* \(H_\flat\le A^{.006000}\), natural V and \(T_*\le A^{.393000}\), \(-.002500125\);
* full h, \(V\le A^{.205000}\) and full effective \(T_*\), \(-.001179375\);
* \(H_\flat\le A^{.006000}\), \(V\le A^{.270000}\) and full effective \(T_*\), \(-.004090625\).

These refer to the exact \(u=1\), neutral-unmarked h/shifted-\(\ell\) spectrum with the genuine nonzero full-period ν and unchanged normalized \(SA_b\) scale.

## 3. Broader ν-gate-free principal projection (not a bound on other χ)

One may also drop \((\nu,c)=1\) from the earlier **principal exterior** comparison while preserving its four numerical ranges. Only \(\psi^2=1\) contributes to this projection, so §1 costs \(\sqrt c\) instead of 1. But at \(\chi=1\) the actual \(q_0=1\) allows keeping the c² improvement in \(q'\): the fixed ratio is at most \(\sqrt{A_e B}/(Lc)\), the merged length floor is \(VT/(B Lc^2)\), and the fixed-index exceptional weight \(X_0^2\) is at least \(c^2 L^2/(A_e B)\). This offsets the \(\sqrt c\) cost in the actual four scopes. More explicitly, in the normalized ledger of the even-character Maaß note replace the exterior \(z=\log_A c\) by \(z/2\), \(3z/2\) in the product floor by \(2z\), \(z/2\) in the fixed regular floor by \(z\), and the exceptional \(-z\) by \(-2z\). Check the true \(z=0,g\) endpoints after the same d/e monotonicity and the true \(\xi\) endpoints and breakpoint. All four maxima reach their respective c=1 upper bound (not an assumption of c=1 on the source):
* full h, full \(T_*\), \(V\le A^{.213700}\): \(-.00022825\);
* \(H_\flat\le A^{.006000}\), full \(T_*\), \(V\le A^{.284400}\): \(-.0002895\);
* full h, natural V, \(T_*\le A^{.332800}\): \(-.00071775\);
* \(H_\flat\le A^{.006000}\), natural V, \(T_*\le A^{.404500}\): \(-.0002815\).

Again this is only the already specified principal **character projection** and not a stronger bound on the other exterior components in those wider ranges. The other unit-free all-spectrum scopes are those of §2. The original real and spectral weights, actual \(u=1\) and neutral-unmarked conditions are never changed here.

[Exact imprimitive Gauss, nonzero joined ν fibers and rational principal corners](check_478_uncut_common_two_address_third_c_gt1_gate_free.py).
