# Spectator-weighted signed comparison after x-Poisson

This is a new **sufficient variance** for the all-active term of the [exact original whole q-fiber](FirstBoxFactoredEllOriginalWholeFiberGRH.md), with an explicit estimate of its fully equal term. It does not solve its distinct covariance, the whole sampled comparison, or the frozen first-box problem. It uses no right-response selector inside q or in the variance. The centered local corrections on the complete q-lift (including zero outputs) are already paid, with their genuine reciprocal real arch. Keep all original divisor and real dyads \(b,g,e,G,J,K\) and one fixed coloring. Freeze the original real Fourier modes; no role caps depend on q or on the subsequently Poisson-transformed coordinate at a fixed mode.

## 1. Exact split of the dual h at two actual spectator primes

Write \(P_s=p_3p_4\), \(R_s=p_1p_2\) for the spectator and active products, \(m=P_s R_s\), and \(Q=S/b\). These four distinct original right primes are all above w and units at \(A,b,e,q\) on their actual appearances. The global \(P\) in \(P_*,P,N,F=N/P\) is not the spectator product \(P_s\). Use the exact x-periodization with integer number of copies 1 of the previous note, and its per-slot Fourier recovery of the genuine real reciprocal phase. At one such mode let
\[
 d_p(v)=\sum_{u\equiv v\ (p),u\ne0}\psi_{i,p}(u/K),\qquad
 D_p(v)=d_p(v)-\frac{1_{v\ne0}}{p-1}\sum_u\psi_{i,p}(u/K).
\]
These are the **actual** local additive Fourier coefficients (normalized by p) of the multiplicative-Haar-centered right table at this mode. In particular \(D_p(0)=0,\ \|D_p\|_1\ll_*K,\ \|D_p\|_2^2\ll_*K\) in counting measure: the first bound is triangle plus the exact spread of the mean, and the second is the finite mean-removal contraction applied to \(d_p\). These inequalities retain both the local digit spike and its compensating harmonic term, with no hypothesis that the η support consists only of spikes.

Poisson in x modulo \(mw\) on the exact periodized lift. Its dual integer is \(h\), with scalar \(q\) after additive Fourier at the four right primes: \(qw/(mw)\) from Poisson times \(m\) from the normalized local sums. The true left factor, after inversion and scaling at w, is
\[
                 S_w(n_0,A'h\overline{be m}).
\]
The right slots are \(D_p(hq\,\overline{m/p})\). The common real transform is \(\widehat W(h q/m)\) at a fixed real mode. The actual support is \(|h|\ll_* m/Q\), by smooth decay; \(h=0\) vanishes exactly from the active digit factors. This calculation uses only actual prime-unit gates and the original \((x,w)=1\).

For each \(P_s,R_s\), write uniquely
\[
 h=R_s\eta+P_s k,\quad
 0\le\eta<P_s,\quad \eta\equiv h\overline{R_s}\pmod{P_s},\qquad
 k=\kappa_R+j,\quad \kappa_R=-\lfloor R_s\eta/P_s\rfloor .
\]
Put \(a_R=R_s\eta+P_s\kappa_R\in[0,P_s)\). The support of the actual real factor is \(|j|\ll_*S b\), since \(q(\eta/P_s+k/R_s)=q(a_R/P_s+j)/R_s\). Crucially the two spectator slots become
\[
        E_{P_s,q}(\eta)=\prod_{p\mid P_s}D_p(q\eta\,\overline{P_s/p}),
\]
independent of \(w,n_0,R_s,j\), and the active slots become
\[
        E_{R_s,q}(k)=\prod_{p\mid R_s}D_p(qk\,\overline{R_s/p}).
\]
The surviving left factor is exactly
\[
 S_w\!\left(n_0,\frac{A'}{be}
                      \left(\frac{\eta}{P_s}+\frac{\kappa_R+j}{R_s}\right)\right)
 \quad\text{with fractions interpreted modulo }w.
\]
The primes and caps of the spectator remain the original ones. The real weight uses the same original \(q,w,n_0,j,R_s,\eta\), not a support independent of \(R_s\).

## 2. A weighted variance that pools actual w,n, and R before Cauchy

Up to the fixed mode and exact bounded q weight, the linear expression is \(Q\sum_{P_s,q,\eta}E_{P_s,q}(\eta)L_{P_s,q,\eta}\), where \(L\) sums the active product, the displayed left factor, and its genuine weights over \(w,n_0,R_s,j\) **inside**, with front \(P_*/(e w)\) and the external \(\mu(e)\). Fix a convention to put the q weight into L (its modulus after dividing the true q by \(Q\) is bounded). Actual q-A, right m-units, \(G\mid n\), A/d gcd, and b,e w-units are retained. Treat ordered color roles as labels even if different orderings share a product (fixed bounded multiplicity).

Define the **positive** comparison
\[
 {\cal V}=\sum_{P_s,q,\eta}B_{P_s,q}(\eta)|L_{P_s,q,\eta}|^2,\qquad
 B_{P_s,q}(\eta)=|E_{P_s,q}(\eta)|.
\]
Cauchy gives \(Q(\sum B)^{1/2}{\cal V}^{1/2}\). By exact CRT on η at fixed true q units, \(\sum_\eta B\ll_*K^2\) (two actual \(\ell^1\) digit bounds, including their entire harmonic parts), so \(\sum_{P_s,q,\eta}B\ll_*S^2 Q K^2\). The exact sufficient variance target is
\[
 {\cal V}\ll_* \frac{A^{-.0108} C^4(SK)^4}{S^2 Q^3 K^2}.
\]
An unweighted η comparison or an absolute sum over the active \(R_s\) is not substituted.

## 3. Fully equal term and exact nonzero product compression

Let \({\cal V}_{\mathrm{eq}}\) denote the terms in the square with **all four** original labels \((w,n_0,R_s,j)\) equal. It is nonnegative. This says nothing about terms with only w equal, only R equal, or one shared prime. For fixed \(P_s,R_s\), use the bijection \((\eta,k)\leftrightarrow h\) above, and the **nonzero integer** \(\ell=qh\). The same right weight is exactly a product of the two spectator absolute coefficients at \(\ell\overline{R_s}\) and the two active squared coefficients at \(\ell\overline{P_s}\). The live support has \(0<|\ell|\ll_* P_s R_s\), and for fixed \(\ell\) all factorizations \((q,h)\) have divisor multiplicity. Thus, after the complete modulus \(P_sR_s\) sum (at most \(A^{o(1)}\) repeats in the effective arch),
\[
 \sum_{q,\eta,k}B_{P_s,q}(\eta)\,
               |E_{R_s,q}(k)|^2\,1_{|q(\eta/P_s+k/R_s)|\ll_*1}
 \ll_* \prod_{p\mid P_s}\|D_p\|_1
        \prod_{r\mid R_s}\|D_r\|_2^2
 \ll_* K^4 .
\]
Schwartz tails can equivalently be summed on dyadic ranges with the same divisor cost and their decaying weights. This is the **entire centered coefficient**, not replacing spectator η by a presumed sparse uniform tube. It applies through every spike/mean combination since the norms used above are of the exact coefficient.

For the same-label term the ordinary complete Kloosterman bound gives
\[
 |S_w(n_0,A'h\overline{be m})|^2\ll_* w(n_0,w).
\]
At nonzero \(n_0\asymp J_0=J/G\), the sum over \(w\asymp W\) of \(w(n_0,w)\) is \(\ll_* W^2\) by divisors of n₀; the n₀ count is \(O(J_0)\) on each nonempty genuine dyad. Multiplying by \((P_*/(eW))^2\) and at most \(O(S^4)\) combined spectator and active products yields
\[
 {\cal V}_{\rm eq}\ll_* S^4 K^4 P^2J_0/e^2.
\]
Its contribution to the Cauchy comparison, relative to \(C^2(SK)^2\), is
\[
 \ll_* \frac{P\sqrt{J_0}\, Q^{3/2}K}{e N^2 S}
 \ll_* \frac{K\sqrt S}{N\sqrt F\,b^{3/2}e\sqrt G}.
\]
The worst exponent before any b gain is \(\sigma+\tfrac32 q_*-\tfrac12 z-1\le-.001040\), **not** sufficient for \(-.0054\). At each actual b≥\(A^{.003}\) this diagonal estimate alone is strict (\(-.005540\)); in the original linear use with harmonic b weight on the square root of the sample bound, each such b-shell has \(B^{-3/4}A^{-.000520+\varepsilon}\) for this diagonal factor, at most \(A^{-.002770+\varepsilon}\) for \(B\ge A^{.003}\). This is not an unweighted b-sum of the diagonal relative sample bounds, and not an estimate of the residual cross. One can use \(\sqrt{{\cal V}}\le\sqrt{{\cal V}_{\rm eq}}+\sqrt{|{\cal V}-{\cal V}_{\rm eq}|}\) when eventually combining the two.

## 4. Exact same-w shifted cross, not a completion of its actual short j window

For same actual w, but possibly different \(n_0,n'_0,R_s,R'_s\), keep the **one common η**. If the two factors are shifted by \(j+s,j+s'\), completion in j at w, *when allowable*, has the exact normalized complete identity
\[
 \frac1w\sum_{j\bmod w}
  S_w(n_0,C_0(\eta/P_s+(\kappa_R+j+s)/R_s))
  \overline{S_w(n'_0,C_0(\eta/P_s+(\kappa_{R'}+j+s')/R'_s))}
 =S_w\!\left(n_0R'_s-n'_0R_s,\,
   C_0\,\frac{a_R-a_{R'}+P_s(s-s')}{P_s R_s R'_s}\right),
 \qquad C_0=A'/(be).
\]
Indeed j imposes \(R_s y=R'_s y'\) on the two true unit Kloosterman variables; set \(y=R'_s z,\ y'=R_s z\). This has the true centered residue difference \(a_R-a_{R'}\) with the actual η and both frozen residue classes. In the variance the j arch and \(D_R(q(\kappa_R+j))\) factors have not disappeared; neither completing the short j window with them nor completing distinct w,w′ follows from this identity. The hard unequal covariance, including its actual spectator-centered weights and finite residue differences, is explicitly left open.

[Exact CRT, centered coefficients, and same-w shifted kernel checks](check_first_box_ell_original_spectator_variance.js).
