# Full finite-b one-missing leading via the direct two-column ambient Fricke return

This treats the genuine one-missing **leading** branch of the original smooth-Fricke \(a_0=1\) sampled cusp, on the actual finite range \(1\le b\le A^{.0054}\), \((b,A)=1\). It acts at the ambient level \(b\mathcal L\), retaining **all** b-old vectors. No separate polynomial or geometric identification of a b-old Gram is needed. The old r-swap is performed before the new signed return. On this comparison the physical column costs \(\ll_\varepsilon A^{-.013670+\varepsilon}C^2(SK)^2\), and the exact synthetic Fricke replacement costs \(\ll_\varepsilon A^{-.602450+\varepsilon}C^2(SK)^2\) in its returned geometric term, with separately strict original old restorations. The actual all-four-retained new spectrum, and any wider theorem, are not estimated here.

In the formulas below \(C=NS,\ Q=S/b,\ P_*=PA^{o(1)}\) as in the original comparison; generic \(\ll_*\) allows subpower losses. The box is the same ambient one with \(K\ge\sqrt S\). Right label r is the original missing prime; \(\mathcal L\) is the product of the three genuinely retained distinct right primes and \(m=r\mathcal L\). All right primes are A- and b-units and exceed \(N\). The actual n remains nonzero and of size \(\ll_*F\), and the true k is right-unit.

## 1. The ambient primitive-at-\(\mathcal L\) projector and its exact restoration

At level \(b r\mathcal L\) decompose only at the exact right prime r by the genuine two raw r-degeneracy lifts from level \(b\mathcal L\). Leave the whole subspace primitive at each of the three named \(\mathcal L\)-primes, with no further splitting of the coprime b-old space. The r-old tensor factor has the true normalized \(\gamma_r=\sqrt r\lambda_g(r)/(r+1)\) inverse Gram entry. Both original indices are r-units, and \(W_{b r\mathcal L}\) swaps the two r-lifts while its complementary exact-divisor operator descends to the **full \(W_{b\mathcal L}\)** on the ambient \(b\mathcal L\) space. This is the r-degeneracy conjugation calculation of 295833ff; the two steps commute with the untouched local components at primes of b. It applies to an orthonormal basis of \(b\mathcal L\) that is simultaneous at unramified primes, including r, and includes all b-old vectors. Nothing assumes that a b-old vector is primitive at b or a scalar eigenvector for its local Fricke block.

The signed leading inverse Gram piece is \(-\sqrt r\,\lambda_g(r)/(r+1)^2\). Combining with the original geometric prefactor gives \(-QP_*\sqrt{b\mathcal L}\,r/(r+1)^2\) times the spectral insertion \(\lambda_g(r)\). Merge just that insertion into the second cusp column:
\[
  \lambda_g(r)\rho_{g,W_{b\mathcal L}}(Ak)=
                   \rho_{g,W_{b\mathcal L}}(rAk).
\]
This holds for the actual ambient vectors, not just full-new at b: unramified \(T_r\) commutes with the full \(W_{b\mathcal L}\) and \(r\nmid Ak\) on the true original coefficient (including the normalized synthetic right-unit column). No Hecke product joining the two indices, no new A-divisor labels, and no r-adic alteration of the actual k mask are used.

Restore the full \(b\mathcal L\) cuspidal basis and the continuous spectrum, **subtracting only the genuinely missing retained-prime components**. These corrections are covered by the original ≥2 missing-right-prime estimates of 06072385 and full continuous estimate of 216d5dec, with \(e=1\) and the same true opposite-cusp arch. To verify the interface, at a restored primitive form at least one named prime of \(\mathcal L\) is missing, so together with r the original primitive conductor omits at least two of the four. Undo the r insertion on its actual r-unit Ak to evaluate the correction in the original indices n,Ak. The r local coefficient now is the **leading** inverse Gram \(-\gamma_r/(r+1)\) rather than the exact cross \(-\gamma_r/((r+1)(1-\gamma_r^2))\); the original bounds use \(O(r^{-3/2+\theta})\) uniformly and apply to this smaller absolute local scalar as well. At each other genuinely missing right prime the original opposite cross-entry and original r-unit coordinates are unchanged. The arbitrary b-old block is exactly the one allowed in those proofs. The continuous family at \(b\mathcal L\) is missing every right prime of \(\mathcal L\) at its primitive inducing conductor, since a trivial-central-character Eisenstein inducing pair has square conductor and each right prime occurs once. Undoing r similarly leaves the exact primitive continuous Plancherel construction from 216d5dec with a leading r factor bounded by the same \(r^{-3/2}\). In both restorations the absolute coefficient energy remains \(O_*(S^4K^4)\), for the physical and the synthetic separately, and the *original* \(\phi\) inverse-spectral test is kept. Thus 06072385's quoted worst \(-.05119390625\) cuspidal restoration (even in the stronger \(/b^2\) target) and the strict continuous bound apply. We are reusing their absolute Gram estimates at the exact signed correction, not asserting that an arbitrary subset of their signed trace is bounded by monotonicity. No missing-b-prime block is restored merely because it is old at b: all b-old vectors were part of the original ambient projector unless also missing a retained \(\mathcal L\)-prime.

## 2. True two-column return and common arch

After this restoration use the full opposite cusp at level \(b\mathcal L\), with scaling \(W_{b\mathcal L}=\left(\begin{smallmatrix}0&-1/\sqrt{b\mathcal L}\\ \sqrt{b\mathcal L}&0\end{smallmatrix}\right)\). The matrix entry calculation of 316a2f3f gives the **literal** normalized kernel
\[
 \frac{S_v(n,rAk\,\overline{b\mathcal L})}{v\sqrt{b\mathcal L}},
       \qquad (v,b\mathcal L)=1 .
\]
Indeed for \(\gamma=\left(\begin{smallmatrix}a&\beta\\b\mathcal L c&v\end{smallmatrix}\right)\) the lower-left of \(\gamma W_{b\mathcal L}\) is \(v\sqrt{b\mathcal L}\) and \(-b\mathcal L\beta c\equiv1\bmod v\); the phase is \(e_v(n\beta-rAk c)\). Both signs and their genuine Maaß parity/holomorphic cases use the actual compactly supported original test. No cusp-width normalization at a different exact divisor is used.

The returned Bessel argument is
\(\sqrt{A|n r k|}/(v\sqrt{b\mathcal L})\), whereas the original is
\(\sqrt{A|nk|}/(d\sqrt{b r\mathcal L})\), with \(4\pi\) understood. They match identically with **\(d_{\rm real}=v/r\)**. Thus after the original real-mode decomposition and exact signed return, recombine the modes at this real point. The common arch then is
\[
   w_d(v/(Nr))\,\widehat W_h(nP_*r/v),\qquad v\asymp V=NS .
\]
The original signed k dyadic partition can be summed exactly, leaving its full previous physical cap or the literal synthetic sign bump, rather than a k-dependent approximation. All J n-dyads and all original signed k values are included; the original Schwartz n tails are negligible. The original \(\sqrt{b\mathcal L}\) in the leading scalar cancels the new cusp denominator, leaving \(QP_*r/(r+1)^2\cdot v^{-1}\) and a front of size \(P/(b v)\). No unscaled r multiplier at the level remains in a right table. Use four fixed disjoint prime colors and average over independent random labels to enforce exact original distinctness (probability \(4^{-4}\) on distinct ordered tuples, zero on a repeat).

## 3. Physical column: actual nonunit reduction and signed cubic

For the physical term keep \(qk=B_m\ne0\), \(q\asymp Q=S/b,\ (q,Am)=1\), the original four signed nonzero digit caps, and true p-unit tests. In the returned Kloosterman sum let \(g=(Ar,v)\), \(w=v/g\). Complete its first variable along each w-unit class, using inclusion-exclusion for the primes of \(g\) not already in w. Explicitly choose \(e\mid g,\ \mu(e)\ne0,\ (e,w)=1\), put the variable \(x=e x_1\), and sum the \(g/e\) lifts in \(x_1\) modulo \(v/e\). They force \(G=g/e\mid n\). This gives the exact formula
\[
 S_v(n,rAk\,\overline{b\mathcal L})
   =\sum_{\substack{e\mid g,\ (e,w)=1\\g/e\mid n}}
     \mu(e)\frac g e\,S_w\left((n/G)\overline e,\
                       (Ar/g)k\,\overline{b\mathcal L}\right).
\]
This only inverts at the indicated actual modulus. It uses no unit condition on original A or n at v. Since \(r\nmid nA\), if \(r\mid v\) then \(r\mid e\), \(r\parallel v\) and \(r\nmid w\); if \(r^2\mid v\) the exact sum is zero. Write
\[
   \epsilon=1_{r\mid v},\quad
   g=g_A r^\epsilon,\quad e=e_A r^\epsilon,\quad
   g_A=(A,v)=e_A G,\quad G\mid n,\quad n=G n_0,\quad A'=A/g_A .
\]
Thus \(g_A\mid A\), \(e_A\mid g_A\), and \((A',w)=1\); the last follows prime by prime from the full gcd \(g_A=(A,v)\). Both g-labels have only divisor-many choices in the fixed A. The actual n-range is \(J_0=J/G\); n\(_0\) need not be a w-unit. The sign is still its original signed value. Now \(w\asymp W=NS/(g_A S^\epsilon)\) and \(C_1\asymp QW=NS^{2-\epsilon}/(b g_A)\). On a nonempty stage \(J_0,W\gg1\) up to fixed constants. The factor \(g/e\) gives front \(P/(b e_A r^\epsilon w)\) after returning to the true signed scaling.

At each actual Kloosterman variable \(x_w\bmod w\) unit set
\[
       \Theta\equiv A' r^{2-\epsilon}\overline{b x_w}\pmod w.
\]
This is an exact bijection on w-units since \(A',r,b\) are w-units. Take the whole lift \(\theta\equiv\Theta\bmod w,\ \theta\bmod q w\), of weight \(1/q\). It satisfies
\[
  \frac1q\sum_{\theta\equiv\Theta(w)}
         e_{q w}(\theta B_m\overline m)
    =1_{q\mid B_m}\,e_w(\Theta k\overline m).
\]
Only the true m-units of q and w are used; q may share factors with w or b. The right phase is the actual second Kloosterman phase because \(m=r\mathcal L\). The first phase, after this change, is exactly \(e_w(A'n_0r^{2-2\epsilon}\overline{b e_A\Theta})\). The four digit phases separate as the original \(\prod_i e_{qw}(u_i\theta\overline{p_i})\). This uses the original q gate and produces no unpooled arithmetic loss. The folded scalar now is \(O_*(P/(b e_A S^\epsilon q w))\).

For \(d=(\theta,q)\), automatically \((d,w)=1\); put \(\theta=d x,\ q'=q/d,\ c'=q'w\). This is a bijection to the actual units modulo that reduced \(c'\) for the d-stratum. The three other prime tables are the common original inverse sums on \(c'\); the fourth marked atom has the actual phase \(e_w(A'n_0r^{2-2\epsilon}\overline{b e_A d x})\) with the n\(_0\)-sum inside its sign. Prime p in a right role dividing removed d but not \(c'\) is still excluded by the original \(p\nmid q w\). There are boundedly many such p for any original q (indeed at most one in an \(S\)-dyad since \(q\ll S\)). Exactly as in 6734913f subtract those single-prime slots before applying the common-table norm. Their absolute size is \(O(K)\); over \(O_*(C_1^2/D)\) positions of a d-dyad \(d\asymp D\), their \(2m\)-th contribution is absorbed by \((SK)^m\) times the same positions for \(m=2,3\). The marked r weight always keeps its original \(r\nmid q w\) gate. All arch factors not in the three right slots depend only on the fixed outer values and \((n_0,r)\), not their other right labels or x.

## 4. Actual counts, signed missing-atom square, and d-tail

In the positive square of the marked atom only, enlarge x from \(c'\)-units to all w-unit lifts \(x=x_0+w j,\ j\bmod q'\). Then the j sum is exactly \(q'1_{q'\mid u r'-u'r}\). With \(\ell=(u r'-u' r)/q'\), the remaining complete w sum is
\[
 S_w\left(A'\overline{b e_A d}\,
           (n_0 r^{2-2\epsilon}-n_0'r'^{2-2\epsilon}),\
                 \ell\,\overline{rr'}\right).
\]
This exact fiber completion works even at a shared prime of \(q',w\). For \(\ell\ne0\), Weil costs \(\ll_*\sqrt{w|\ell|}\), \(|\ell|\ll KS/q'\asymp K bD\). For each actual q', the positive q'-lock count is \(\ll_* S K^2(1+S/q')\): the common true digit gcd \(t=(u,q')=(u',q')\) gives \(O((K/t)^2)\) digit pairs, O(S) first r-labels, and a single second class modulo \(q'/t\) with \(O(1+St/q')\) points. The unit masks only reduce this count. For \(\ell=0\) the reduced rational unit digits force \(r=r',u=u'\). Then \(n_0=n_0'\) contributes the natural \(c' J_0 SK\) diagonal; \(n_0\ne n_0'\) gives a Ramanujan bound by \((w,n_0-n_0')\), as all displayed scalar factors are w-units. Summing over the true w-dyad gives \(\ll_*W\) per nonzero difference by divisor recovery. No n-unit presumption or \(A\)-unit assumption is made before the exact gcd reduction.

For \(d\asymp D\) the number \((q,w,d)\) of true position labels is \(\ll_* QW\asymp C_1\) by actual \(d\mid q\) divisor multiplicity. A fixed reduced \(c'=(q/d)w\) recovers the two factors divisor-wise and q is then \(d(c'/w)\), giving at most \(O_*(D)\) preimages. Thus the marked atom square is
\[
       \ll_* \frac{C_1^2}{D} J_0 SK
                 \left(1+\frac{J_0}{W}+E_D\right),\qquad
       E_D\ll_* \frac{J_0K^{3/2}}{\sqrt W}
                          \sqrt{bD}(1+bD).
\]
For the common cubic on the **true unit x** positions, pinned #573(1) with \(m=3\) at this reduced \(C_1/D\) gives \(\ll_* (C_1^2/D)(SK)^3(1+D^2\rho_6^2)\), with \(\rho_6=S^{5/2}\sqrt K/C_1\). Its fourth form for each slot has \(\rho_4=S^{3/2}\sqrt K/C_1\). Both use the stated true \(O_*(D)\) preimages and the deleted-slot estimate above; they are not claimed on the enlarged x domain of \(U\). The modulus-one exact class is handled separately below.

For \(D\le A^{.09}\), the resulting relative estimate from Cauchy is
\[
     \ll_* \mathcal B D^{-1}(1+D\rho_6)
                 (1+\sqrt{J_0/W}+\sqrt{E_D}),\qquad
       \mathcal B\ll_*
       \frac{F^{-1/2}}{b^2 g_A\sqrt G\,e_A S^{2\epsilon}} .
\]
Indeed the front is \(P/(b e_A S^\epsilon C_1)\), while the product root yields \((C_1^2/D)\sqrt{J_0}(SK)^2\) before the factors. Here \(J_0/W\ll_* J e_A S^\epsilon/(NS)\). In the nonzero-\(\ell\) factor,
\[
   \sqrt{E_D}\ll_*
      \frac{\sqrt J K^{3/4} g_A^{1/4} S^{\epsilon/4}}
                        {(NS)^{1/4}\sqrt G}\,(bD)^{3/4}.
\]
Below .09, \(D^{-1}D^{3/4}\le1\) and \(D^{3/4}\le A^{.0675}\) as needed. Since \(\rho_6=b g_A S^{1/2+\epsilon}\sqrt K/N\), even the floor-Weil product has \(b^{-1/4}\) and \(g_A^{1/4}/(G e_A)=g_A^{-3/4}\); all other b and A-divisor powers after combining are nonincreasing. Thus the six resulting factors are bounded by the same scales as in the physical b=1 signed-cubic proof: \(F^{-1/2}\), \(F^{-1/2}\sqrt{SK}/N\), \((NS)^{-1/2}\), \(\sqrt K/N^{3/2}\), \(K^{3/4}/(NS)^{1/4}\), and \(A^{.0675}K^{5/4}S^{1/4}/N^{5/4}\). The worst is \(F^{-1/2}\le A^{-.013670}\).

For \(D>A^{.09}\), use the marked pointwise \(O_*(J_0 S)\) at nonzero unit x and the three fourth moments (exactly the one-digit divisor bound of 316a2f3f, now at \(c'>1\)); Hölder uses the actual position count \(O_*(C_1^2/D)\). This gives relative
\[
  \ll_* \frac{\sqrt{S/K}}{b^2 g_A G e_A S^{2\epsilon}}\,
                     \left(D^{-1}+D^{1/2}\rho_4^{3/2}\right).
\]
The first term is \(\le A^{-.01495375}\). The second uses \(D\ll Q=S/b,\ \rho_4=b g_A S^\epsilon\sqrt K/(N\sqrt S)\), giving at most \(S^{1/4}K^{1/4}/N^{3/2}\) (the remaining \(b^{-1}g_A^{-1/2}S^{-\epsilon/2}\le1\)), exponent \(-.321720\) or better. On the literal \(c'=1\) case \(w=1,\ q'=1\), no nonzero representative bound is invoked: there is one reduced class, \(v=g_A r^\epsilon\), \(g_A S^\epsilon\asymp NS\). Bound the four right sums trivially by \((SK)^4\), n by \(J/G\), and sum the O(Q) q labels against the exact \(1/q\) front. The relative result is \(\ll_*K^2/(bN g_A S^\epsilon)\ll_*K^2/(bN^2 S)\). Finally \(g_A\mid A,\ e_A\mid g_A,\ G=g_A/e_A\); all associated sums are divisor-bounded. This proves the physical bound on the full original b range, with no complementary h/cofactor projector applied.

## 5. Direct synthetic replacement: simultaneous n and k Poisson

In the synthetic column keep exact \(M_m^\pm\), normalizer \(\mathcal Z_m^\pm\asymp T_0\), and the genuine smooth compact sign cap \(W_\pm(k/T_0)\), \(T_0\asymp bKS^2\), away from zero. As before \(\sum_m |M_m^\pm|\ll_* S^4K^4\) by actual \(q\mid B_m\ne0\) digit-divisor counting. The same ambient restoration above applies to synthetic because the true coefficient is right-unit, has the optimal pooled squared bound, and has the same original arch. After the r insertion has already been performed on those k-units the return is exactly the kernel in §2. Only now open \(1_{(k,m)=1}=\sum_{u\mid m,u\mid k}\mu(u)\) and write \(k=u j\). On nonempty sign support \(u\ll T_0<bKS^2 A^{o(1)}\ll S^3\); thus at most two true right primes can enter u. The normalized coefficient \(\tau\) supplies the actual factor \(1/\mathcal Z_m^\pm\), not a chosen flat weight.

Fix \(m,r,u\) and a genuine signed nonzero n dyad of length \(J\). In the ordinary \(S_v(n,r A u j\overline{b\mathcal L})\), unfold the unit variable \(x\bmod v\), retaining v at its actual \(\asymp NS\). Smooth Poisson in j at length \(T_0/u\) gives a signed integer h with exact
\[
   h\equiv r A u\,\overline{b\mathcal L x}\pmod v,\qquad
   |h|\ll_*1+ V u/T_0 ,
\]
and normalized size \(O_*(1/(u v))\), using \(T_0/\mathcal Z_m^\pm\asymp1\). The original smooth n cap \(\widehat W_h(nP_*r/v)\) and its fixed sign dyad, independent of j, give by n-Poisson the true small centered integer representative \(x_0\equiv x\bmod v\), \(|x_0|\ll_* V/J\) with weight \(O_*(J)\). Since \(V/J\gg1\), both signed bands and possible physical zero exclusions can be kept; \(x_0\bmod v\) is a unit, and tails are negligible by the genuine Schwartz derivatives. This exact linear Poisson pairing does not invert A or n at any stage, and permits every original A-nonunit v. For each finite h and centered x\(_0\), the simultaneous condition on v is
\[
               v\mid h\,x_0\,b\mathcal L-r A u .
\]
The integer on the right is **never zero**: \(r,A\) are units at every \(\mathcal L\)-prime, while u contains at most two of the three distinct \(\mathcal L\)-primes; the left term is divisible by all of \(\mathcal L\). This also handles h=0 and either signed argument. Thus each such integer recovers only divisor-many v (polynomial integer height), irrespective of dependence between the two smooth Poisson caps. The true signed prefactor on the fixed m,u is now bounded by
\[
 \ll_* \frac{P|M_m^\pm|}{b}\,
           \frac{J}{u V^2}
             (1+Vu/T_0)\,(V/J)
      \ll_* \frac{P|M_m^\pm|}{b}
                         \left(\frac1{uV}+\frac1{T_0}\right).
\]
This counts the full variable v after enforcing the true integer nonzero carrier; there is no additional independent v-count. Sum the finite u and the actual m coefficients. Dividing by \(C^2(SK)^2\) gives
\[
        \ll_* \frac{P K^2}{b N^2}
                       \left(\frac1{NS}+\frac1{T_0}\right)
                    \ll A^{-.602450+\varepsilon},
\]
using the enclosing original \(2h_K+q_*-3z-2\sigma
\le 3q_*-z-2\le-.602450\) and the separately smaller \(1/T_0\) term. This proof acts on the **original literal synthetic term** of the full finite-b signed return and does not rely on a b=1 Voronoi scope. It also doesn't remove a signed A-unit hole or reinsert an original physical \(Y=0\) sample.

Thus the physical and synthetic returned components and the true restoration corrections give the stated result for the whole finite-b one-missing **leading** branch only. The original projected full-new branch at all four right primes remains an independent unsolved term.

[Ambient lift, nonunit first-argument, synthetic determinant and corner checker](check_first_box_ell_fixed_index_ambient_all_b.js).
