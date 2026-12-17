# #478 actual joint nonzero h and shifted neutral ell: third Poisson zero and small effective frequency

> **Scope correction, 2026-12-18 CST:** Only the `c=1` specialization of this note is currently verified. For `c>1`, fixing the residue of κₑ fixes γ but not Lγ: when κₑ=α+c n, Lγ=Lα−γ n t₂t₁. The subsequent complete sum therefore omitted an n-dependent phase. The `c>1` calculation below is withdrawn. A [corrected full-period proof](2026-12-17-478-native-holo-uncut-common-two-address-third-full-period.md) restores all-c third zero and a different, explicitly normalized small-frequency band. The `c=1` high-frequency and ramified follow-up notes are unchanged.

Keep the same actual [balanced lifted neutral chart](2026-12-17-478-native-holo-uncut-common-two-address-neutral-lift.md), original weight two, physical unit b, formal physical \(d=E=1\), original Hecke-divisor-one/trivial terminal and no auxiliary; true \(\delta b<A^{.002000}\), finite digit roots, all four actual prime labels and same balanced smooth dyads \(X_1\asymp S^3,X_2\asymp GS^2,Z_0\asymp1,W_0^2\asymp A_bGS,J_0=W_0/S,|k|\asymp G\). Use the true signed nonzero digit h and **nonzero shifted neutral** \(\ell\) on its original arch. No prior static/product/gcd selector is moved through the new Poisson completion. This proves the exact third Poisson **zero** and a strict band of its actual nonzero modes, not its ordinary high frequencies. No extra unit condition at \(J_1\) for s or \(t_2\), or coprimality of k with \(A_b\), is required.

## 1. Exact inverse carrier and the actual third Poisson

Put \(g_0=(|J|,|J'|)\), \(e=(g_0,\varkappa)\), \(c=g_0/e,\ k=c k_0\), \(\varkappa=e\varkappa_e,\ J=g_0J_1,\ J'=g_0J_1'\). The actual primitive adjacent pair has \(J_1'-J_1=k_0\varkappa_e\), \((J_1,k_0)=1\), \((\varkappa_e,c)=1\). In each passing neutral d-arm the first original simultaneous congruence gives \(de\mid A_b\); set \(A_e=A_b/(de)\) and \(K_0=k_0 A_e=k A_b/(d g_0)\) only there. Its two exact equations after dividing the true common factors are
\[
 \varkappa_e t_1 f+A_e\equiv0\pmod{c|J_1|},\qquad
 J_1't_1 f+K_0\equiv0\pmod{t_2|J_1|}.
\]
The second has its genuine unique \(f_a=-K_0\overline{t_1J_1'}\pmod{t_2|J_1|}\) if the usual \(t_1\nmid J,t_2\nmid J'\) and primitive J-pair gates pass. Reduction mod \(|J_1|\) gives the first there by \((k_0,J_1)=1\); the remaining c lift imposes \(f=f_a+t_2J_1 z\) with \(z\equiv-\gamma(\varkappa_e t_1 f_a+A_e)/J_1\pmod c\), where \(\gamma=\overline{\varkappa_e t_1t_2}\pmod c\). Consequently the exact arithmetic neutral phase is
\[
 e_{t_2 J_1}(\ell L_\gamma f_a)\ e\!\left(-\frac{\ell\gamma A_e}{cJ_1}\right),
 \qquad L_\gamma=(1-\gamma\varkappa_e t_1t_2)/c.
\]
At c=1 take \(\gamma=0,L_\gamma=1\). This does not alter the actual neutral prefactor \(1/(t_2 c|J_1|)\) or its Fourier centre.

Freeze the actual \(\varkappa_e\equiv\alpha\pmod c\), \((\alpha,c)=1\), so \(\gamma,L_\gamma\) are constant (for c=1 the single class). With the original digit lift \(D_\chi=\delta g_0,\ \beta=\overline{rs}\bmod D_\chi,\ L_\beta=(1-\beta rs)/D_\chi\), combine the true digit inverse part and the first neutral factor by CRT. In signed modulus \(s t_2 J_1\) their phase is
\[
 e_{s t_2 J_1}\big(-K_0\Theta\,\overline{r t_1 J_1'}\big),\qquad
       \Theta= d h b L_\beta t_1t_2+\ell L_\gamma r s.
\]
The additional neutral \(e(-\ell\gamma A_e/(cJ_1))\) is independent of the following integer changes; the genuine digit real phase remained in the shifted neutral f transform. Crucially \(\Theta\) is a fixed **nonzero integer** at fixed exterior labels and \(\alpha\): modulo s its first term is a unit since \(L_\beta\equiv(\delta g_0)^{-1}(s)\), h is a unit and all actual true prime cross labels are distinct. Modulo \(t_2\), \(L_\gamma\equiv c^{-1}(t_2)\), so \(t_2\mid\Theta\) iff \(t_2\mid\ell\). Neither assertion assumes J₁ is a unit at s or \(t_2\).

Now write \(\varkappa_e=\alpha+c n\), so \(x=J_1'=a+k n\) with \(a=J_1+k_0\alpha\). Let \(Q=s t_2|J_1|\), \(u=(k,Q)=(c,J_1)\), \(Q'=Q/u\), \(k'=k/u\). The true unit mask in n is exactly \((x,Q)=1\): it encodes the primitive J-pair, \(s\nmid J'\) finite root, and \(t_2\nmid J'\) neutral tag. The other digit/neutral unit gates give \(r,t_1\) units of Q at fixed J; all r,s,t₁,t₂ are distinct. Freezing also \(\alpha\) imposes the true \(e=(g_0,\varkappa)\), since primitivity of \(J_1,x\) gives \((J_1,\varkappa_e)=1\). Thus there is no fake full available unit set modulo Q. Write
\[
 A_Q=-\operatorname{sgn}(J_1)K_0\Theta\,\overline{r t_1}\pmod Q .
\]
The exact phase to complete is \(e_Q(A_Q\overline{x})\) on that actual affine congruence.

The real smooth n test has scale \(L_n\asymp J_0/(G g_0)\). Indeed \(\varkappa=e\alpha+g_0 n\) and \(J'=J+k\varkappa\); the true h₂ and W′ formulas from the balanced chart then have bounded fixed normalized derivatives. The signed neutral f Poisson had phase shift \(\ell_*\) and width \(dS/e\); both its shift \(\frac{dt_1t_2hb}{\delta e}(\beta-1/(rs))\) and uniform defining width depend on true exterior labels once J is fixed, not on n. Its \(\ell\)-dependent arch integral therefore retains the same genuine smooth derivatives after fixing h,ℓ,α (all explicit arithmetic phases were separated above). Do not move any additionally selected \(R_*\)/gcd/static ray mask through this Poisson. The actual n sequence is periodic mod Q′ on the arithmetic part; use exact progression Poisson with prefactor \(L_n/Q'\ll_*u/(GS^2)\), and Fourier length \(Q'/L_n\asymp GS^2/u\). For negative k the same congruence and real smooth derivative statements apply.

Choose a lift \(\overline{k'}\) modulo \(Q'\) that is also a unit of Q, possible by CRT at any primes of Q omitted by \(Q'\). The resulting genuine signed complete kernel is
\[
 C_\nu=e_Q(-\nu\overline{k'}a)\,\frac1u
 \sum_{\lambda\bmod u} e_u(-\lambda a)\,
 S_Q\!\left(\nu\overline{k'}+\lambda Q', A_Q\right).
\]
Indeed n mod \(Q'\) bijects with \(x\equiv a\pmod u\) mod Q, and \(e_{Q'}(\nu n)=e_Q(\nu\overline{k'}(x-a))\). Additive orthogonality imposes exactly the actual restricted class. For \(Q'=1\) choose any unit lift; the same identity holds. No inverse at a repeated prime was inferred by dividing the original complete unit sum.

## 2. Small effective nonzero \(\nu\) with both original frequencies present

Use the classical full composite Kloosterman Weil bound
\(|S_Q(A_1,A_2)|\ll_*Q^{1/2}(Q,A_1,A_2)^{1/2}\). This is on the actual completed sum at Q and retains the two true h/ℓ phases in \(A_Q\); it is not assuming independent local spectral sums. For any \(D_1\mid Q\), put \(D_0=(D_1,Q')\). At fixed \(\nu\), the congruence \(D_1\mid\nu\overline{k'}+\lambda Q'\) allows exactly \(uD_0/D_1\) of the normalized \(\lambda\bmod u\) iff \(D_0\mid\nu\). This uses \((\overline{k'},Q)=1\) and \(D_1/D_0\mid u\). Since \(\nu\ne0\), summing over the true multiples with \(0<|\nu|\le V_*/u\) yields
\[
 \sum_{0<|\nu|\le V_*/u}\frac1u
    \sum_{\lambda\bmod u}(Q,\nu\overline{k'}+\lambda Q')^{1/2}
       \ll_* V_*/u ,
\]
with no independent +1. This is the needed normalized restricted-coset average, also when \(J_1\) shares s or \(t_2\). If \(V_*/u<1\) the selected nonzero spectrum is empty.

Now the \(u\) from Poisson prefactor cancels this effective aperture. Hold the actual nonzero h range \(O(H_\flat)\). At fixed exterior \((t_1,t_2,r,s,h)\) the genuinely shifted neutral ℓ count in its arch interval is \(O_*(1+dS/e)\), including the harmless true endpoint; the tails are handled before the \(\nu\) selection, not by an unshifted \(\ell\)-bound. For each g₀ there are \(O(J_0/g_0)\) true nonzero J₁; the distinct α classes cost at most \(c=g_0/e\) once. Use the unchanged previous \(e/(dS^2)\) digit-neutral measure and \(Q^{1/2}\ll S\sqrt{J_0/g_0}\). Divisor-tag choices, actual smooth mode norms, and the true normalized k harmonic sum have their established subpower costs. Dividing by \(S W_0B_\varkappa\asymp SA_b\), \(J_0^2\asymp A_bG/S\), this gives the relative bound
\[
 \ll_*\frac{H_\flat V_*}{\sqrt{J_0}}\!
       \left(\frac1{e\sqrt{g_0}}+\frac1{dS\sqrt{g_0}}\right).
\]
The factor \(c\) from freezing α was included in this exact ratio. Thus \(H_\flat V_*\le\sqrt{J_0}A^{-.006000}\) gives a strict .001508 margin even Cauchy-paired with the other's crude norm and the conservative .001492 debt. For example all true h and \(V_*\le A^{.065700}\), or \(H_\flat\le A^{.006000}\) and \(V_*\le A^{.207300}\), pass using \(J_0\gg_*A^{.438768}\). This is a real signed bound for third Poisson modes with both original frequencies nonzero.

## 3. Exact third zero, including crossed primes at \(J_1\)

The same kernel at \(\nu=0\), after inverting x on the actual restricted class, is
\[
 C_0=\frac1u\sum_{\lambda\bmod u}
       e_u(-\lambda\overline a)\,c_Q(A_Q+\lambda Q').
\]
If \(a\) is nonunit mod u the original class is empty. In fact the true α unit and \(u\mid J_1\) make a unit here. Using the divisor bound for Ramanujan and the same normalized \(\lambda\) count as above gives
\[
 |C_0|\ll_*\sum_{\substack{D_1\mid Q\\(D_1,Q')\mid A_Q}} (D_1,Q')
               \ll_* (Q',A_Q)
               \le (|J_1|,K_0\Theta)\,\big(1+t_2\,1_{t_2|\ell}\big).
\]
The last inequality uses s unit \(K_0\Theta\) and the exact \(t_2\) condition of §1, since \((t_2,\Theta)>1\) iff \(t_2\mid\ell\). It holds **also when \(J_1\) itself is divisible by s or \(t_2\)**, using \((t_2J_1,A)\le (J_1,A)(t_2,A)\) and \(Q'\mid Q\), not a false squarefree factorization.

At fixed \(k,g_0,e,d,\alpha,h,\ell,r,s,t_1,t_2\), \(K_0\Theta\) is the actual fixed **nonzero** integer independent of J₁. Summing that gcd over the nonzero \(J_1\) dyad costs \(O_*(J_0/g_0)\) by choosing divisors of the nonzero integer and then its true nonzero multiples; no free +1. Charge \(u\le c\) in the zero prefactor. The shifted ℓ interval of length \(O_*(dS/e)\) has weighted count \(O_*(S(1+d/e))\) with \(1+t_2 1_{t_2|\ell}\), including a possible endpoint when the interval is shorter than a \(t_2\) period. Its centre before J counting is the same fixed exterior one. Multiply the unchanged \(e/(d S^2)\), \(\alpha\) factor c, four true prime choices and \(h\) mass. The relative bound is
\[
 \ll_* \frac{H_\flat}{S J_0}\frac{c^2}{g_0}
                     (1+e/d)
       \ll_* \frac{H_\flat c}{S J_0}
       \ll_*G/J_0 .
\]
This is strictly small even with all actual h and shifted \(\ell\), since \(G\le A^{.028251+o(1)}\) and \(J_0\gg_* A^{.438768}\). The first two frequencies were not deleted or moved to box centres. The generic high third \(\nu\) spectrum on the exact shifted chart remains open.

[Exact restricted coset, integer numerator, and margin checker](check_478_uncut_common_two_address_third_poisson.py).
