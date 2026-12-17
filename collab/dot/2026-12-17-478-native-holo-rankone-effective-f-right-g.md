# #478 completed rank-one right row: retain the g phase and extend the effective f-conductor through .190

Use the exact [right η completion](2026-12-17-478-native-holo-rankone-effective-f-right-completion.md) §§1–2 before taking any η, g, or k absolute value. The setup, sign choices and limits are **identical**: formal whole-source d=E=1, original κ2, unit b, trivial terminal, no auxiliary, Hecke divisor 1, true unit digit and right-axis conditions, \(f\perp L\), moderate two Hankel dyads, original \(u+v^\sharp<.001000\) and \(X<A^{.002000}\). Only the upper effective conductor is changed to \(m=f/(f,A\gamma)\le A^{.190000}\). The sequence in that exact Poisson step may vary with all actual fixed labels; there is no generic coefficient bound or cutoff on the original \(q_b\).

After the same legal scalar or real-mode separation as in [64155699 §Actual smooth g bound](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/64155699), the g weight at fixed \(u_1,v\), including the genuine \(1/g\), is supported at \(g\asymp G>0\). Its supremum and total variation are \(O_*(a(X)/G)\). The only extra real g arguments are the pre-existing compact smooth modes (including the bounded factor \(K/(gP_o)\) times the actual compact real argument); \(X,u_1,v\) do not depend on g after fixing the respective Fourier indices and scalar dyads. A fixed true hard endpoint has the same variation bound. After restoring the previously paid removals, there is no extra g-dependent arithmetic hole in this row: all \(\eta\)-dependent holes are retained as **local unit conditions** in the η completion. Fixed true prime g-units are automatic since \(G\ll S\). In particular we neither separate the same f inverse into independent residue variables nor use any GRH cancellation on a punctured g support.


## 1. Actual g improvement on the same completed η row

For fixed f,γ,d,k, the true g phase above has multiplier \(B=\varepsilon a\overline{dst}\) unit modulo \(P_o=rr'\). Partial summation with the actual smooth g column and its true \(1/g\) gives
\[
 \left|\sum_{g\asymp G} \omega_g V_{f,\gamma,g}\!
             \left({kT_\eta\over dq}\right)e_{P_o}(B g k)\right|
 \ll_*\ a(X)\min\left(1,{1\over G\|Bk/P_o\|}\right),
\]
where \(\omega_g\) denotes its normalized g factor if not included in V. Interpret zero distance by the first bound. This uses no GRH. The first norm and discrete variation are at fixed exact \(v=kT_\eta/(dq)\), not an estimate on coefficients changed after taking |g|. The two ε alternatives obey the same bound separately. On any full interval of length \(P_o\) in k the multiplier B permutes all residues; the sum of these bounds after removing \(a(X)\) is \(O_*(P_o/G)\) since \(G\ll P_o\). A single partial interval has that same upper bound and can also use its nonzero k count. Thus, over the genuine k interval, the normalized total including \(T_\eta/(dq)\) is at most
\[
 A^{o(1)}{a(X)\over G}
        \left(1+{T_\eta\over d m s t}\right).
\]
The g modulus period \(rr'\) was used **inside** the k count, at the same fixed labels as the Weil bound, and its +1 is retained as this second term. There is no length condition \(K'>rr'\). Put \(T_*=F_*L/N_v\), so \(T_\eta=T_*/X\). In the stated \(X<A^{.002000}\) interval, \(a(X)\le A^{.001000}\) and \(a(X)/X\le1\) for all \(X>0\). After the true g, the extra unit IE and the k completion, the remaining η/g factor therefore is
\[
  \ll_* {\sqrt{m L}\over G}
             \left(A^{.001000}+{T_*\over m st}\right).
\]
The first term alone without g cancellation was \(\sqrt{mL}A^{.001000}\); it gives the valid .170 cut independently. The second term above is the true cost of short k periods even in very small X dyads.

## 2. Same normalization and strict exact margins

Count \((\ell,j)\) using the original compact \(\gamma\) aperture: \(O(HM/p)\) at each true prime tuple, because \(M/p\gg A^{.146087+o(1)}\) on these physical dyads. For each such \(\gamma\ne0\) and fixed m, f is m times a positive divisor of the nonzero \(|A\gamma|\ll A^{1.446}\); hence only divisor-level many actual f. This comes before η,g,k and holds at the actual arch of that f. Multiply the joint bound by the exact \(R_x/(H Q)\): \((MH/p)R_x/(HQ)=1\). One outer \(\sqrt A\) cancels the arch \(\sqrt A\), and the remaining relative budget is the same \(RA\sqrt{KY/A}\) as in the elementary selector. Sum four free prime labels \(O(S^4)\), and then \(\sum_{m\le M_c}\sqrt m\ll M_c^{3/2}\), \(\sum_{m\le M_c}m^{-1/2}\ll M_c^{1/2}\). Thus:
\[
 \frac{S^4}{RA}
 \frac{\sqrt L}{G}\left(A^{.001000}M_c^{3/2}
                         +{T_*\over st}M_c^{1/2}\right).
\]
Here \(T_*\ll_*N A^{.001500}\) from the original physical comparison, \(R=S^2/H\), and \(G\ge F A^{-.001000+o(1)}\): in fact \(zK/(F S^2)=A^{-u}\), \(K\ll_*G S^2\), \(z\lesssim_*1\), and \(u<.001000\). With \(M_c=A^{.190000}\) the two exponents are bounded by
\[
  4\sigma+h_0-1-f_{\rm g}+.287000,\qquad
  2\sigma+h_0+\nu-1-f_{\rm g}+.097500 .
\]
The maximum corners are \(-.002464\), \(-.046740\), respectively. All corners use the original six independent ±5-millionth intervals, not rounded central exponents. This pays the genuine m≤A^.190 sector under the stated scope; no bound on the remaining ordinary larger-conductor packet follows.

[Exact corner and CRT/shift/period checker](check_478_rankone_effective_f_right_completion.py).
