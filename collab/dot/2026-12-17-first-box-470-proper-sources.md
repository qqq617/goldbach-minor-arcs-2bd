# First box, #470: proper spectral sources and the true newspace level-prime m axes

This is a reduction of the same #470/#471, U=XY comparison as [the equal-amplifier note](2026-12-17-first-box-470-equal-amplifier-hecke.md) and [the unequal-amplifier dual note](2026-12-17-first-box-470-unequal-amplifier-dual.md). No transfer to native J, the partner XY comparison, or the frozen theorem. The low Maaß proper-source split here is made **before** any of the dual m, b-character or short-T masks. The newspace level-prime m indicators below are in the actual two unequal-amplifier #468 dual rows, not imposed on a different comparison.

Use the same first-box closed frame and notation \(S,\delta,H_0,H_1,C',F_*,J,G,\alpha=.018,\theta=7/64\). The genuine different level primes are \(s,t\asymp S\), level \(Q=s t\) squarefree, trivial central character, and \(B=A g\) in the unequal-amplifier formula of [#439 §2](../codex/439-keeping-both-dilation-primes-inside-the-spectral-square.md). Here \((B,Q)=1\), since the true s,t do not divide A and \(g\ll F_*<\min(s,t)\). The general spectral prefactor before an extra saving is
\[
    \frac{F_*S^{3/2}H_1}{C'}(G/F_*)^{1-\theta}(J/S)^{1/2-\theta},
\]
whose undamped exponent is \(x+\frac52 y+d-1-\xi\le .000235\) with \(d=\log_A D,\ \xi=\log_A\delta\). All geometric caps, their mode bounds, and exact true g/Hecke divisor e are those already present in #439/#468. This note uses their analytic inputs, not an extension to arbitrary level coefficients or any new formalization.

## 1. Old Maaß first square: the correct layer ratio

In [#287(4)–(5)](../codex/287-the-spectral-bound-for-the-balanced-difference.md), as used in [#468 §2](../codex/468-summing-the-hecke-divisors-after-two-transforms.md), the first square is the sum of \(|R_{f|W_Q}^{(Q)}(B/e)|^2\) over actual positions and the original low spectral height, with \(e\mid B\). The full #468 bound does **not** separate the proper old sources in this square: it uses \(S^2(1+\sqrt{AF_*}/S^2)\). #471 only legitimizes the outer restricted projections, not a spectral source removal.

Let \(C_0\mid Q,\ C_0<Q\) be the actual primitive source level, and \(D_0=Q/C_0\). The old packet formula [#285(6)](../codex/285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md) bounds the sum of squares in this packet by the sum of its dilation squares with respective factor \(D/D_0,\ D\mid D_0\). This is the ratio of the normalization at level Q to the normalization at C_0: the embedding norm gains the index \([\Gamma_0(C_0):\Gamma_0(Q)]\ge D_0\), and a dilation has coefficient factor \(\sqrt D\) and vanishes off \(D\mid n\). At the required unit index \(n=B/e\) (not at the original Bessel argument), only \(D=1\) survives. Hence the squared packet gain is \(1/D_0=C_0/Q\). No first coefficient of an individual old basis vector is divided out. The level-Q \(W_Q\) commutes with the outside-level Hecke operators, preserves the entire packet (normalizers act within the fixed automorphic representation) and is unitary. Therefore summing over the low packet gives exactly the same squared evaluation norm at \(R_{f|W_Q}(n)\) as at \(R_f(n)\); all vectors of a packet have the same spectral height and the source restriction commutes with this cutoff.

Apply the original fixed-index estimate of #287(5), now at level \(C_0\). At each actual position the proper old contribution is
\[
 \ll_* \sum_{\substack{C_0\mid Q\\ C_0<Q}}
               \frac{C_0}{Q}\left(1+\frac{\sqrt{B/e}}{C_0}\right)
       \ll_* \frac1S+\frac{\sqrt{A F_*}}{S^2}.                     \tag{1}
\]
Count true \((g,s,t,e,I)\) as in #468 (for fixed distinct s,t the g's are divisors of their nonzero difference; e|B remains at each original position). The second square is positive and is bounded by the **unchanged whole #468 second estimate**; the old-source restriction can only decrease it. This accounts for the exact, entire proper-old low unit-j Maaß contribution in the unequal-amplifier chart. Its worst correlated normalized exponent is
\[
          \max_{\rm frame}
            \left[ x+\tfrac52 y+d-1-\xi+
             \tfrac12\max\{-y,\ \tfrac12(1+f-\alpha-\xi)-2y\}\right]
                       =-.002375 .
\]
This proof is not an arbitrary spectral mask on a signed m estimate. Subsequent narrow and marked bounds can be rerun on the full Q-new sources by simply restricting their original positive squares.

## 2. Other spectral types: actual j lift support

The original [#439 §2](../codex/439-keeping-both-dilation-primes-inside-the-spectral-square.md) and [#287 §2](../codex/287-the-spectral-bound-for-the-balanced-difference.md) handle continuous and holomorphic terms by two original spectral norms, with \(\lambda_f(B/e)\) bounded by the divisor bound under the genuine Deligne/Eisenstein normalization. This is **before** the low Maaß column change; no #438 estimate for holomorphic or continuous is required. Keep exactly their original \(j\sim J\ll_*S\) and \(k/e\) tables, both spectral signs and the same original high-tail truncation. The second square remains bounded by the same full two-sieve estimate. In the first square at the \(j\) cusp apply the old packet formula to the actual j array, not the unit-index simplification: some \(j\)'s are nonunits. For a dilation \(D\mid Q/C_0\) the \(j\)-column has parameter \(J/D\) and square norm \(O_*(J/D)\) if nonempty. The old \(W_Q\) is again unitary on the packet. After the standard source-level spectral large sieve, the first square for \(C_0<Q\) is at most
\[
  \ll_* \sum_{\substack{C_0\mid Q\\ C_0<Q}}
       \sum_{\substack{D\mid Q/C_0\\D\lesssim_* J}}
       \frac{D}{Q/C_0}\left(1+\frac{J}{D C_0}\right)\frac{J}{D}
        \ll_* J/S.                                                 \tag{2}
\]
For \(C_0=s\) or t the only D are 1 and the missing prime ∼S. For \(C_0=1\) the possibilities are 1,s,t,Q; the last is empty since \(J\ll_* S\ll Q\), and the D=1 term is \(O_*(J(1+J)/Q)\). This is why applying the unit-index packet bound blindly to every j is unnecessary. The Bessel differentiation budget and the difference-dyad factor are the same as #439; in particular \((S H_1)^{2\theta}/H_1\ll A^{-.07759296875+o(1)}\). The square-root gain \(S^{-1/2}\) from (2) gives worst relative exponent −.129790.

For trivial central character at squarefree \(Q\), a continuous primitive pair has characters \((\chi,\bar\chi)\) and source conductor \(\mathrm{cond}(\chi)\mathrm{cond}(\bar\chi)=\mathrm{cond}(\chi)^2\mid Q\). Thus its primitive source is necessarily level 1. This is the conductor of the **pair**, not of a squared character. Formula #285(6) explicitly includes the continuous oldpacket with the same spectral measure and layer ratio, so (2) pays the entire true continuous piece. It also pays all proper-old holomorphic sources, not the Q-new holomorphic piece. For the equal amplifier the same claim follows from #469 §2, which uses the very same original continuous and holomorphic estimate with its genuine \(k=a k_0\) energy envelope. The nonunit-j Maaß piece is already inherited from #439/#287; retaining their explicit \((A F_*)^\theta/\sqrt S\) factor gives strict exponent −.017160 at these corners. That latter fact is not a new payment.

## 3. Newspace level-prime m axes, in both true dual rows

After §1 take only genuine Q-new low Maaß forms. Separate the whole large-e/e_A pieces and old coordinate axes as in the previous unequal-amplifier note, with \(e_A\le A^{.00250}\) for the remaining transformed rows (or the stricter independent e_A cutoff if it is rerun first). At fixed true s,e and a fixed common mode, retain exactly the row 1 or row 2 coefficient \(b_I(m)=\mathcal C_I(m)\) and its square prefactor in (2) of the unequal-amplifier note. The two new masks are \(p\mid m,\ p=s\) or t. The actual \(T\ll_*A^{.00250} S^2 F/H\ll_*S^2\), since \(F/H=A^{-(2q-1)+o(1)}\). Thus both level primes cannot divide the same nonzero retained m (the truncated tails were already arbitrarily small). Apply these masks before any additional a,b or b-character splits if they are to be combined.

For a Q-new form of trivial central character and \(p\parallel Q\), the local newform representation is special, \(|\lambda_f(p)|=p^{-1/2}\), and
\[
   R_{f|W_t}^{(Q)}(p n)=\lambda_f(p)R_{f|W_t}^{(Q)}(n).
\]
This local Euler identity also holds when \(p\mid n\) and for signed n. The oldness exclusion is essential; on Q-new the normalized Atkin–Lehner simply acts by its scalar sign. At each **actual** t write \(m=p n\); the exact second coefficient is \(b_I(p n)\). The smooth j column is unchanged and still \((j,Q)=1\). The ordinary product large sieve [#287(7)] at this level gives
\[
 \sum_{f\ \mathrm{Q\!-\!new}}
 \left|\sum_{(j,Q)=1}F(j/J)\lambda_f(j)
             \sum_{p\mid m}b_I(m)R_{f|W_t}^{(Q)}(m)\right|^2
       \ll_* \frac{J}{p}\left(1+\frac{J T}{p Q}\right)
                            \sum_{p\mid m}|b_I(m)|^2 .             \tag{3}
\]
Because \(J\ll_*S,\ p\asymp S,\ T\ll_*S^2\), the factor in parentheses is bounded. Nothing about an \(m/p\) Voronoi cap is assumed; this is the exact Hecke shortening in the original second spectral norm. There is **no #438 widening** with a t-dependent column.

For \(p=s\), summing actual t and old divisor-level g/blocks at fixed s,e in (3) costs \(\ll_* J\|b_I\|_2^2\), a factor \(1/S\) relative to the original \(S J\|b_I\|_2^2\). For \(p=t\), use the still common pre-mask \(b_I(m)\): \(\sum_{t\mid m,\ t\sim S}\!1\ll_*\!1\) for nonzero m. Therefore the sum at fixed s,e is \(O_*((J/S)\|b_I\|_2^2)\), a factor \(1/S^2\). This argument takes the outer t total **after** the per-level (3), so it does not need a level-independent \(b_I(t n)\) array. Sum the disjoint I and fix the same actual e list as in #468. With the original row prefactors the arithmetic spacing coefficient is \(\ll e^{-1}U^{d_0}\min(K_i,1+L_i S/T)\), \(U=T/M_i\), with \(K_1=P^2R_0,L_1=P^2\), \(K_2=R_0,L_2=1\). The short interpolation \(P^2R_0^{-\omega}e^{-d_0}\) is a negative power. There is **no** \(1+T^2/S^3\) charge needed in (3). Thus the two marked relative second squares are respectively \(O_*(1/S)\) and \(O_*(1/S^2)\), after summing \(1/e\). Their worst actual relative W exponents are −.129790 and −.259815. The union of the two exact masks is disjoint on the retained m support.

These removals leave in the unequal-amplifier chart the true full Q-new low Maaß unit-j, dual m-unit \(s t\) comparison, with both the dense nonprincipal-at-b row and the top row-2 signed contribution unestimated. The Q-new holomorphic comparison is also not asserted here. The fixed-index, holomorphic large-sieve and newform input remain the cited written analytic inputs.

[Exact corner and old lift audit](check_first_box_470_proper_sources.py).