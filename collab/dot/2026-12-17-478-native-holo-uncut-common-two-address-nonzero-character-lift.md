# #478 exact shifted resonance: small neutral lift with a genuine nontrivial lift character

Keep the same [balanced actual shifted \(\Lambda=0\) resonance](2026-12-17-478-native-holo-uncut-common-two-address-nonzero-extra-shift.md), with its true finite digit roots, same real dyads, original \(\kappa=2\), unit physical b, formal physical \(d=E=1\), original Hecke-divisor-one/trivial terminal and no auxiliary, true \(\delta b<A^{.002000}\). This treats a part of the remaining actual **\(c_k\nmid\ell\)** neutral nonzero modes. With \(g_0=(|J|,|J'|)\), \(e=(g_0,\varkappa)\), \(c=c_k=g_0/e>1\), require
\[
  c\le A^{.000700},\qquad (J_1',c)=1,\qquad
  0<|h|\le H_\flat\le A^{.006000}g_0^{4/3},\qquad H_\flat\ll S .
\]
Here \(J=g_0J_1,\ J'=g_0J_1'\), and the coprime condition is directed: the incoming \(J_1'\) side in the displayed phase is the c-unit side. This addendum does not assert the reflected/nonunit case or a larger-c bound. No optional static, numerator, or character mask is imposed before this actual expansion.

## 1. The genuine lift character and actual residual real phase

Keep \(k=c k_0,\ \varkappa=e\varkappa_e\). Then
\[
  J_1'-J_1=k_0\varkappa_e,\quad (J_1,J_1')=(J_1,k_0)=1,\quad
  (\varkappa_e,c)=1 .
\]
In the passing neutral d arm, \(de\mid A_b\) as before; put \(A_e=A_b/(de)\), \(D=k_0A_e\), both true integer labels. The two genuine simultaneous congruences give \(f=f_a+t_2J_1 j\) where \(f_a=-D\overline{t_1J_1'}\pmod{t_2|J_1|}\), and the first required lift is
\[
    j\equiv -\gamma\,(\varkappa_e t_1 f_a+A_e)/J_1\pmod c,
   \qquad \gamma=\overline{\varkappa_e t_1t_2}\pmod c .
\]
The quotient is integral by the true second f equation and \((k_0,J_1)=1\); the first unit condition is built into \(e\). In particular the prefactor remains the true \(1/(t_2 c|J_1|)\), not the DFI modulus later seen in the phase. Put \(L_\gamma=(1-\gamma\varkappa_e t_1t_2)/c\). Its exact phase at signed \(\ell\) is
\[
 e_{t_2 c J_1}(\ell f)=
       e_{t_2J_1}(\ell L_\gamma f_a)
           e\!\left(-\frac{\ell\gamma A_e}{cJ_1}\right).
\]
This uses the actual progression solution, not a complete sum over its lifts.

On \(\Lambda=0\), \(h_0= d h b/(\delta e)\) is a nonzero integer and \(\ell=h_0t_1t_2\beta\), with canonical \(\beta=\overline{rs}\pmod{\delta g_0}\). In this case \(\ell\ne0\); \(c\nmid\ell\) is equivalent to \(c\nmid h_0\) because the neutral primes and \(\beta\) are c-units. The digit inverse phase is \(e_{sJ_1}(-dhb L_\beta D\overline{rJ_1'})\), \(L_\beta=(1-rs\beta)/(\delta g_0)\). First CRT with the neutral inverse part just displayed; the paired numerator is exactly
\[
   dhb L_\beta t_1t_2+\ell L_\gamma rs
     = h_0 t_1t_2\,\frac{1-\beta rs\gamma\varkappa_e t_1t_2}{c}.
\]
The quotient is integral (or follows from the left side and \(h_0 t_1t_2\) before division), since both \(\beta rs\) and \(\gamma\varkappa_e t_1t_2\) are 1 modulo c. Use the true directed \((J_1',c)=1\) to lift the inverse of \(rJ_1'\) to \(sc|J_1|\). The paired phase, including the previous small real factor, is
\[
 \boxed{\displaystyle
 e_{s c J_1}(-D h_0\overline{rJ_1'})
 \ e_c(-h_0 A_e\,\overline{r s\,\varkappa_e J_1'}) .}
\]
For clarity, after putting the CRT quotient on \(s c J_1\) the additional inverse term is \(e_{cJ_1}(D\ell\gamma\varkappa_e\,\overline{J_1'})\). The exact identity \(D\varkappa_e=A_e(J_1'-J_1)\) reduces this to \(e_{cJ_1}(\ell \gamma A_e)e_c(-\ell\gamma A_e\overline{J_1'})\). The first cancels the real factor \(-\ell\gamma A_e/(cJ_1)\), and \(\ell\gamma\equiv h_0\overline{rs\,\varkappa_e}\pmod c\) gives the small character. These arguments do not require \((J_1,c)=1\); they use only the stated directed unit, \((rJ_1',sJ_1)=1\), and actual true primes coprime to the short k. All phases retain the sign convention of \(e(x/m)\).

The **real f test** still has exactly the residual \(e(-hbW/(\delta rsJ))\): the \(\beta\) phase cancels against \(-\ell f/(t_2 cJ_1)\) as in the previous resonance proof. This is independent of the small arithmetic character. The identical actual real dyad, mode derivatives and rapid tail for \(|h|b/(\delta S)>A^\epsilon\) therefore apply, and both genuine neutral primes are kept with their actual separate units/weights. Their normalized density factor after the digit \(1/S\) remains \(e/d\). No extrapolation of an unshifted Poisson mode or replacement of a true prime sum was made.

## 2. Two finite Fourier transforms separate the small factor

For fixed outside \(c,h_0,A_e\) put \(F_c(x)=e_c(-h_0 A_e\,\overline{x})\) on \((\mathbb Z/c)^\times\). Its exact multiplicative expansion uses **all** Dirichlet characters mod c, imprimitive ones included:
\[
 F_c(x)=\sum_{\chi\bmod c} a_\chi\chi(x),\qquad
 \sum_\chi|a_\chi|^2=1,\quad \sum_\chi|a_\chi|\le\sqrt{\varphi(c)}.
\]
Extend every such character by zero on nonunits, as usual; this exactly retains the required \((\varkappa_e,c)=1\) gate when the small factor is inserted. Since all other factors in the small argument are already units, no removed zero branch is replaced by a mean. For each χ, its ordinary normalized additive Fourier on \(\mathbb Z/c\) has
\[
   \chi(z)=\sum_{\nu\bmod c}b_{\chi,\nu} e_c(\nu z),\qquad
   \sum_\nu|b_{\chi,\nu}|^2=\varphi(c)/c,\quad
   \sum_\nu|b_{\chi,\nu}|\le\sqrt{\varphi(c)} .
\]
At fixed matching base residue \(J_1,J_1'\equiv a\pmod{|k_0|}\), write \(J_1=a+k_0 u_1,\ J_1'=a+k_0u_2\), with their original signs. Then \(\varkappa_e=u_2-u_1\), so the additive phase separates exactly. With the original primitive J-pair, \((u_2-u_1,c)=1\) is exactly the remaining condition that the chosen e is \((g_0,\varkappa)\); the character zero extension therefore does not relax the actual gcd tag. The remaining factors \(\chi(r)\chi(s)\chi(J_1')\) are likewise assigned to actual independent digit columns. Total absolute coefficient mass of these two exact finite transforms is \(\le\varphi(c)\le c\), uniform even if \(h_0A_e\) is not a unit of c. The real neutral mode separation and true neutral unit/prime weights are the same as in the previously proved shifted resonance; they are not expanded into residue characters.

For comparison a fallback is to split both sides by their J lift and their own digit prime modulo c, at most \(c^2\) sublabels **per side** inside each common a. Two Cauchy inequalities give at most \(c^2\) in the sum of the two coefficient norms, not \(c^4\); each prime-factor labeling is counted at divisor-level multiplicity in its actual support. Together with the later longer modulus and a crude multiplier loss this would cost \(c^{7/2}\); the two finite expansions above give the stronger comparison actually used below.

## 3. Actual sparse support and exact Corollary factors

Use [Pascadi Corollary 4.9](https://arxiv.org/html/2611.34917#S4) on fixed \(h,k,\delta,b,d,g_0,e,c\) and the finite modes, with
\[
 m=r|J_1'|,\qquad n=s c |J_1|,\qquad
 \vartheta=\pm D h_0=\pm h k A c/(\delta^2 g_0^2).
\]
These are the literal positive variables (J/J′ signs go in \(\vartheta\)); \((m,n)=1\) is exactly the true primitive J matrix and digit-root conditions, including distinct r,s and the stated \(J_1'\) c-unit. The k₀ residue stays in the actual individual supports; Cauchy over matching a has no \(|k_0|\) factor. The two squared coefficient norms summed over such a are each \(O_*(W_0/g_0)\), since the actual prime-integer factor labels are \(r|J_1'|\) and \(s|J_1|\) before the fixed dilation c, with divisor-level duplicates. In particular the n support is in **actual multiples of c with those labels**, not an arbitrary sequence of length \(cW_0/g_0\) for its ℓ² norm. The common upper range in the Corollary is \(N_*=O(cW_0/g_0)\).

Relative to the earlier e=g₀ calculation, the longer upper range contributes c in the leading \(N_*^{1+o(1)}\), and the finite transforms another c. The multiplier is c times larger, but the three remaining Corollary factors respectively change by \(c^{-1/12}\), \(c^{1/32-1/8}\), and \(c^{1/2-1}\). Each is nonincreasing, so the total extra conservative debt is precisely \(c^2\), not a primitivity or fixed-index loss. The true \(e/d\) and count \(O(H_\flat d b/(\delta e))\) of nonzero possible h cancel as in that parent, with no independent +1 from h. The previous strict mixed margin was \(58041/(64\cdot10^6)\); after half the extra \(2\log_A c\le .001400\) the strict margin is \(13241/(64\cdot10^6)\), before arbitrarily small derivative/tail slack. This proves the genuine directed small-c shifted nonzero neutral arm above. Larger c, nonunit \(J_1'\) at c and general nonzero \(\Lambda\) are not estimated.

[Exact phase, signed CRT and margin checker](check_478_uncut_common_two_address_nonzero_character_lift.py).
