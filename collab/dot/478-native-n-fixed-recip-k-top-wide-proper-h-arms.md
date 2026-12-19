# #478 reciprocal-k top: all wide unit modes in the three proper h-Ramanujan arms

This treats the **whole** unit \((m,n)\) mode expansion, without a short-mode cap, on the fresh ordinary raw-unit affine chart of [the joint Fourier comparison](478-native-n-fixed-recip-k-top-short-joint-fourier.md), using its exact equation (1). The true fixed even A, all actual tight dyads including \(0\le\eta\le.001300\), the smooth fixed-comparable \(j\asymp J\) dyad, good \(a,\delta\), and both k and \(\epsilon\) signs are unchanged. Assume \(A^{.020000}\le H\ll_*S\). In the exact h-Ramanujan expansion \(c_Q(B)=\sum_{d\mid Q}\mu(Q/d)d\,\mathbf1_{d\mid B}\), this pays the three proper arms \(d=1,r,p\), at least \(O_*(A^{-.013000})\), or \(O_*(A^{-.133000})\) on the additional original high-\(H\) range \(H\ge A^{.140800}\). The genuine \(d=Q\) leading signed term survives; its actual two-carrier form is recorded only as an identity. No restored unit cut is put into an older projective-centered kernel, and this does not estimate the remaining total wide Fourier sum.

## 1. Full mode reindex, signed phase, and exact unit inclusion-exclusion

As before \(Q=rp,\ T=t_1t_2,\ R'=rt_1,\ P'=pt_2,\ N=QT\), \(A'=A/(a\delta)\),
\[
 Z=kx+\epsilon j,\qquad (x,j)=1,\qquad (xjZ,N)=1 .
\]
Every true prime is an \(Ak\)-unit. This work starts on the original full raw-unit chart, not on a term with a geometric h/u or D/shifted-D selector. Retain the original finite Q-unit u measure exactly. The two true mode congruences from equation (1) there give a bijection from full residues \(m\bmod R',n\bmod P'\) to \(\lambda\bmod N\); both modes being units means precisely \((\lambda,N)=1\). The complete unit-mode contribution is therefore reindexed by actual positive \(\lambda\asymp V^*\), \((\lambda,N)=1\), with no x- or j-dependent arbitrary mode mask. In particular this reindexing needs the whole mode rectangle, not a cut in either residue.

Let \(\zeta\bmod jp\) be the unique solution of
\[
 \zeta r x\equiv A'\pmod j,\qquad \zeta r Z\equiv kA'\pmod p .
\]
These are actual units and \((j,p)=1\). Write \(\tau=\zeta/(jp)\) for an integer representative and \(C_\zeta=(\zeta r Z-kA')/(jp)\in\mathbb Z\), since the first relation also makes the numerator divisible by j. If \(\ell=(\lambda+jP'm+ZR'n)/N\) is the exact integer mode lock, the three reference phases of (1) combine to
\[
 e_j(A'\ell\bar x)\,e(-kA'n/(jP'))
   =e(\tau\lambda/T)\,e_{t_1}(\zeta m)\,e_{t_2}(C_\zeta n).
\]
To verify, use \(Y_0'\!=\!(ZY_0-kA')/j\) and \(Y_0\equiv A'\bar x\bmod j\) for the first equality. For the second, \(\tau jP'/T=\zeta/t_1\), \(\tau ZR'/T-kA'/(jP')=C_\zeta/t_2\), and \(\tau N/T=\zeta r/j\). At the two neutral primes the unique m,n classes are \(m\equiv-\lambda\overline{jP'}\bmod t_1,\ n\equiv-\lambda\overline{ZR'}\bmod t_2\).

In the actual \(d\)-arm of \(c_Q(\delta\lambda-\epsilon aTh)/Q\), remove the Q-unit condition on \(\lambda\) by the literal inclusion-exclusion
\(\mathbf1_{(\lambda,Q)=1}=\sum_{d'\mid Q}\mu(d')\mathbf1_{d'\mid\lambda}\), still keeping \((\lambda,T)=1\). These are complete sums of the corresponding affine terms, not a singular cusp or an earlier projector correction. If \((d,d')>1\) there are no contributions because \(h,a,T,\delta\) are actual units there. Otherwise put \(\lambda=d'M\); the original active Ramanujan condition is exactly
\[
 M\equiv\epsilon aT\,\overline{\delta d'}\,h\bmod d,\qquad (M,T)=1.
\]
Poisson in this actual list with period \(dT\). Write q for its signed frequency, and
\[
 D=dd',\qquad \Xi=D\zeta-q jp .
\]
The exact real Fourier argument in the genuine original compact right profile \(F_{j,k,x}\) is
\(-V^*\Xi/(D T jp)\) in the convention \(\widehat F(\xi)=\int F(t)e(-\xi t)\,dt\). Thus q has its actual **offset** \(q-D\tau\), not an independently completed q interval. The Poisson prefactor \(V^*/(D T)\) and old \(1/V^*\) cancel, and the original \(d/Q\) leaves \(1/(d' QT)\). CRT at d produces the genuine h phase \(e_d(\epsilon a q\,\overline{\delta d'}\,h)\), since the chosen M residue and \(\bar T_d\) cancel the T. The two t-residue sums are, exactly,
\[
 c_{t_1}(\Xi)\,c_{t_2}(DkA'-r Z\Xi).
\]
Indeed their arguments before unit multiplication are \(q\overline{d t_2}-d'\zeta\,\overline{jP'}\bmod t_1\), \(q\overline{d t_1}-d'C_\zeta\,\overline{ZR'}\bmod t_2\). Clearing units gives \(-\Xi\) and \(DkA'-rZ\Xi\) respectively. Thus, keeping the original signs \(\mu(Q/d)\mu(d')\), the exact expression for these switched rows is
\[
 \frac{\mu(Q/d)}{QT}
 \sum_{\substack{d'\mid Q\\(d,d')=1}}\frac{\mu(d')}{d'}
 \sum_{h,q}\omega_H(h)e_d(\epsilon a q\,\overline{\delta d'}h)
 \widehat F_{j,k,x}(-V^*\Xi/(D T jp))\,
 c_{t_1}(\Xi)c_{t_2}(DkA'-r Z\Xi).
 \tag{2}
\]
No \((d,d')\) factor, unweighted q completion or extra u sum is inserted. All \(a,\delta\) dependencies are retained, including the factor \(A'=A/(a\delta)\).

## 2. True real apertures and the two congruences of the reduced ordinate

On the bounded genuine \(j/J\) interval \(F_{j,k,x}(t)\) is the original normalized left Fourier integral at fixed positive \(t\). Its derivatives in t cost at most \(L_v\le A^{.000500}\) per derivative, and in the left box before that Fourier integral \(L_\beta\le A^{.000500}\). They are simultaneous: the t derivative hits the actual compact right profiles and the regenerated bounded-argument Bessel, not the left Fourier phase. The true integration in original \(C_{\rm old}\) has already supplied the common \(X_{\rm old}(1+D_0)^{-D_1}\) and harmonic envelope as in the parent. Arbitrary mixed integrations by parts therefore preserve the true translated x slit and give the natural q/ordinate aperture
\[
 |\Xi|\ll_* D J {\cal L},\qquad {\cal L}=A^{.002825},
\]
from \(V^*\gg_* S^3 A^{-.002275}\), \(T p\asymp_* S^3\), the \(L_v\) rate and one \(A^{.000050}\) tail margin. No arithmetic cutoff is differentiated. As in the parent, counting x before j uses its one shifted absolute \(A^{.002300}\) enlargement, with arbitrary tails. For \(d=1\) keep the original h sum \(O_*(H)\). For \(d>1\) apply exact smooth h Poisson in (2) at its real argument; it gives amplitude \(O_*(H)\) on actual signed integer lifts
\[
 \beta\equiv \epsilon a q\,\overline{\delta d'}\pmod d,\qquad
 |\beta|\ll_* (d/H) A^{.000050},
\]
with arbitrary tails. The fixed actual arch \(\widehat F\) is independent of h at this stage, since the sole h appearance after the Poisson in M is the displayed d-phase. No use of a parity or a nonnegative h profile is made. In particular, for the proper d=r,p arms the genuine number of \(\beta\)'s admits the common upper envelope \({\cal B}=A^{.000050}S/H\).

Write the squarefree \(D=r^\alpha p^\gamma\), \(\alpha,\gamma\in\{0,1\}\). The two exact congruences on \(\Xi\) are
\[
 \Xi r x\equiv D A'\pmod j,\qquad \Xi r Z\equiv D k A'\pmod p .
\]
They determine one class mod jp and are equivalent to the original integer q for each fixed remaining tuple. If \(\gamma=1\) then \(p\mid\Xi\) from the second congruence. Put \(\Xi=p^\gamma v\) and
\[
 D_2=r^{1-\alpha} Z v-kA',
 \quad v r x\equiv r^\alpha A'\pmod j,\quad
 |v|\ll_*r^\alpha J{\cal L}.
\]
If \(\gamma=0\) the p-congruence is \(p\mid D_2\); if \(\gamma=1\), do not impose this automatically. The two actual t Ramanujans become \(c_{t_1}(v)c_{t_2}(D_2)\) by clearing only true good units. For a fixed nonzero polynomial-height integer L, the absolute sum of \(|c_{t_i}(L)|\) over its genuine true primes of size S is \(O_*(S)\): the divisibility summands read a prime divisor of L and have size at most S; the other summands have absolute value one. This may be applied only once the relevant carrier is actually fixed.

## 3. The three proper d arms, and all zero carriers

For the generic case below take \(vD_2\ne0\). At fixed k,x,j,r and whichever indicated prelabels, v in its one class mod j has \(O_*(r^\alpha{\cal L})\) possibilities before any further exact congruence. In the following counts the t primes are counted only after their true two carriers are fixed.

* **\(d=1\).** If \(\gamma=0\), read p from the fixed nonzero \(D_2\). If \(\gamma=1\), take the true free p count against its original \(1/p\) in \(1/d'\). The \(r^\alpha\) v aperture cancels the \(r^{-\alpha}\) in \(1/d'\). The two t weights cost \(O_*(S^2)\), and r costs \(O_*(S)\). Thus after \(H/(QT)\) this is \(O_*({\cal L})\) for the fixed common k,x,j before their outer scalar budgets.

* **\(d=r,\ d'=p\).** Here \(\Xi=pv\), \(\alpha=\gamma=1\). The h-frequency residue is exactly \(a v+\epsilon\delta\beta j p\equiv0\bmod r\): reduce \(\Xi=-qjp\bmod r\), use \(q=\epsilon\delta d'\bar a\beta\bmod r\), and divide by the true r-unit p. Fix p, paid by \(1/p\), before counting the v class modulo jr. There are \(O_*({\cal L})\) points per \(\beta\). The \(\beta\) count is \(O_*({\cal B})\); \(H{\cal B}\ll_*S A^{.000050}\). Together with r and the two t weights this is \(O_*({\cal L} A^{.000050})\) as before.

* **\(d=r,\ d'=1\).** The same exact h residue \(r\mid a v+\epsilon\delta\beta j p\) now depends on p and cannot be used as an independent v progression before reading p. Put \(L=(a v+\epsilon\delta\beta j p)/r\). Then \(rLx\equiv aA'\bmod j\) and \(|L|\ll_*J A^{.001000}({\cal L}+|\beta|)\), retaining \(a,\delta\le A^{.001000}\). For fixed r,k,x,j,\(\beta\), count L in this one true j class, and only then read p from
\[
       p\mid r Z L-akA'.
\]
This follows by multiplying \(p\mid D_2=Zv-kA'\) by a and substituting; its carrier is nonzero since \(r\nmid akA'\). Having read p, recover the unique v and use its actual t carriers. There are \(O_*(A^{.001000}({\cal L}+|\beta|))\) L choices. Thus this is \(O_*(A^{.001050}({\cal L}+{\cal B}))\) on the same k,x,j scale. This is the only proper branch with the extra \({\cal B}\) aperture debt.

* **\(d=p,\ d'=1\) or r.** Here \(\gamma=1,\ d'=r^\alpha\). The h residue gives the exact additional p-readback
\[
      p\mid aD_2+\epsilon\delta\beta j r Z .
\]
Indeed \(v=r^\alpha\zeta-qj\), so \(r^\alpha D_2\equiv-qjrZ\bmod p\); insert \(q\equiv\epsilon\delta r^\alpha\bar a\beta\bmod p\). Fix \(\beta\) and the original \(r^\alpha{\cal L}\) v list, independent of p, and recover p from this carrier when nonzero. The \(r^\alpha\) factor pays \(1/d'\) exactly, and the \(\beta\) list is genuinely \(O_*({\cal B})\). Thus the result is \(O_*({\cal L} A^{.000050})\) as in the first active branch. The zero of its extra p-carrier is treated next, not assigned a divisor.

If \(v=0\) the exact j congruence gives \(j\mid A'\) since r is a j-unit; \(D_2=-kA'\ne0\). If \(D_2=0\), the case \(\alpha=0\) is impossible by the true r-unit of \(kA'\); otherwise \(Zv=kA'\), so Z divides \(kA'\) and at fixed k,x it fixes \(j=\epsilon(Z-kx)\) and v. If the extra carrier for \(d=p\) is zero, it implies \(Z\mid a k A'\); this again gives divisor-many j at fixed k,x, and v is determined at each fixed r,\(\beta\) by the displayed nonzero linear coefficient. These exhaust the zero carrier uses above (simultaneous \(v=D_2=0\) is impossible). On such cases all four primes can even be counted trivially, \(|c_{t_1}c_{t_2}|\ll_*S^2\), and the right side of (2) contributes at most \(O_*(S^3 A^{.000050})\) per divisor j and fixed outer x,k, by \(H{\cal B}\ll_*S A^{.000050}\). This is before the original outside scalar. Neither a prime divisor of zero nor an independent j interval is used.

The unestimated \(d=Q\) case is exact with \(d'=1\). Here \(D_2=Zv-kA'\) and the two true h-\(\beta\) reductions give
\[
 r\mid W,\qquad p\mid ZW-akA',\qquad W=a v+\epsilon\delta\beta j .
\]
They follow by the same integer congruence on \(p v=rp\zeta-qjp\) and the full \(\beta\bmod Q\) relation. The two t Ramanujans remain coupled to v and \(D_2\); \(\beta\) now has its true large \(Q/H\) aperture. This is structural only, not a bound on this leading d term.

## 4. Exact raw comparison and conservative margins

The outside \(B^*V^*/(P'j\sqrt{R'})\), both incoming Voronoi scalars, sign conventions, literal \(\Pi_B X_{\rm old}\), and actual k count are the unchanged top source. The raw v and u volumes are \(N/V^*\gg_* S A^{-.002275}\) and \(HU/Q\asymp1\). In (2) replace them only by the actual counts with sole \(1/(d'QT)\) and the exact h amplitude H; no \(1/V^*\) or \(H/Q\) is charged again. The generic bound in §3 relative to the raw real Y width is therefore \(\ll_* A^{.002275}A^{.001050}({\cal L}+{\cal B})/S\), with the .001 factor needed only in its named d=r arm. Including the existing .000750 raw envelope and single .002300 x enlargement gives
\[
 -\sigma+.009200,\qquad -\log_A H+.006425.
\]
For a zero carrier, compare the divisor j count and \(S^3 A^{.000050}\) to the actual \(J\,N/V^*\), with \(J\gg_*S^3 A^{-.005330}\); including those same outside reserves gives \(-\sigma+.010705\). At \(\sigma=.145000\), \(H\ge A^{.020000}\) the worst is \(-.013575\) before the stated .000575 fixed slack. At \(H\ge A^{.140800}\) the worst is \(-.134295\), allowing the larger high-H statement. Good a,\(\delta\) sum by their actual divisor costs, and harmonic and dyadic subdivisions are subpower with this slack.

All results concern the **same exact wide unit affine sum**. If a covered short rectangle is separately removed, its three proper d-terms are bounded in the earlier h-lattice comparison by the same literal absolute d estimates, so subtract those same terms, not a masked arbitrary spectrum or any older proper projective piece. There is no full sign result until the genuine \(d=Q\) term is addressed.

[Exact signed lift, unit restoration, Ramanujan and carrier checker](check_478_native_n_fixed_recip_k_top_wide_proper_h_arms.js).

Finite checks verify 16,576 exact compressed reference phases, 265,216 full unit-IE cases (94,208 overlap exclusions), 106,560 switched ordinates and both neutral Ramanujan phases, 426,240 h-CRT phases, 23,680 r-only, 23,680 p-only, and 11,840 both-active. They include 256 v-zero, 112 D₂-zero and 42 additional p-carrier zeros. The conservative actual H endpoint numerators are −54,300 and −537,180 over 4,000,000.