# #478 full-D-unit primitive return: the zero-ξ axis cancels the new diagonal

This identifies the literal \(\xi=0\) part of the [full uncut original-D-unit primitive, divisor-one holomorphic return](478-relative-rotated-uncut-same-cusp-return.md), on its same tight natural \(W,V_D,N_1\) dyads. It uses the complete original signed h, true signed k and all original finite gates. Its exact value cancels the new same-cusp diagonal, term by term, and it is also independently small. There is no cutoff at small \((A,C)\), no transfer from the nonzero signed radial chart, and no assertion on the latter's small-\(gd\) spectrum or its compact C windows.

## 1. Exact inverse n comb, with its own phase signs

Keep \(C>0\). At the literal \(\xi=0\) one has \(C\mid A\) and \(D_0=D_1=-A/C\), both units at the four true primes. Thus the exact two neutral factors become \(1_{t_2\mid n}-1/t_2,\ 1_{t_1\mid n+\epsilon k C}-1/t_1\). The original primitive \((n,C)=1\) is expanded as \(\sum_{d\mid C}\mu(d)1_{d\mid n}\). Fix d, write \(n=d n'\), and note d is a unit at N. The n′ lattice has period N; each neutral mean is genuinely mean zero on its own digit. Consequently the finite n′ Fourier transform vanishes unless \((\ell,T)=1\), including the literal \(\ell=0\) case. On these remaining Fourier classes the finite transform can replace the two factors by their active hits, because their constant pieces vanish exactly. Before using the \(\xi=0\) fact \(D_0=D_1\), this reduction would not follow on every artificial passive row.

Let \(Q=rp,\ T=t_1t_2,\ N=QT,\ R'=rt_1,\ P'=pt_2\), as in the original full-D-unit comparison. At fixed original \(u\bmod Q\) unit, all four hits after the preceding recombination are the single CRT class
\[
 n'\equiv b_u=\overline d_N\bigl(-\epsilon k C\,\iota_{R'}
                                  +(A/C)u\,\iota_Q\bigr)\pmod N,\quad
 \iota_{R'}=P'\overline{P'}_{R'},\quad \iota_Q=T\overline T_Q .
\]
This is checked on each of the four primes: at p the requirement is \(n=(A/C)u\), at r it is \(n+\epsilon k C=(A/C)u\), and at the neutral sites it is the zero of the respective n or \(n_1\). True primes are units at C by \(C\mid A\), not by an artificial projection.

The literal forward Fourier argument is \(-W n/(NC)\). Thus the actual remaining n phase in the real integral is \(e(+W d n'x/(NC))\), with \(x=m/W\) in the original m-integral and no y Fourier phase. For any actual compact real profile \(F(x)\), the exact n′ comb gives
\[
 \sum_{n'\equiv b_u\ (N)}\int F(x)e(+W d n'x/(NC))\,dx
    =\frac{C}{W d}\sum_{\ell\in\mathbb Z}
          F\!\left(\frac{C\ell}{Wd}\right)e_N(+\ell b_u).
\]
This is ordinary additive Poisson with step \(Wd/C\). The true positive x support gives \(m=C\ell/d>0\), a positive integer since \(d\mid C\). Combining with the original \(1/C\) yields exactly \(1/(Wd)\), not an extra N or \(1/N\). The x test is at that \(m/W\); the absolutely convergent forward n-Fourier test justifies the calculation at each C.

The phase \(e_N(+\ell b_u)\) gives
\[
      e_{R'}(-\epsilon k m\overline{P'})\,
      e_Q(+\ell(A/C)\overline{dT}_Q\,u).
\]
The left phase is exactly the negative k atom of the nonzero signed radial return, not its conjugate. The original \(Q^{-1}\sum_{u\bmod Q}^*K_Q(u)\) therefore gives exactly
\[
 H_{C,d}(\ell)=\frac1Q\sum_h\omega_H(h)\,
             c_Q\bigl(\epsilon h-\ell(A/C)\overline{dT}_Q\bigr)
\]
with the same signed h and no added zero mode. Uniformly \(H_{C,d}(\ell)\ll_*1\): expand \(c_Q/Q\) as the product of the two prime-centered indicators, and each resulting h-progression hits \(O(1)\) times since the actual h span is \(O(S)\), the primes \(\asymp S\), and \(\omega_H\) is bounded. The signed Möbius coefficient is \(\mu(d)\) and the neutral \(\ell\) gate remains \(1_{(\ell,T)=1}\). All arithmetic conditions have been accounted for with their original finite measures.

## 2. The axis and the new diagonal agree before estimating either

In this axis set \(g=A/C\), and in the new diagonal of the nonzero signed radial expression set \(L=\ell>0\). These are mutually inverse labels: the \(\xi=0\) condition has exactly \(C\mid A\), and \(d\mid C\) becomes precisely \(d\mid A/g\). The reconstructed \(m=C\ell/d\) is exactly the new diagonal equality \(m=(A/(gd))L\). Conversely every diagonal label has this m, \(C=A/g\), and the same original compact m support. The true gate \((\ell,T)=1\) is exactly the diagonal's \((L,T)=1\), and its h coefficient is \(H_{g,d}(-L)\) in the same-cusp notation, with the same signed h and k. The axis geometric Bessel satisfies
\[
 \frac{\sqrt{A m V_D y}}{Q\sqrt T\,C}
           =\frac{\sqrt{(gL/d)V_D y}}{Q\sqrt T}.
\]
Thus its y-profile is the literal new diagonal Hankel integral, including the two initial Voronoi profiles. Their scalars are the same \(\mu(d)/(Wd)\) times the identical exterior factor and harmonic measure. There is no diagonal sign correction from the odd radial Bessel: the nonzero radial formula used \(-2\pi i^{1-\nu}=2\pi i^{-\kappa}\) to produce the entire normalized \(\Delta-1_{m=n}\) expression. Hence the literal \(\xi=0\) term is **plus** that explicit diagonal, which cancels the **minus** diagonal from the paired nonzero-\(\xi\) term. The original \(\xi=0\) arithmetic is not obtained by substituting \(\xi=0\) into a chart that divides by \(\xi\).

Consequently on the actual tight dyads (where the earlier \(C=0\) extension sample vanishes), the full uncut result is exactly the same-cusp **full Petersson** spectral row, not one with any untreated diagonal remainder. If retaining data where that \(C=0\) sample is present, keep its once-only subtraction separately as in the paired identity. This exact cancellation does not move any compact C multiplier through the nonzero radial transform.

## 3. A rapid original small-C tail, then a uniform absolute bound

Put \(C_*=\sqrt{A W V_D}/(Q\sqrt T)\). The actual remaining real test at \(m=C\ell/d\) is
\[
    \int \Psi_0(m/W,y)\,
         J_{\kappa-1}\!\left(4\pi (C_*/C)\sqrt{(m/W)y}\right)dy .
\]
Here \(\Psi_0\) is the original smooth compact positive joint test retaining the two first Voronoi profiles. The original \(\kappa\le A^{.000225}\) truncation and derivative envelope \(A^{.000500}\) per real y derivative are those of the matched full-D-unit return, at fixed exterior labels and m. At this \(\xi=0\) axis there is **no exponential y phase** that can balance the returned Bessel. Apply the self-adjoint y operator \(-\partial_y(y\partial_y)+(\kappa-1)^2/(4y)\) against the true compact y profile. Its eigenvalue on the displayed J is \(4\pi^2(C_*/C)^2(m/W)\); on the positive compact m/W interval that is \(\gg_*(C_*/C)^2\). Each application costs at most \(A^{.001000}\) before any desired fixed repetitions. Therefore \(C_*/C>A^{.001000}\) gives an arbitrary fixed-power tail, uniform across actual C divisors, even summing the polynomially many possible integer and exterior labels. Use any smooth enlargement around this threshold or leave that transition in the bound below. No asymmetric C weights or phase halves were removed.

For the rest, \(C\gg C_* A^{-.001000}\); the remaining real integral is \(O_*(1)\). At fixed C,d there are \(O(Wd/C)\) possible **nonzero positive** \(\ell\)'s, including the empty endpoint. After \(1/d\) the charge is \(O(W/C)\): do not add an artificial \(+1\). The two nested divisor sums are at divisor cost. The actual common prefactor after the outer true prime/k counts and the \(1/W\) above is \(O_*(N_1 M V_D/(J_B S^8))=O_*(N_1/(J_B S^2) A^{.000250})\), as recalculated in the [large-product annex](478-relative-rotated-uncut-large-d.md). Thus the relative contribution, before the harmless harmonic/divisor costs, is
\[
          O_*\!\left(\frac{S^4}{J_B C}\,A^{.000500}\right).
\]
Indeed \(N_1 W\le S^6 A^{.000250}\). The physical comparison uses the **actual** \(J_B=\sqrt{AMV}/(S^3B)\) and hence
\[
 J_B C_*=\frac{A}{B}
     \sqrt{W V/S^6}\sqrt{M V_D/(Q^2T)}.
\]
Using both tight lower W and \(V_D\) dyads and \(N_1/V\le A^{.000225}\), its reciprocal costs at most \(B A^{-1+.0003625}\). Incorporating the C threshold .001000, fixed harmonic allowance .001000, and aggregate freely small loss .000500 gives
\[
       -1+4(.147655)+.000500+.0003625+.001000+.001000+.000500
          =-.4060175 .
\]
Since the original B is bounded, one may retain a conservative strict \(-.405000\). This also independently pays the axis, or equivalently its equal diagonal, if either is displayed separately. It is not necessary to use this bound to combine the full uncut comparison.

[Independent exact CRT, neutral zeros, axis phase and normalization checker](check_478_relative_rotated_uncut_zero_xi.js).