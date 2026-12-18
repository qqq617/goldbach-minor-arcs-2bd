# Fixed-index opposite-cusp physical column: signed cubic completion at b=1

This estimates the **whole physical \(\beta_m\) part** of the genuine one-missing leading term at \(b=1\), using the smooth-Fricke \(a_0=1\) comparison and the **corrected** signed opposite-cusp return of b8b0453e. Its synthetic \(M_m\tau_m\) part is not estimated here. The remaining full-new, \(b>1\), and separate positive-square/quadratic-comparison terms are not touched. We do not impose any previous geometric conductor masks. For the original unresolved \(K\ge\sqrt S\) range this physical term, relative to \(C^2(SK)^2\) with \(C=NS\), is \(\ll_\varepsilon A^{-.013670+\varepsilon}\). Hereafter \(\ll_*\) allows subpower losses.

## 1. Actual Hecke divisions, signed cusp and exact common arch

Use original distinct four right roles, missing r, \(\mathcal L\) the product of the three remaining primes, \(m=r\mathcal L\), \(Q\asymp S\), and the genuine physical data
\[
  B_m=\sum_{i=1}^4 u_i m/p_i,\qquad
  qk=B_m\ne0,\quad q\asymp Q,\quad(q,Am)=1 .
\]
The exact original weights on every digit/right-prime pair and on q are kept. Each \(u_i\) is signed, nonzero, \(O(K)\) and has magnitude below its right prime. The original \(\beta_m\) is as in 862998a8. As in 295833ff the missing-r leading scalar is \(-QP_*\sqrt{\mathcal L}\,r/(r+1)^2\). The remaining \(\eta_\mathcal L\) sign stays at the **opposite** cusp; nothing is dropped by positivity. Apply the true \(\lambda_f(r)\) insertion at the original r-unit k, and the exact Hecke product/inverse of 8df79471 with the original fixed A-divisor labels. In one such linear term write
\[
 a_n=D_Av_n,\qquad a=D_Xv_k,\qquad
 n=a_nD_X n',\quad k=a k',\quad
 A'=\frac{A}{a_n v_k},\quad y=n'r k'.
\]
Here \(v_0=v_n v_k\), \(D_A=(D_*,A)\), \(D_X=D_*/D_A\), \((D_X,A/D_A)=1\), and the exact allocation on \(n'\), including \((n',v_k)=1\), is as in that Hecke expansion. All \(D_A,v_n,v_k\) and \(v_0\) choices are among divisors of the fixed A, with subpower costs. Treat \(D_X\ge1\) as its own actual integer in this proof: no positive replacement of \(\widetilde q=a q\) by unrelated composite levels is made before forming the signs. The true \(\widetilde q\mid B_m\), \(k'=B_m/\widetilde q\); \(a\le |k|\ll K S^2\) and \(D_X\le |n|\ll_* F<\min p_i\). Thus \((\widetilde q,m)=1\); the fixed factor \(v_k\) is A-supported and all right primes are A-units.

Use b8b0453e to restore the full exact opposite cusp at level \(\mathcal L\), subtracting its genuinely restored cuspidal old/continuous terms at strict cost. Its pooled \(\ell^2\) estimates are valid also for the physical column by itself; those restoration bounds can be applied on the original J,T dyads before summing. This proceeds with both original signs and with the respective Maaß, holomorphic and continuous transforms, as in b8b0453e. After exact re-Kuznetsov the physical integer modulus is denoted v, with \(v>0,\ (v,\mathcal L)=1\), and the geometrical width is \(v\sqrt{\mathcal L}\). The true Kloosterman kernel is \(S_v(A'\overline{\mathcal L},n'r k')\). Its external \(1/\sqrt{\mathcal L}\) cancels the original leading \(\sqrt{\mathcal L}\).

Here the arch is independent of \(\mathcal L\) and of \(k'\) **after exact recombination of the separated modes**, not by dropping a varying k cap. Indeed for each original arch dyad, the original and actual returned Bessel arguments are equal exactly when
\[
   \frac{4\pi\sqrt{A|nk|}}{d_{\rm real}\sqrt{r\mathcal L}}
     =\frac{4\pi\sqrt{A'|n'r k'|}}{v\sqrt{\mathcal L}},
   \qquad
   d_{\rm real}=\frac{v\,a_n a}{r},
   \qquad
   nP_*/d_{\rm real}=\frac{n'P_* r}{v v_k}.
\]
The fixed indices are nonzero throughout. The original extracted smooth compact modes, including the signed k dyadic partitions, are absolutely summable by the original real separation. After the exact geometric return apply their inverse expansion at this displayed \(d_{\rm real}\), so the literal arch becomes \(w_d(v a_n a/(N r))\,\widehat W_h(n'P_* r/(v v_k))\), together with the original normalized q-weight, signs, prime/digit caps and the bounded missing-r scalar. Summing the partition in \(k\) over **all original signed nonzero k** now gives one identically on its actual support; the two sign branches of the trace are combined only after the respective true same/opposite argument formulas. No other k mask is inserted. Keep instead the genuine n-length \(J\lesssim_* F\) and its actual smooth dyad. Thus the coefficient of the marked r atom can depend on \(n',r,q,v\), including the true fixed n-divisibility tags, but is independent of the other three right primes, their digits, and the subsequent Fourier coordinates. The n-range is \(n'\ll_* J/(a_n D_X)\). This accounts for **all** original J,T ranges (negligible Schwartz tails treated at the original stage), not just \(T\) at its upper corner.

The resulting front per term is \(QP_*r/(r+1)^2\cdot v^{-1}\), and \(Q/S\asymp1\). The actual scale is
\[
                    v\asymp V=\frac{NS}{a a_n}.
\]
Distinctness is imposed exactly by color separation: give the primes independent uniform colors in \(\{1,2,3,4\}\) and put position i in color i. A repeat has probability 0, an all-distinct ordered tuple probability \(4^{-4}\); average the bounded colored linear sums and restore this fixed constant. Hence within each estimate the four prime supports are disjoint with no right-label dependent selectors from another norm.

## 2. Exact right-prime/spectral-index nonunits and the common cubic table

For each actual \((n',r,v)\) let \(g=(n'r,v)\), \(w=v/g\). With \(A'\overline{\mathcal L}\) for the literal first argument, split the unit z variable of this Kloosterman sum by \(z\bmod w\). At primes entering \(v\) but not w, use the Möbius expansion on \(e\mid \operatorname{rad}(g),\ (e,w)=1,\ e\mid z\). For a fixed \(w\)-unit z-class, \(z=e z_1\) gives the class \(z_1\bmod w\) and \(g/e\) lifts; their sum forces \(G=g/e\mid A'\) because \(\mathcal L\) is a v-unit. The exact result is
\[
 S_v(A'\overline{\mathcal L},n'r k')
 =\sum_{\substack{e\mid g,\ \mu(e)\ne0\\(e,w)=1,\ G=g/e\mid A'}}
      \mu(e)\frac g e\,
            S_w\left((A'/G)\overline e\,\overline{\mathcal L},
                          (n'r/g)k'\right).
\]
Every inverse now is at its exact modulus w. This formula is valid at \(w=1\), with its unique class. If \(r\mid v\), then \(r\nmid n'A'\) (n' is short and the input A-unit), so \(r\mid g\) to exponent one and \(r\mid e\) is necessary for \(G\mid A'\); then \((e,w)=1\) forces \(r\parallel v\). In particular all original \(r^2\mid v\) terms vanish, rather than being treated as unit r. Write
\[
   \epsilon=1_{r\mid v},\qquad
   g=g_n r^\epsilon,\quad e=e_n r^\epsilon,\quad
   v=g_n r^\epsilon w,\quad
   n'=g_n n_0,\quad (n_0,w)=1,\quad
   g_n=e_nG,\quad G\mid A',\quad A''=A'/G .
\]
Here \(g_n=(n',v)\), \(r\nmid g_n\) and \(g_n\ll_* F\). Thus \(r\nmid w\) in both branches. These equations are both the forward and inverse parametrization with the original n-divisibility conditions kept in the atom. The scalar \(g/e\) cancels v down to \(1/(w e_n r^\epsilon)\); a factor \(S^{-\epsilon}\) can be taken outside with a bounded real r-weight. Set
\[
 W\asymp \frac{NS}{a a_n g_n S^\epsilon},\qquad
 C_1\asymp (\widetilde Q)W\asymp\frac{NS^{2-\epsilon}}{a_n g_n},
 \quad \widetilde Q=a Q,\qquad
 J_0\asymp \frac{J}{a_n D_X g_n}.
\]
An inhabited n-range has \(J_0\gg1\); all harmless real factors \(r/S\) in this modulus comparison remain in the atom weights.

At each fixed \(q,w,n_0,r\), change Kloosterman variable \(x=\mathcal L z\), \(z\bmod w\) a unit. Put \(\Theta=n_0 r^{2-\epsilon}\overline z\bmod w\), an exact bijective unit variable. Insert the whole additive fiber \(\theta\equiv\Theta\bmod w,\ \theta\bmod\widetilde q w\), with weight \(1/\widetilde q\). It gives identically
\[
 \frac1{\widetilde q}\sum_{\theta\equiv\Theta(w)}
        e_{\widetilde q w}(\theta B_m\overline m)
  =1_{\widetilde q\mid B_m}\,e_w(\Theta k'\overline m).
\]
This uses \(m\)-units but **no \((\widetilde q,w)=1\)** condition. The phase on the right is \(e_w(n_0r^{1-\epsilon}k'\overline{\mathcal L z})\), the actual second Kloosterman phase. The first becomes
\(e_w(A''n_0 r^{2-2\epsilon}\overline{e_n\Theta})\).
The four digit phases on the left are exactly separate inverse-prime phases \(e_{\widetilde q w}(u_i\theta\overline{p_i})\). The genuine original pair \((q,p_i)\) unit gate combines with \(w\)-unithood into \(p_i\nmid\widetilde q w\); fixed \(g_n,D_X\) are smaller than all right primes, \(v_k\mid A\), and the r label is disjoint from the other three colors. No additional varying prime selector remains in their three tables.

Split by the actual \(d=(\theta,\widetilde q)\). Because \(\theta\) is a w-unit, \(d\mid\widetilde q,\ (d,w)=1\). Then \(\theta=d x\), \(x\) is a unit modulo \(c'=(\widetilde q/d)w=q' w\), and this is a bijection of the corresponding original \(\theta\) stratum (the modulus-one class is literal). After this change, the three other prime sums are the common full inverse-projective tables
\[
     Z_i(c',x)=\sum_{p\ {\rm in\ role}\ i,\ p\nmid c'}
         \sum_{u\ne0}\psi_{i,p}(u/K)\,e_{c'}(u x\bar p),\quad 1\le i\le3 .
\]
Here a p possibly dividing the removed d but not c' must still be excluded by the original \(p\nmid\widetilde q w\). For a **fixed d**, delete these p by coefficient zero. For the actual dyadic d-average below, this d-dependent deletion is handled exactly as follows: \(d\mid\widetilde q=a q\) and \(a\) is a right-prime unit. Since \(q\asymp S\), at most a fixed number (indeed one for large A) of right primes can divide q. If such p divides d and not c', its row is deleted by \(Z_i(c',x)-B_{i,p}(c',x)\). A priori the single-slot term must be estimated at the same support; we give that estimate in §3. The missing-r atom always retains \(r\nmid\widetilde q w\), even when r would be a c'-unit. Original fixed \(A\)-prime deletions are fixed zero coefficients in every table.

After including the unchanged q-weight and the r weights, the fourth atom on this exact reduced stage is
\[
   U(c',x)=
      \sum_{\substack{n_0,\ r\ {\rm in\ its\ role}\\ (n_0,w)=1,\ r\nmid\widetilde q w}}
       \omega(n_0,r;q,w)\ B_{4,r}(c',x)
             e_w\!\left(A'' n_0 r^{2-2\epsilon}
                                    \overline{e_n d x}\right),
\]
where \(B_{4,r}=\sum_{u\ne0}\psi_{4,r}(u/K)e_{c'}(u x\bar r)\), and \(\omega\) is the original bounded arch and missing scalar after extracting \(S^{-1-\epsilon}\) there. In particular the n-sum is **inside** this signed fourth atom. The exact linear expression on the fixed labels is \(U Z_1 Z_2 Z_3\) over the true unit x, times \(O_*(P/(e_n S^\epsilon\widetilde q w))\), with the exact correction for the just-realized deleted p's. No n, r or original digit averaging was done before the phases in this display.

## 3. Signed fourth-atom square and common-table sixth/fourth bounds

Take the positive square of \(U\) over \(x\bmod c'\) and enlarge only there from units modulo \(c'\) to all lifts \(x=x_w+w j\), \(x_w\bmod w\) a unit, \(j\bmod q'\). All coefficients are independent of x; the phase \(\overline{e_n d x_w}\) is valid since \(d,e_n\) are w-units. Completing the whole j-fiber after expanding the two actual atoms gives \(q'1_{q'\mid \Delta}\),
\[
 \Delta=u r'-u'r,\qquad l=\Delta/q',\qquad
 |l|\ll K S/q',
\]
and leaves the exact complete Kloosterman in \(x_w\) with entries
\[
    A''\overline{e_n d}\bigl(n_0 r^{2-2\epsilon}
                                 -n_0'r'^{2-2\epsilon}\bigr),
       \qquad l\,\overline{r r'}\pmod w .
\]
In particular this step works if \((q',w)>1\). For fixed q' the total \(q'\)-lock count across r,r',u,u' is \(\ll_* S K^2(1+S/q')\): the two digit gcds with q' coincide at \(t\), the O\((K/t)^2\) nonzero digit pairs then give for each r a single \(r'\)-class modulo \(q'/t\), at most \(O(1+S t/q')\) integers. Sum over the true divisors \(t\mid q'\); primality and extra r-units only reduce this positive count. For \(l\ne0\), use composite Weil \(\ll_* \sqrt{w|l|}\) irrespective of common factors of \(A''\) or \(n_0 r^{2-2\epsilon}-n_0'r'^{2-2\epsilon}\) with w. This is a true two-argument gcd bound, not a prime-w approximation.

For \(l=0\) the equality of reduced rational digits forces \(r=r'\) and \(u=u'\), since each nonzero digit is strictly smaller than its genuine prime. The \(n_0=n_0'\) part contributes at most \(c' J_0 SK\); for \(n_0\ne n_0'\) the actual Ramanujan bound is \((w,A''(n_0-n_0'))\), as \(r,e_n,d\) are w-units. No \(A''\)-unit condition is assumed. For each nonzero difference the divisor identity for gcd gives
\[
      \sum_{w\asymp W}(w,A''(n_0-n_0'))\ll_* W
\]
uniformly, by the divisor count and the integer endpoint \(t\ll W\) for each actual divisor in the sum. Surviving unit/arch gates only reduce this positive bound. Put \(d\asymp D\), \(C'=C_1/D\). Summing the fourth-atom squares over the actual \(q,w,d\) labels yields
\[
 \sum_{q,w,d}\sum_{x\bmod c'}^*|U|^2
 \ll_* \frac{C_1^2}{a D}\,J_0 SK\left(1+\frac{J_0}{W}+E_D\right),
 \qquad
 E_D=\frac{J_0 K^{3/2}}{\sqrt W}
                  \sqrt{D/a}(1+D/a).
\]
For this counting, \(q'\asymp S a/D\), each q has divisor-many \(d\mid a q\), and the total \(q,w,d\) positions are \(\ll_*QW\asymp C_1/a\) with \(c'\asymp C_1/D\). For the Ramanujan offdiagonal first hold q,d,n\(_0\),n\(_0'\),r,u, bound by absolute over w and invoke the displayed divisor sum; the true \(d\mid a q\) multiplicity is unchanged. This locates \(J_0/W\) at the whole atom square rather than replacing it by a per-level unit claim.

For the common cubic slot use pinned [#573 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md), \(m=3\). Its actual factor is \(C'^2+S^5K\), not \(C'^2+(SK)^3\); it permits all integer moduli \(C'\ge1\), unit x, and arbitrary bounded common two-index coefficients. For fixed reduced \(c'\ne0\), recover the true \(w,q'\) divisor-wise and then each q from \(q=d q'/a\); there are at most \(O_*(D)\) original preimages in a d-dyad, not \(O(1)\). Thus
\[
  \sum_{q,w,d}\sum_{x\bmod c'}^* |Z_1Z_2Z_3|^2
       \ll_* \frac{C_1^2}{D} (SK)^3
                                  (1+D^2 S^5K/C_1^2).
\]
Likewise \(m=2\) gives each fourth moment \(\ll_*(C_1^2/D)(SK)^2(1+D^2S^3K/C_1^2)\). 

Here are the promised original prime deletion details. If a right prime \(p\mid \widetilde q\) is erroneously admitted in a displayed \(Z_i\), it divides the original q because \(a\) is a right-prime unit, and it was fully removed in \(d\) (so \(p\nmid c'\)). There is only boundedly many such p since \(q\asymp S\). For each original label, subtract its true single slot, with \(|B_{i,p}|\ll K\) pointwise. In any fourth moment of the new slot this costs at most \(\ll_* K^4\) per unit position, and any sixth power at most \(\ll_*K^6\). There are \(\ll_* C_1^2/(a D)\) such positions. Since \(K\le S\), these corrections are bounded respectively by \((SK)^2\) and \((SK)^3\) per position, the natural leading terms of the displayed moment estimates. Minkowski for each slot followed by Hölder for the product gives the same bounds for the **actual** prime-deleted cubic, uniformly despite the varying deleted p. Removing no such selector inside \(U\) was needed. This proof does not apply #573 to coefficients with hidden modulus-dependent prime deletions.

## 4. Full d-tail, actual exponents, and all divisor sums

Let \(\rho_6=S^{5/2}\sqrt K/C_1\), \(\rho_4=S^{3/2}\sqrt K/C_1\). For \(D\le A^{.09}\) apply Cauchy between the genuine fourth atom and the cubic. After the actual front \(O_*(P/(e_n S^\epsilon C_1))\), the relative bound to \(N^2 S^4 K^2\) is
\[
  \ll_* \mathcal B\,D^{-1}(1+D\rho_6)
              (1+\sqrt{J_0/W}+\sqrt{E_D}),\qquad
  \mathcal B=\frac{P C_1\sqrt{J_0/a}}{N^2S^2 e_n S^\epsilon}
     \ll_*\frac{F^{-1/2}}
         {a_n^{3/2}D_X\sqrt{v_k}\,g_n^{3/2}e_n S^{2\epsilon}} .
\]
This is the actual true \(v\)-aperture; in particular \(\sqrt{J_0}\), not \(J_0\), occurs. For auditing, \(J_0/W\ll_*Jv_k S^\epsilon/(NS)\), and
\[
 \sqrt{E_D}\ll_*
     \frac{\sqrt J\,K^{3/4}a^{1/4}S^{\epsilon/4}}
                {(NS)^{1/4}a_n^{1/4}D_X^{1/2}g_n^{1/4}}\,
          ((D/a)^{1/4}+(D/a)^{3/4}).
\]
For the six products in the displayed bound, after the nonnegative arithmetic factors are accounted for, the following upper scale factors are sufficient:
\[
\begin{array}{c|l|r}
 &\text{scale factor}&\text{worst exponent}\\ \hline
 1\text{, no floor}& F^{-1/2}&-.013670\\
 1\text{, floor}& F^{-1/2}\sqrt{SK}/N&-.0773575\\
 \text{Ramanujan, no floor}&(NS)^{-1/2}&-.294920\\
 \text{Ramanujan, floor}&\sqrt K/N^{3/2}&-.3586075\\
 \text{nonzero }l\text{, no floor}&K^{3/4}/(NS)^{1/4}&-.0330075\\
 \text{nonzero }l\text{, floor}&A^{.0675}K^{5/4}S^{1/4}/N^{5/4}&-.0290975
\end{array}
\]
For the no-floor terms use \(D^{-1}((D/a)^{1/4}+(D/a)^{3/4})\ll1\), and for the last use \(D^{3/4}\le A^{.0675}\). In the Ramanujan factors \(\sqrt{v_k}\) cancels exactly and \(P J/N\ll_*1\) is used. The smallest leftover decay in \(g_n\) is \(g_n^{-1/2}/e_n\), or \(g_n^{-3/4}/e_n\) in the nonzero-l floor term. The \(D_X^{-1}\) or stronger decay survives every product (the nonzero-l products give at least \(D_X^{-5/4}\)); \(a_n,v_k,S^\epsilon\) powers are all nonincreasing once combined with \(\rho_6\). Thus choose \(G\mid A'\) and sum \(g_n=G e_n\) with the genuine \(e_n^{-1}\), then sum \(D_X\) harmonically. Do not sum over a free pair \(a,a_n\): \(a=D_Xv_k\), and all other divisor labels here came from fixed A. At each q,d,w,t dyad and for fixed roles, all preceding bounds are independent of any synthetic coefficient.

For \(D>A^{.09}\), don't use the sixth floor. The true pointwise missing atom satisfies \(|U|\ll_* J_0 S\) on its **nonzero** unit x classes: one digit Poisson and its original divisor recovery gives \(\sum_r |B_{4,r}(c',x)|\ll_* S\) for \(c'>1,\ 0<x<c'\), as in 316a2f3f (the coefficients \(\omega\) are bounded uniformly). At \(c'=1\), this pointwise estimate would be false without a mean restriction. Treat this isolated case separately as below. For \(c'>1\), use the three full fourth moments above and Hölder with the count \(\ll_* C_1^2/(aD)\) of positions. Its relative bound is
\[
   \ll_* \frac{\sqrt{S/K}}{
                 a^{1/4}a_n^2 D_X g_n^2 e_n S^{2\epsilon}}
          \left(D^{-1}+D^{1/2}\rho_4^{3/2}\right).
\]
For the first term \(K\ge\sqrt S,D>A^{.09}\) gives \(-.01495375\). For the floor term \(D\ll S a\) and \(a=D_Xv_k\ll KS^2\) (actual \(a\mid k\ne0\)) reduce the scale to \(S^{3/4}\sqrt K/N^{3/2}\), giving \(-.13346875\); retain \(D_X^{-1}g_n^{-1/2}/e_n\) for summation. No number-of-divisors issue occurs in the tail because its positive preimage count was taken at the reduced modulus \(c'\) over the entire d-dyad.

For \(c'=1\), both \(w=1\) and \(q'=1\), hence \(d=\widetilde q\) and \(v=g_n r^\epsilon\). This forces \(g_n a a_n S^\epsilon\asymp NS\). The \(\theta\)-fiber is a single full zero representative at the reduced modulus, and the exact expression per original \(q,r\) label is bounded with all four right digit sums by \(O(SK)^4\) after summing the four right prime labels; n contributes \(J_0\) and the front is \(P/(e_n S^\epsilon\widetilde Q)\). There are only \(O(S)\) q labels, so the relative bound is
\[
 \ll_* \frac{P\,J_0 K^2}{N^2\, a e_n S^\epsilon}
 \ll_* \frac{K^2}{N^2 S\,D_X e_n},
\]
using \(P J\ll_*N\) and \(g_n a a_n S^\epsilon\asymp NS\). This strictly pays the exact reduced modulus-one origin with no pointwise inverse-table assertion there. For fixed \(a,a_n,\epsilon\) its actual \(g_n\) dyad is \(\asymp NS/(a a_n S^\epsilon)\); summing \(g_n=e_nG\), \(G\mid A'\), costs only the harmonic \(e_n^{-1}\) already in the bound. This is not a restored physical zero-angle sample at the original modulus.

All mode and sign sums, color extraction, the original spectral restoration corrections, and allowed divisor sums preserve the strict worst normalized physical exponent \(-.013670\). This proves the stated entire **physical** \(b=1\) missing-one leading term. The synthetic Fricke replacement term, all-four new, and \(b>1\) are not part of this estimate.

[Exact nonunit Kloosterman, CRT fiber and rational corner checker](check_first_box_ell_fixed_index_physical_cubic.js).
