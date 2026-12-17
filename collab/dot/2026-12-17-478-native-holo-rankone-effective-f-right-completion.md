# #478 rank-one partial inverse row: exact right completion and effective f-conductor through .170

This estimate is in the **same equivalent partial-x row** as [d40d7d28](2026-12-17-478-native-holo-rankone-partial-x-poisson.md) and [the elementary .110 cut](2026-12-17-478-native-holo-rankone-small-f-conductor.md). Keep the restored formal d=E=1 source, original κ=2, **unit b, trivial terminal, no auxiliary, Hecke divisor 1**, four genuine distinct primes \(r,s,r',t\), and \(f\perp L=rsr't\), with the independently paid unit-axis exceptions restored or removed in precisely the parent order. Use the same scalar dyads \(X<A^{.002000}\), \(u+v^\sharp<.001000\) and \(A^{-.001000}\le\mu,\lambda\le A^{.001000}\). No claim on other Hankel dyads, arbitrary signed support, a pre-collapse hard \(q_b\) sector, or terminal/auxiliary analogues. Write
\[
    p=rs,\quad Q=tr',\quad L=pQ,\quad M=\mu Lp/Y,\quad
    N_v=\lambda LP_o/K,\quad R_x=L/M,\quad F_*=\sqrt{AMN_v}/L,\quad X=F_*/f.
\]
Select \(m=f/(f,A\gamma)\le A^{.170000}\), where \(\gamma=\ell Q+j p\) is the actual signed compact left frequency after partial x-Poisson. Keeping its p-unit digit and Q-unit neutral frequency gives \(\gamma\ne0\), \((\gamma,L)=1\), and \(|\gamma|\ll M\). This selection is made in the exact new row, independently of η and g. Higher m is the unresolved signed part in this chart.

## 1. Why the right arch permits exact integer η Poisson

The original mixed Poisson expression [§§3–4](2026-12-17-478-native-holo-mixed-aux-poisson.md) has linear signed dual arguments \(M\xi/(Lf)\), \(N_v\eta/(Lf)\); the actual two positive real integration variables have rescaled compact dyadic tests. The entire original \(J_1\) couples these real variables by \(4\pi X\sqrt{u_1v}\). Its normalized front is \(\sqrt{MN_v}/(Lf)=X/\sqrt A\). The factor \((u_1v)^{-1/2}\), if included in the test rather than the prefactor, is uniformly smooth on those two compact positive dyads. The exact four-leaf equality [double center §3](2026-12-17-478-native-holo-rankone-double-neutral.md) uses identical arguments and front at the passive terms. There is no separate η cutoff, and neither a hard \(\xi_0,\eta_0\) cutoff nor an x-dependent zero-carrier removal is kept after restoring the parent absolute errors. The only right residue conditions in [partial-x §1](2026-12-17-478-native-holo-rankone-partial-x-poisson.md) are \((\eta,f)=1\), \((\eta,st)=1\), \((\eta-\varepsilon fg,rr')=1\), with fixed original sign \(\varepsilon=\pm1\). In particular integer η and \((\eta_0,y)\) are in bijection after the f-unit restriction; no other dependence on the representative \(\eta_0\) is imposed. The first partial inversion exactly evaluates \(u_1=-\gamma/M\) (or reflects the two Fourier conventions). Thus, for a contributing left frequency and fixed \(f,g\), the arch remaining in η is exactly of the form
\[
 {R_x\over\sqrt A}\int_{\mathbb R} V_{f,\gamma,g}(v)
                         e(\eta v/T_\eta)\,dv,\qquad
         T_\eta=Lf/N_v.
\]
The original positive right dyad implies \(V\) is compact in a fixed \(0<c\le v\le C\), and may be complex. A reflected right phase changes the sign of the dual k below, not the estimates. The Bessel and original scalar factors now give the pointwise bound \(\|V\|_\infty\ll_* a(X)\), \(a(X)=\min(X^2,X^{1/2})\). This is literally \(X|J_1|\) at fixed \(u_1,v\), **not** the stationary v-integral bound used for the elementary .110 cut. Keep the complete kernel, including the literal \(\kappa=2\) leading part.

Sum the actual positive normalized g profile at \(g\asymp G\) with its \(O_*(1)\) absolute mass. At fixed g all compact real weights remain the original ones; no short g character or derivative hypothesis is needed for this first bound.

## 2. Exact right Poisson, all exact CRT and squarefree unit IE

Write \(a=(f,A\gamma)\), \(q=mL\) and \(n=A\gamma/a\). Then \(n\) is a signed q-unit: by the definition of a it is an m-unit, and \(A,\gamma,f\) are all units at L. Also \(a=f/m\) is unit L. The exact inverse phase reduces to \(e_q(-n\,\overline{\eta+c})\), where the **single** shift c is characterized by
\[
   c\equiv0\pmod{m s t}, \qquad c\equiv-\sigma f g\pmod{rr'}.
\]
Indeed the f residue of the original \(\eta_0+f B\) is \(\eta\), its st residue is \(\eta\), and its rr′ residue is \(\eta-\varepsilon fg\). This remains true after conductor reduction; no assumption that f is squarefree is used. All original four true-prime η unit conditions and the m units are now exactly \((\eta+c,q)=1\). To restore the rest of \((\eta,f)=1\), set \(f_{\perp m}=\prod_{\lambda_0\mid f,\ \lambda_0\nmid m}\lambda_0\) over distinct primes and use \(\sum_{d\mid f_{\perp m},\,d\mid\eta}\mu(d)\). Since \(f\perp L\), each such d is a q-unit. No IE over primes of m is needed or allowed twice. This d denotes an auxiliary unit-sieve divisor, not the original collapsed physical d.

At fixed f,γ,g and d, set \(\eta=d z\), \(z\in\mathbb Z\). Let \(W_g(t)=\int V_{f,\gamma,g}(v)e(t v)\,dv\) (and attach the true normalized g weight). This remains Schwartz at each fixed dyad; proof first uses the parent finite support/truncations and then takes its established smooth limits. For the complete residue condition \((dz+c,q)=1\), exact additive progression Poisson gives the η sum, with its previous \(R_x/\sqrt A\) front untouched, as
\[
  {T_\eta\over dq}\sum_{k\in\mathbb Z}
   V_{f,\gamma,g}\!\left({kT_\eta\over dq}\right)
    e_q(-k c\bar d)\,S_q(-n\bar d,k).
\]
To verify signs, \(W_g\) has Fourier transform \(V\) for the convention \(\widehat W(k)=\int W(t)e(-k t)dt\); progression Poisson uses \(e_q(k z_0)\). Translate the summation residue \(z_0\) by \(c\bar d\): the reciprocal coefficient becomes \(-n\bar d\), leaving \(e_q(-k c\bar d)\) with \(S_q(B,C)=\sum_{x\bmod q}^{*}e_q(B\bar x+C x)\). Consequently \(S_q\) is **independent of g**, including its possible prime-power factors; the entire g-phase under this sign convention is
\[
                   e_{rr'}\!\left(\varepsilon a g k\,\overline{d s t}\right).
\]
This follows from \(c=0\) on \(m s t\), the CRT factor \(\overline{m s t}\) on rr′, and \(f=a m\). Neither this inverse nor \(d\) needs to be fixed across different f choices. The complete Kloosterman bound is \(|S_q(-n\bar d,k)|\ll_* \sqrt q\), including arbitrary k sharing q, because the first argument is a q-unit. This is the classical composite Kloosterman bound in the same normalization as the parent mixed comparison.

The exact right compact test enforces \(k\ne0\) and \(|k|\ll K'=dq/T_\eta\), so there are \(O(K')\) indices with no additive +1; if \(C K'<1\) the sum is empty. This proves the endpoint and avoids applying stationary v bounds after exact v evaluation. Even dropping g cancellation, the factor \(T_\eta/(dq)\) exactly cancels this k count, producing \(O_*(a(X)\sqrt{mL})\) after removing the outer \(R_x/\sqrt A\). No extra η dyad mass or factor \((f,m)\) occurs; summing the d divisor weights costs only \(A^{o(1)}\). The same argument also covers the sign-reflected compact right cap.

## 3. Same normalization after right completion

Count \((\ell,j)\) with the original compact \(\gamma\) aperture in \(O(HM/p)\) ways for each fixed true prime tuple, because \(M/p\gg A^{.146087+o(1)}\). At fixed such γ and m, f is m times a divisor of the nonzero \(|A\gamma|\ll A^{1.446}\); there are divisor-level many actual f. This count comes before η,g,k and holds with their actual test on that f. The joint count multiplies by the genuine \(R_x/(H Q)\), giving \((MH/p)R_x/(H Q)=1\). The outer original \(\sqrt A\) cancels the inner arch \(\sqrt A\) once. As in the elementary selector, normalize by \(RA\sqrt{KY/A}\). There are \(O(S^4)\) free true prime choices. Put \(M_c=A^{.170000}\); since \(a(X)\le A^{.001000}\) on the stated physical dyads and \(\sum_{m\le M_c}\sqrt m\ll M_c^{3/2}\), the relative bound is
\[
 \ll_*\ \frac{S^4}{RA}\,\sqrt L\, A^{.001000} M_c^{3/2}.
\]
Using \(R=S^2/H\) and \(\sqrt L\asymp S^2\) this has exponent \(4\sigma+h_0-1+.256000\), whose exact maximum on the six independent ±5-millionth original intervals is \(-.005233\). There is no cutoff on η before the exact positive-right-hat inversion, and no loss from omitting or adding η=0 (excluded automatically by the untouched s-unit). The higher m remainder is not estimated here.

[Exact corner, CRT shift and signed residue checker](check_478_rankone_effective_f_right_completion.py).
