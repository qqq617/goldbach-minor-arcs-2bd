# #478 native ordinary b=1: linear reverse-D chart with exact neutral weights

**Exact linear reduction only; no generic signed estimate.** This is the original [matched full D-unit double return](478-relative-rotated-full-D-unit-neutral-factors.md), literal b=1 both-active outgoing chart, clean e=d₁=w=1 original H same-sign and divisor-one good Hecke. Its ordinary incoming C is the actual \(C\asymp C_*=\sqrt{AW_0V_D}/(Q\sqrt T)\), with fixed positive ratios, not the other outgoing modulus. The direct linear chart here is distinct from the held positive ξ Gram. In this linear chart the original true neutral weights are kept throughout and are not assumed to factor from the active prime data. The leading signed obstruction remains.

## 1. Native linear unit-hole restorations

Use \(Q=rp,T=t_1t_2,N=QT,R'=rt_1,P'=pt_2\), all four true primes distinct, Ak-unit. Before any new selection, the raw lattice has \((n,C)=1\), \(D_0=(n\xi-A)/C\), \(D_1=D_0+\epsilon k\xi\), \(n_1=n+\epsilon kC\), both active \(F_0=n+uD_0\equiv0(p)\), \(F_1=n_1+uD_1\equiv0(r)\), neutral \(t_2\mid n,t_1\mid n_1\), and the true h kernel \(Q^{-1}K_Q(u)\). The genuine original \((u,Q)=1\) and active root equations force \(D_0,p\) coprime and \(D_1,r\) coprime. At the neutral gates \(D_0\) is t₂-unit and \(D_1\) t₁-unit, by the determinant and A units. Both \(D_i\ne0\). To remove the u-unit test from the finite roots after restricting to these D-unit gates, count only the added u holes, not a projected signed spectrum. For any u satisfying the two active F gates the identities
\[
 \xi F_i-D_i J=A,\quad F_1-F_0=\epsilon k J,\quad J=C+u\xi
\]
force \(J\) to be a Q-unit and both \(F_i\ne0\), independently of u-unit. Also \(n,n_1\ne0\) because \((n_i,C)=1\) and ordinary \(C>1\). If \(p\mid u\) then \(p\mid n\), and if \(r\mid u\) then \(r\mid n_1\). At fixed n, ξ, \(C\mid n\xi-A\ne0\), and k choose that prime from the nonzero divisor carrier first, then use the actual progression \(u=0\bmod p\) or \(u=0\bmod r\). The original periodic h Poisson is unchanged: on its absolute aperture \(U\asymp(Q/H)A^{.000040}\) this costs \(O(1+U/S)\ll_*U/S\), including \(u=0\), and the h factor \(H/Q\) is the original one. Read the opposite active prime from nonzero \(F_i\) and the neutral primes from \(n_i\). This gives a strict \(S^{-1}\) relative saving even with all original small contour costs. Ordered union if needed. Only the actual finite gates above are used.

To ensure \(D_0\) is a unit also at r, if \(r\mid D_0\) read r first as a divisor of \(D_0\) after n, ξ, C, k, then \(D_1\) is r-unit and the original congruence reads \(u=-n_1\overline{D_1}\bmod r\), one true progression of the same size. This has the same strictly paid linear cost. For \(t_1\mid D_0\), fix nonzero \(D_0,\xi\) and put \(g=(D_0,\xi)\mid A\), choose t₁ from the nonzero D₀ divisors. The exact \((n,C)\) affine progression for \(n\xi-CD_0=A\) has n-step \(D_0/g\), C-step \(\xi/g\), hence n₁-step \(D_1/g\), t₁-unit. The t₁ condition shortens the n list to \(O(1+N_a g/(|D_0|S))\) on common Fourier apertures \(N_a\) and \(\Xi\). Sum nonzero ξ multiples of g and actual D₀ multiples of g, then divisor-many g. The result is at most \(O_*(N_a\Xi/S+\Xi D_{\max})\), since \(N_a\Xi\) is the nominal A, while \(D_{\max}/N_a\asymp Q/V_D\) up to the original .000200 Fourier caps and tight scale, i.e. \(\ll_* S^{-1}A^{.000700}\). The genuine endpoint \(+1\) is therefore harmless. Afterwards all other prime readbacks and the h support are original. The case ξ=0 separately has \(C\mid A\), one ξ rather than the polynomial length \(\Xi\), and retains the nonzero readbacks. These are strictly paid linear errors in this original comparison, not restrictions of any later spectral norm. Thus the following reorganization legitimately assumes \(D_0\) is a unit at all four true primes, and uses the complete active u root with the forced \(D_1\)-unit conditions.

## 2. Exact linear common pole, retaining j and neutral labels

Write \(g=(D_0,\xi)\mid A,\ d=D_0/g\) signed, \(z=\xi/g,\ (d,z)=1\), \(D=|d|\), \(s_0=\operatorname{sgn} d\). The original primitive \((n,C)=1\) is exactly Möbius over \(f\mid(n,C)\mid A/g\), so substitute \(n=f n',C=fC'\) on each term and set \(A'=A/(gf)\). Then \(n'z-C'd=A'\), and both actual neutral flags are unchanged at n', \(n_1'=n'+\epsilon k C'\), since f is a unit at the four true primes. In the active roots use \(u=-f\overline g\,n'\bar d\bmod p\) and \(u=-f\bar g\,n_1'\overline{d+\epsilon k z}\bmod r\). Thus replace the h residue by the exact \(h^\#\equiv hf\bar g\bmod Q\) while preserving the original coefficient \(\omega_H(h)\). A least signed representative suffices. The original signed h values give distinct \(h^\#\) mod Q and each is a Q-unit: the [actual original smooth h source](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/9f261f0e) has \(0<|h|<\min(r,p)\), and f,g divide A on this chart. This is not a smooth replacement of h by a random new residue.

Take \(0\le n_*<D,\ n_*\equiv A'\bar z\bmod D\), and
\[
 x=n'/d=j+n_*/d,\qquad C'=zx-A'/d .
\]
Both actual neutral flags select one \(j=J_T\bmod T\):
\[
 J_T\equiv -n_*\,\bar d+\epsilon k A'\overline{d d_1}\,\iota_{t_1}\pmod T,
 \qquad d_1=d+\epsilon k z,\qquad \iota_{t_1}\equiv(1\bmod t_1,0\bmod t_2).
\]
Only the t₁-local value of \(1/d_1\) is used; its unit is forced by the original t₁ determinant, and is retained. The two active root phases, after p reciprocal, have exact real factor \(e(\epsilon h^\# x/Q)\), D-component \(e_D(-\epsilon s_0 A' h^\#\overline{Qz})\), and r-component \(e_r(-\epsilon A' h^\#\overline{pd}\ \overline{z+d\overline{\epsilon k}})\). The last uses the literal relation \(n_1'd-n'd_1=-\epsilon k A'\). No inverse at an unforced prime is used.

Now Poisson directly in the **actual shifted real x progression**, holding z, D,g,f and all prime modes fixed. If the incoming real x profile is \(F_z(x/L)\), where \(L\) is its chosen scale, the amplitude is \(L/T\), the Fourier test is \(\widehat F_z(L(\lambda/T-\epsilon h^\#/Q))\), and the residue phase is \(e(\lambda(J_T+n_*/d)/T)\). The real fraction \(e(\lambda n_*/(dT))\) cancels *exactly* against the real part of reciprocity of \(e_T(-\lambda n_*\,\overline d)\). The combined D phase is \(e_D(s_0 A'(\lambda\bar T-\epsilon h^\#\bar Q)\bar z)\). At t₁ the surviving term is \(e_{t_1}(A'\lambda\overline{t_2d}\,\overline{z+d\overline{\epsilon k}})\). Consequently with
\[
 \Delta=\lambda Q-\epsilon h^\#T,\qquad s=d\overline{\epsilon k}_{R'},\qquad c=D R',
\]
all finite phases give precisely
\[
 e_c\big(s_0 A' \Delta\,\overline{P'}\,\overline{z+s}\big),\qquad (z+s,c)=1 .
\]
Indeed CRT at D gives the D-component, at r \(\Delta\equiv-\epsilon h^\#T\), and at t₁ \(\Delta\equiv\lambda Q\). The c-unit is exactly the three used inverse conditions at D,r,t₁. The native \(\Delta\) never vanishes and is a Q-unit; t₁/t₂ marks of \(\Delta\) are exactly the corresponding \(\lambda\) marks. The map \((h,\lambda)\mapsto\Delta\) is injective on the actual h list because \(h^\#\) is injective modulo Q. Changing a lift \(h^\#\to h^\#+Qj_0\) and \(\lambda\to\lambda+\epsilon Tj_0\) leaves both \(\Delta\) and the full x hat unchanged.

The original joint compact m,v input and real C archive are retained through \(C=f(zx-A'/d)\), \(n=f d x\), \(\xi=g z\). The function after x Poisson is an actual **joint** function of z, \(\Delta/(QT)\), fixed prime ratios, k, D,g,f. It is not generally separable in these without a derivative argument. After Poisson on a genuine smooth z dyad of length \(\Xi'\), it gives the full joint Fourier profile with scalar \(\Xi'/c\), exterior \(e_{R'}(-s_0\ell\overline{\epsilon k})\), and
\[
 S_{D R'}(\ell,s_0 A'\Delta\,\overline{P'}).
\]
The positive sign of the first Poisson lock in the progression formula is the forward-hat convention; translating \(z+s\) gives the displayed negative exterior. The mixed gauge is exactly \(\infty,W_{P'}\infty\) at level N, geodesic \(D R'\sqrt{P'}\), by the same verified exact-divisor coset as the parent. Signs of \(d,\ell,\Delta\) are retained. There is no extra modulus cancellation and no assertion that the new profile is an old pure holomorphic test.

## 3. Natural sizes and open sign

In the actual near-equality dyads \(N_a=NC_*/W_0,\ \Xi=QC_*/V_D,\ N_a\Xi=A,\ D_*=A/C_*\), take \(D_0\asymp D_*,\ \xi\asymp\Xi\). Then \(L=(g/f) L_0,\ L_0=N_a/D_*\), \(\Xi'=\Xi/g\), as follows also from the exact real C change. The nominal ℓ length \(D R'/\Xi'=D_*R'/\Xi\) is independent of g and f. The Δ Fourier aperture is \(QT/L=(f/g)QT/L_0\); with the strict true original h list the counting norm squared is at most \(O_*(H(1+(f/g)T/L_0))\), not an automatic H². Near ordinary the combination of nominal \(\Pi_B/(A G)\), true four prime count, original \(1/Q\), real factors \(L/T,\ \Xi'\sqrt{P'}\) and \(A=D_* \Xi L_0\) leaves \(\Pi_B\sqrt{P'}/(f D_* G)\) before k. The \(f=g=1\) regular Deligne comparison with an actually audited common k pool would thus still be the original critical \(S^{7/2}/\sqrt{AG}\) at \(H\sim S\), positive about .00319 before real separation; real and exceptional Maaß need independent input. This ledger is diagnostic: the actual compact joint derivatives and signed spectral tails have not been budgeted for applying this formula, and no output selection is transferred to an older spectral cutoff. Standalone algebra has no requirement that A be a unit at D.

[Exact signed finite checker](check_478_original_b1_linear_reverse_D.js).
