# The whole same-w, same-q positive piece of the spectator variance

In the [original q-pooled spectator variance](FirstBoxFactoredEllOriginalSpectatorQPool.md), take **both q and the actual left modulus w equal**, with both active products and all other genuine labels allowed. This positive sector is strictly paid on the true small-g scope \(g\le A^{.00275}\), conditional on Dirichlet GRH. The proof uses an exact dual residue divisor \(a=(B,q)\) **after a physical return of the active histogram**; it is not the original q-fiber \(\delta\) split, and no result on one split is applied to the other. Unequal q or unequal left modulus are not estimated here. Any intersection with other already paid sectors must be handled in an exact disjoint ordering, not by projecting their proofs onto unrelated covariances.

Freeze the original left \(g,e,G,J,b,K\) dyads, fixed real Fourier modes and four colors, as in the parent. Write \(P_s\) for the spectator product, \(R\) for the active product. To avoid conflict with the left \(P_*\), only \(P_s\) denotes the spectator modulus. Both genuine left sums \((n_0,n_0')\) remain inside their actual \(J_0=J/G\) dyads. We will use \(J_0\ll_*F\ll w\) on this scope.

## 1. Exact t-Poisson and the original q scalar

At fixed actual \(w,q,P_s,s\), write \(c=q w\), \(C_w=A'\overline{be}\bmod w\), and let \(E_R(t)\) be the product of the two true active digit arrays of the parent, with right-prime exclusions and exact local means. The original coefficient in this block was \(P_*/(e w)\) times the literal \(q/Q\) and \(w_q(q/Q)\). Open the left kernel
\[
 S_w\!\left(n_0, C_w\,\frac{(\ell/q)}{P_sR}\right),\qquad
                   \ell=R s+P_s t,\quad q\mid\ell ,
\]
in genuine y-units. Partition t by \(v=(\ell/q)\overline{P_sR}\bmod w\). The true CRT condition is
\[
      t\equiv t_0=R(qv-s\,\overline{P_s}_{c})\pmod c .
\]
Use the displayed integer representative which is a multiple of R; it is legal also when q and w share primes. This requires only their genuine coprimality to the actual right \(P_s,R\), not \((q,w)=1\). In this class \(\ell/q\) is the original integer quotient before any modular operation.

At the fixed arch modes from the parent x-Poisson the t weight is \(\widehat{\mathcal W}(s/P_s+t/R)\) with the same compact smooth original-mode \(\mathcal W\) on its inverse transform. Exact Poisson in t along this AP gives
\[
 \sum_{t\equiv t_0(c)} E_R(t)\widehat{\mathcal W}(s/P_s+t/R)
   =\frac{R}{c}\sum_{B\in\mathbb Z}
       \widehat E_R(-B\bar c)\,\mathcal W(-B/c)
       e_w(B v)e_{P_s}(B s\bar c).
\]
Indeed with the normalized additive Fourier coefficient of \(E_R\) at \(a\bmod R\), the Poisson integer \(B=\ell_0 R-a c\) has \(a\equiv-B\bar c\bmod R\). The factor \(e(a t_0/R)\) equals 1 for the chosen \(t_0\). The translation of the real weight gives \(e(Bs/(P_s c))\), which combines with \(e_c(-Bs\overline{P_s})\) by reciprocity. This is a true phase identity and introduces no moving shift of an arch weight.

The normalized \(\widehat E_R\) factors by CRT; the factor R above is precisely the product normalization of the two active prime coefficients. Summing the two original active colors before any bound gives
\[
 \sum_R R\widehat E_R(-B\bar c)
       = Z_1^*(c,B) Z_2^*(c,B),\qquad
 Z_i^*(c,B)=\sum_{\substack{p\in{\cal P}_i\\p\nmid c}}
                        p\,\widehat D_p(-B\bar c).
\]
All fixed \(A,b\) exclusions are retained in the indicated color; disjoint colors ensure that there is no same-prime term hidden here. In particular the active tables do not depend on the chosen spectator product \(P_s\).

Now complete v using the actual y-unit Kloosterman factor. It gives \(w\,1_{B\equiv-C_w\bar y\ (w)}\), hence the true \((B,w)=1\) and \(y=-C_w\bar B\). Put
\[
 N_w^{-}(B)=\sum_{n_0\ne0}\xi_w(n_0)e_w(-C_w n_0\bar B).
\]
The exact original linear component is therefore
\[
 L_{P_s,s;q,w}=
 \frac{P_*\mu(e)}{e w Q}\, w_q(q/Q)
 \sum_{\substack{B\in\mathbb Z\\(B,w)=1}}
 \mathcal W(-B/c)Z_1^*(c,B)Z_2^*(c,B)\,
 N_w^{-}(B)\,e_{P_s}(B s\bar c).
\]
Indeed the \(w/c=1/q\) after v completion cancels the **actual** \(q/Q\), leaving \(1/Q\). Here \(B\) is a **dual address** from t-Poisson; B=0 is excluded by \(w>1,(B,w)=1\). The \(\mathcal W\) cap is compact in \(B/c\), with genuine modal envelopes. No \((B,q)=1\) has yet been imposed.

At every fixed \(c,B\),
\[
 p\widehat D_p(-B\bar c)=
 \sum_{u\ne0}\psi_{i,p}(u/K)e_p(uB\bar c)
             -\mu_p\bigl(p\,1_{p\mid B}-1\bigr).
\]
For nonzero \(B\) of polynomial size, the mean correction in each color is \(O_*(K)\): at \(p\mid B\) there are only divisor-many true p, elsewhere sum \(|\mu_p|\ll K/p\). Additive reciprocity on the main term gives its actual inverse-digit table at c with real factor \(e(uB/(pc))\). On the compact \(B/c\)-support it is separated by a common Fourier mode, with normalized derivative bounds and integrable mode costs. Thus at each genuine period scale the primitive right fourth of \(Z_i^*\) is bounded by the corresponding [#573](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md) fourth of the main caps plus \(O_*(C'^2 K^4)\). Its second moment has the corresponding #573 m=1 plus \(O_*(C'^2K^2)\), and its pointwise bound is \(O_*(S)\) by the original one-digit divisor argument plus this correction. These statements hold after any fixed deletions of right primes: the phase transformation has not replaced the actual cap.

## 2. Averaged spectator Schur on actual reduced lifts

In the positive same-q/same-w sector, split the exact dual \(a=(B,q)\) by Cauchy over the divisor labels of the **fixed q**; the multiplicity is \(A^{o(1)}\). Write \(B=a B'\), \(q=a q'\), \(c'=q'w\). Then \((a,w)=1\), \(B'\in U_{c'}\), and
\[
 B/c=B'/c',\qquad e_{P_s}(B s\bar c)=e_{P_s}(B's\overline{c'}),\qquad
 Z_i^*(c,B)=Z_i^*(c',B')
\]
with the extra true prime deletion \(p\mid a\) in the last table if present. Spectator \(P_s\) is an a-unit on its actual rows. The phases and caps apart from \(N_w^{-}(aB')\) and bounded \(w_q(aq'/Q)\) are identical across a when \(q',w,P_s,s\) are held fixed **and no p divides a**. For \(a\le A^{.154}\), every right prime exceeds a, so this fixed common table is genuine. The dimensional scalar is still \(P_*/(e w Q)\), not \(1/q'\).

At fixed \(w,q'\) and \(\beta\in U_w\), write \(B'=\beta+w t\) on the actual right B′ tube, of length \(t\ll q'\) from \(\mathcal W\)'s compact support. Set
\[
 F_{w,q',P_s,s}(\beta)=
 \sum_{\substack{B'\equiv\beta(w)\\(B',q')=1}}
      \mathcal W(-B'/c') Z_1^*(c',B')Z_2^*(c',B')
                                 e_{P_s}(B's\,\overline{c'}).
\]
This F is the same for every eligible small a, with exact true q′-units in B′. At fixed a in the large range it has the same formula with its fixed right exclusions; no other a-dependence is asserted in that range.

For a fixed \((w,q',\beta)\), average in **both** spectator primes before the Schur estimate. In the squared t sum, phase \(e_{P_s}(s j\overline{q'})\) with \(j=t-t'\) gives exact kernel
\[
 \sum_{P_s}\sum_{s\bmod P_s}|E_{P_s}(s)|\,e_{P_s}(s j\overline{q'})
 =\prod_{i=3,4}
       \left(\sum_{\substack{p\in{\cal P}_i\\(p,q'w)=1}}
                               p\,\widehat{|D_p|}(-j\overline{q'})\right).
\]
Fixed exclusions \(p\mid a\) may also be made on both sides. This follows by the true CRT \(s\mapsto s\overline{P_s/p}\), even on unit-orbit centered coefficients, and is not a bound after separately freezing \(P_s\). Use
\[
 p|\widehat{|D_p|}(k)|\ll_*\min(K,S/(1+|k|))
\]
from the genuine cyclic variation of the centered absolute digit. At any fixed integer j, for each centered k contributing at a true prime one has \(p\mid j+q' k\) with the displayed minus convention. If \(q'\nmid j\), the carrier is never zero and each prime sum costs \(O_*(S)\) by divisor recovery and summing the harmonic Fourier envelope. If \(q'\mid j\), there is at most one exact zero-carrier integer k; bound its whole prime sum by \(O(SK)\), the rest as before. Since \(|j|\ll q'\), there are \(O(1)\) such resonant j. Thus the **spectator-summed** row Schur bound is \(O_*(q' S^2+S^2K^2)=O_*(S^2K^2)\), using \(q'\ll S\) and \(K\ge\sqrt S\). Both original spectator factors, including their means, are in this kernel. Consequently
\[
 \sum_{P_s,s}|E_{P_s}(s)|\sum_{\beta\in U_w}|F_{w,q',P_s,s}(\beta)|^2
       \ll_* S^2K^2
            \sum_{B'\bmod c'}^{*}|\mathcal W(-B'/c') Z_1^* Z_2^*(c',B')|^2
\]
with the bounded number of original real B′ reps on the right (or their equivalent finite sum). No artificial projection or density of spectator s was used.

## 3. Small/middle actual a: one finite norm for all a (Dirichlet GRH)

At each fixed \(w,q',P_s,s\) and a shell \(a\asymp D\le A^{.154}\), the exact a-dependent linear factor is
\[
                  \sum_{x_w\in U_w} F_{w,q',P_s,s}(x_w)\, N_w^{-}(a x_w).
\]
The smooth original \(w_q(aq'/Q)\) can be bounded after squaring; the true \((a q',A)=1\), \(a\)-shell, and allowed q gates similarly restrict a **positive** sum of these squares. Since \(a\ll A^{.154}\ll w\) on the stated sample, completing a to units modulo w costs no multiplicity. The left phase here retains the exact \(a x_w\).

For multiplicative characters \(\chi\bmod w\) let \(\lambda_\chi=\sum_{y\in U_w}N_w^-(y)\bar\chi(y)\). Then
\[
 \sum_{a\bmod w}^{*}\left|\sum_{x_w}^{*}F(x_w)N_w^-(a x_w)\right|^2
       \le \max_\chi|\lambda_\chi|^2 \sum_{x_w}^{*}|F(x_w)|^2
\]
by complete finite multiplicative Parseval; inversion or conjugation of an input coordinate does not change its norm.

We prove \(\max_\chi|\lambda_\chi|\ll_\varepsilon A^\varepsilon\sqrt{wJ_0}\) under Dirichlet GRH. For a nonprincipal imprimitive \(\chi\) induced by primitive \(\chi_f\), set \(m_w=w/f\) and let \(r_0\) be the product of primes dividing w but not f. Inverting y in the left phase gives the genuine complete Gauss at nonzero \(-C_w n_0\). Inclusion–exclusion over the primes of \(r_0\) gives the exact formula
\[
 \sum_{y\bmod w}^{*}\chi(y)e_w(b_0 y)
 =\tau_f(\chi_f)\sum_{d\mid r_0}
       \mu(d)\chi_f(d)\,t_d\,1_{t_d\mid b_0}\,\overline{\chi_f}(b_0/t_d),
       \qquad t_d=m_w/d.
\]
Indeed in the d-term put \(y=d z\) and use \((d,f)=1\), which gives the **actual** \(\chi_f(d)\). Splitting \(z\bmod w/d\) into its f-class and \(t_d\) CRT-periodic lifts gives exactly the progression \(t_d\mid b_0\), even when \(f,t_d\) share factors. Here \(b_0=-C_w n_0\) and \(C_w\) is an original w-unit, so the progression is \(t_d\mid n_0\), not an unrestricted n sum. At fixed d, the primitive nonprincipal smooth sum in \(n_0/t_d\) is \(\ll_\varepsilon A^\varepsilon\sqrt{J_0/t_d}\) by Dirichlet GRH and Mellin inversion (no pole). If there is no nonzero integer in the dyad the term is empty; all real n modes have the actual scaled derivative bounds. Multiplying \(t_d\sqrt f\) gives \(\sqrt{wJ_0/d}\) and summing divisors is subpower. For the true principal character use \(\sum_{n_0\ne0}|\xi(n_0)c_w(n_0)|\ll_*J_0\) by the Ramanujan gcd divisor bound on its **nonzero** dyad; \(J_0\ll_*F\ll w\) here, so it is smaller than \(\sqrt{wJ_0}\). The principal contribution uses no GRH pole subtraction.

Thus the entire positive small-a sum at each fixed \(w,q',P_s,s\) costs \(wJ_0\sum|F|^2\), **without any D multiplicity**. Use the spectator Schur bound above, then two #573 m=2 right fourths on the actual \(B'\in U_{q'w}\) sample with divisor-many \((w,q')\) reps of \(c'=q'w\). At \(Q'=Q/D\), \(C'=Q'W\), the corrected right product norm is \(\ll_*((C')^2+S^3K)(SK)^2\). Consequently this part of the variance is at most
\[
 \ll_* \frac{P^2J_0 W}{e^2}\,S^4K^4
                   \bigl[D^{-2}+b^2 g^2 SK/N^2\bigr].
\]
Here the exact scalar \(P/(e w Q)\) was squared, and the positive true q′ and w sums were taken only after the same-a norm. The floor is \(\ll A^{-.110780+o(1)}\) on the genuine small-g scope, even at the original b range. In particular the former intermediate actual nonunit floor is not carried into the result. This is a dual B divisor in this positive norm, not the earlier original-x \(\delta\) bound.

## 4. Large a and all b

For \(a\ge A^{.154}\), retain each a separately. If a true spectator or active right prime divides a it was excluded by the original q gate; keep that fixed deletion in its color. Thus the same Schur calculation and primitive B′ right bounds apply at each a with genuine caps and no averaging of that deletion. The exact a-unit Parseval bound \(\sum_{x_w}^*|N_w^-(a x_w)|^2\ll_*wJ_0\) follows by inversion and additive Parseval in the actual short n₀ interval at this fixed w. Use it with ordinary Cauchy on each a (no common table across these larger a need be imposed). For the positive right product at scale \(C'=QW/a\), the pointwise \(O_*(S)\) on one factor and #573 m=1 on the other give \(O_*[S^2((C')^2+SK) SK]\), including the O(K) Haar corrections as above. Relative to the natural right norm \((QW)^2(SK)^2\), the sum over all true a in this tail is bounded by
\[
 \ll_* \frac{S}{K A^{.154}}+\frac{S^2 Q}{(QW)^2}
       =\frac{S}{K A^{.154}}+\frac{b g^2 S}{N^2}\ll 1 .
\]
Here \(a\ll Q\) in every true split. This avoids any low-arch or primitive moment hypothesis at a false modulus; #573 permits all \(C'\ge1\) (actual nonempty support).

Therefore the full same-q/same-w **positive** variance, all active products included, is \(\ll_*P^2J_0 W S^4K^4/e^2\) after the actual divisor and dyadic sums. Applying the original pooled-q front \(Q S K\) and normalizing by \(C^2(SK)^2\) gives
\[
           \ll_* \frac{K\sqrt W}{b e N\sqrt{F G}} .
\]
The correlated exponent is at most \(\sigma/2+3q_*/2-1\le-.0061575\). The b power is \(-1\), so even the unweighted sample-bound sum over b adds only a logarithm; the actual harmonic b-linear combination is also strict. All losses may be taken less than the .0007575 margin.

The proof uses no same-q assumption on another comparison, and no bound for remaining pairs with different q or different w. In particular \(a\)-completion is performed only **inside this positive same-q/same-w comparison**, after its exact dual-address readout.

[Exact t-Poisson phases, composite induced progression and corner checks](check_first_box_ell_original_same_w_q.js).
