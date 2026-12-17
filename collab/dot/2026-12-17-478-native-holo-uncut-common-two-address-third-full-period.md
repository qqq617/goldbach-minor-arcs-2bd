# #478 corrected all-c third Poisson completion: zero and a genuine small full-period frequency band

This corrects the \(c>1\) portion withdrawn from [the original third Poisson note](2026-12-17-478-native-holo-uncut-common-two-address-third-poisson.md). Maintain its true balanced arch, h and shifted \(\ell\) nonzero, original weight two, unit physical b, formal physical \(d=E=1\), original Hecke divisor one/no auxiliary/trivial terminal, actual inverse/forward \(\delta b<A^{.002000}\), true \((s,t_2)\)-unit root gates, both other prime gates, and the same \(S W_0 B_\varkappa\asymp S A_b\) widened normalization. The \(c=1\) prior proofs are unchanged. For \(c>1\), use a **new full-period frequency \(\nu\)** below, not the same spectral coordinate as any withdrawn smaller-period formula. The corrected full-bulk high spectrum is not estimated here.

## 1. The missing linear coefficient and exact completion

Continue the original notation \(g_0=(|J|,|J'|)\), \(e=(g_0,\varkappa)\), \(c=g_0/e\), \(k=c k_0\), \(J=g_0J_1\), \(J'=g_0J_1'\), \(de\mid A_b\), \(A_e=A_b/(de)\) and \(K_0=k_0 A_e\). These definitions are on passing true tags. Freeze \(\varkappa_e=\alpha\pmod c\), with \((\alpha,c)=1\), and put \(\varkappa_e=\alpha+c n\), \(J_1'=x=a+k n\), \(a=J_1+k_0\alpha\). Write \(D=r t_1,\ Q=s t_2|J_1|,\ \varsigma=\operatorname{sgn}J_1,\ u=(k,Q)=(c,J_1),\ Q'=Q/u,\ k'=k/u\). The actual right unit gate is exactly \((x,Q)=1\), and \((D,Q)=1\) from the opposite two true gates. One has \((a,u)=1\) since \((k_0,J_1)=1\) and \((\alpha,c)=1\). It is not asserted that a is a unit modulo Q or c.

The fixed \(\gamma=\overline{\alpha t_1t_2}\pmod c\) is chosen as in the original canonical lift; \(c=1\) takes \(\gamma=0,\alpha=0\). Define
\[
 L_\alpha=(1-\gamma\alpha t_1t_2)/c,\qquad
 L_\gamma(n)= L_\alpha-\gamma n t_1t_2 .
\]
Indeed \(L_\gamma(n)=(1-\gamma\varkappa_e t_1t_2)/c\). Consequently the completed inverse **does** depend on n in both arguments. With \(L_\beta\) unchanged from the original digit lift, set
\[
 \Theta_\alpha=d h b L_\beta t_1t_2+\ell L_\alpha rs,\qquad
 A_0=-\varsigma K_0\Theta_\alpha\overline D\pmod Q,
 \qquad B_0=\varsigma\,s t_2\ell\gamma K_0.
\]
Then the exact arithmetic factor of the third Poisson is
\[
          1_{(x,Q)=1}e_Q((A_0+B_0 n)\overline x).
\]
To check the slope, subtract the constant from \(d h bL_\beta t_1t_2+\ell L_\gamma(n)rs\). After multiplication by \(-\varsigma K_0\bar D\) the difference is \(\varsigma s t_2\ell\gamma K_0 n\); no division by a possibly nonunit factor is used. The additional \(e(-\ell\gamma A_e/(cJ_1))\) from the neutral lift is independent of n and is retained as an exterior phase.

The full arithmetic period Q always works. The unchanged smooth n scale is \(L_n\asymp J_0/(Gg_0)\), and the true Fourier prefactor is \(L_n/Q\), with natural absolute frequency scale \(Q/L_n\asymp GS^2\). Define
\[
 C_\nu=\sum_{\substack{n\bmod Q\\(a+kn,Q)=1}}
         e_Q(\nu n+(A_0+B_0 n)\overline{a+kn}).
\]
Group n by n modulo \(Q'\). The step \(Q'\) fixes \(x\bmod Q\); its sum over u shifts forces exactly
\[
               \nu\equiv -B_0 \bar a\pmod u.
\]
If this fails, \(C_\nu=0\). Otherwise the admissible \(n\bmod Q'\) correspond bijectively with \(x\bmod Q\) satisfying \(x\equiv a\pmod u\) and \((x,Q)=1\), with multiplicity u from the full period. Choose \(K'\) inverse to \(k'\pmod {Q'}\) and a unit at **every** prime of Q. Such a lift exists: at a prime omitted by \(Q'\) impose unit residue independently, and at each other prime the inverse is already a unit; this does not assert that \(k'\) is a unit modulo Q. The same convention applies when \(Q'=1\). For a lift \(x\pmod{uQ}\) write \(n\equiv K'(x-a)/u\pmod{Q'}\); replacing this n by a different representative modulo \(Q'\) has trivial phase on the passing residue. Then the exponent written at modulus \(uQ\) becomes
\[
  K'(B_0-\nu a)+\nu K'x+(uA_0-B_0K'a)\bar x .
\]
This equality uses the inverse of \(x\) in \(uQ\), always legitimate since the prime sets of \(Q,uQ\) agree, and is independent of which of the u lifts of x is used. Summing them absorbs the u multiplicity above. Additive orthogonality gives, on the exact passing class,
\[
 C_\nu=
 e_{uQ}\!\left(K'(B_0-\nu a)\right)\frac1u
 \sum_{\lambda\bmod u} e_u(-\lambda a)\,
 S_{uQ}\!\left(\nu K'+\lambda Q,uA_0-B_0K'a\right).
 \tag{1}
\]
For \(u=1\) this is one ordinary Kloosterman sum; at \(c=1\) also \(B_0=0\), and it agrees with the old supported formula verbatim. Both signs of \(J_1,k,\nu\) are included in the integer expressions.

The real arch has not changed: \(\varkappa=e\alpha+g_0 n\), \(J'=J+k\varkappa\) and the earlier h₂ and \(W'\) formulas provide the same normalized smooth n derivatives for the literal \(L_n\)-scale. The neutral \(\ell\) center remains \(\frac{dt_1t_2 h b}{\delta e}(\beta-1/(rs))\) and its width \(dS/e\) with the earlier bounded-profile Schwartz control. Neither the extra linear term nor the second Kloosterman index is inserted as a derivative of a real cutoff. The full Poisson uses the genuine smooth function and full period before any frequency cutoff.

## 2. Small true ν at the full period Q

Apply composite Weil to (1). For every \(D_1\mid uQ\), put \(D_0=(D_1,Q)\). The normalized \(\lambda\bmod u\) count on \(D_1\mid \nu K'+\lambda Q\) is \(D_0/D_1\) if \(D_0\mid\nu\) and zero otherwise. This uses \(D_1/D_0\mid u\) and the above unit lift \(K'\). Therefore
\[
 \sum_{0<|\nu|\le V_{\rm abs}}\frac1u
   \sum_{\lambda\bmod u}(uQ,\nu K'+\lambda Q)^{1/2}
   \ll_* V_{\rm abs}
\]
by counting **nonzero** \(D_0\)-multiples, with no additive endpoint. The upper bound may forget the passing residue after taking the actual Weil bound in (1). Together with the true \(L_n/Q\) prefactor this gives
\[
        \ll_* L_n Q^{-1/2}\sqrt u\, V_{\rm abs}.
\]
Thus set \(0<|\nu|\le V_*/\sqrt u\) in the full-period expansion. This selector is empty when its endpoint is below 1. It is a newly specified band, and for \(u>1\) is not an identification with the withdrawn frequency coordinate.

Use the unchanged digit-neutral \(e/(dS^2)\), \(Q^{1/2}\ll S\sqrt{J_0/g_0}\), \(J_1\) count \(O(J_0/g_0)\), actual α count at most \(c\), and each \(\ell\)-interval count \(O_*(1+dS/e)\). Outside these, sum true four prime tags, nonzero h aperture \(O(H_\flat)\), true harmonic k weight and divisor labels as before. The precise relative norm after dividing by \(S A_b\) is bounded by
\[
  \ll_* \frac{H_\flat V_*}{\sqrt{J_0}}
       \left(\frac1{e\sqrt{g_0}}+\frac1{dS\sqrt{g_0}}\right),
\]
using \(L_n/Q\asymp1/(GS^2)\), \(J_0^2\asymp A_bG/S\) and \(ec=g_0\). Thus \(H_\flat V_*\le\sqrt{J_0}A^{-.006000}\) strictly pays the term with .001508 overall margin even when paired with the crude norm. The same numerical examples \(V_*\le A^{.065700}\) for all true h, or \(V_*\le A^{.207300}\) for \(H_\flat\le A^{.006000}\), are valid for the **new** selector \(0<|\nu|\le V_*/\sqrt u\).

## 3. Exact zero, including locally nonunit a away from u

For \(\nu=0\) the passing condition is \(u\mid B_0\). On that passing class put \(b_0=B_0/u\) and \(\widetilde A=A_0-b_0K'a\pmod Q\). One can evaluate at modulus Q rather than uQ: for the actual \(x=a+kn\),
\[
 \frac{C_0}{u}=
 e_Q(b_0K')\,\frac1u\sum_{\lambda\bmod u}
    e_u(-\lambda\bar a)c_Q(\widetilde A+\lambda Q').
\]
Indeed \(b_0 K'(x-a)\equiv B_0 n\pmod Q\), and inverting actual unit x replaces the true class by \(x^{-1}\equiv\bar a\pmod u\). Only the latter inverse of a is used, including when a shares another prime of Q. Multiplying \(C_0/u\) by \(L_n/Q'\) gives the original full-period normalized zero. The same divisor-count of normalized λ and Ramanujan bound give \(|C_0/u|\ll_*(Q',\widetilde A)\).

Set the fixed integer
\[
       \Theta^\sharp=c\,d h b L_\beta t_1t_2+\ell rs .
\]
It is nonzero (a unit modulo s), since \(c,d,b,h,K_0,L_\beta,t_1,t_2\) are all s-units on the true tags. Using \(k'K'\equiv1\pmod{Q'}\), \(a\equiv k_0\alpha\pmod{|J_1|}\), and \(c L_\alpha+\gamma\alpha t_1t_2=1\), gives exactly
\[
     u D k'\widetilde A\equiv
             -\varsigma K_0 k_0\Theta^\sharp\pmod{|J_1|}.
\]
In this congruence \(u\mid B_0\) is essential and no inverse of a has been taken outside u. The left multiplier need not be a unit. Any divisor of \(|J_1|/u\) dividing \(\widetilde A\) thus divides the fixed nonzero right carrier. Also \(b_0\) is divisible by \(s t_2\) because \(u\) is prime to both, so \(\widetilde A\) is an s-unit and \(t_2\mid\widetilde A\) iff \(t_2\mid\ell\) (the old \(L_\alpha\bmod t_2\) is a unit). These statements remain valid if \(J_1\) shares a prime of \(s t_2\). Consequently
\[
 (Q',\widetilde A)\le
  (|J_1|,K_0 k_0\Theta^\sharp)
       (1+t_2\,1_{t_2\mid\ell}).
\]
At fixed exterior labels the carrier is genuinely independent of \(J_1\); signs do not change the gcd. Average by its divisors and actual nonzero multiples over \(J_1\). The \(\ell\)-mass with the displayed \(t_2\) weight is \(O_*(S(1+d/e))\) in the genuine shifted interval, including its real endpoint. With \(u\le c,\ L_n/Q'\asymp u/(GS^2)\) the full relative zero bound is
\[
 \ll_* \frac{H_\flat}{S J_0}\frac{c^2}{g_0}(1+e/d)
       \ll_*\frac{G}{J_0}.
\]
This restores an actual all-c zero proof; the entire argument uses the corrected phase and not the omitted linear term.

[Exact finite full-period, sign, unit and fixed-zero-carrier checks](check_478_uncut_common_two_address_third_full_period.py).
