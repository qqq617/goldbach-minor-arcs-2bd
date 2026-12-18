# Switched m-unit: full-right holomorphic high product by double Voronoi and fixed-weight Petersson

> **WITHDRAWN, Dec 18, 20:45 CST: this note does not prove its claimed bound.** In §5, after splitting the original unnormalized Kloosterman term by residues modulo \(\mathcal L\), the complete \(v_0\) sum is \(\mathcal L\,1_{\xi\equiv a\;(\mathcal L)}\). It multiplies the initial \(T/\mathcal L\), leaving \(T\) per surviving shifted term, not \(T/\mathcal L\). The root congruence is valid but does not remove this factor. The claimed harmonic modulus estimate, its numerical margins and its whole holomorphic conclusion are invalid. The finite checker tested the congruence, not the lost prefactor. The analysis below is retained only as a record of the attempt.

**Scope.** Use only the original analytic same-cusp wholly right-unit \(m\) comparator of [smooth unit], in its independent geometric small-Möbius rerun [small Möbius], \(d\le D_s=A^{.0008}\). This estimates the holomorphic part whose primitive conductor contains all four genuine right primes, including its auxiliary old lifts, on the complement of the literal low-product dyads of [holo low product]. No right-product proximity is imposed. The matching low-product proof reruns on the retained \(d\)'s since it uses separate absolute bounds at every such \(d\). No even/odd Maaß, original \(k_{\rm d}\)-no-axis, or separately signed geometric tail is estimated.

Use \(R=rr',S=pp',Q_*=RS,\ q_1=pr,q_2=p'r'\) with the four genuine distinct right primes \(\asymp D\), and \(K_0=FD^2,\ Y_0=HD^2,\ F=N/B\). Write \(t=ag\), \(G\) a genuine \(g\)-shell, \(t\asymp PG\ll_*F\), \(A F H\asymp_*N^2D^2\). The actual same-cusp inputs are \(Sk,An\), \(n=q_2 h_1-q_1h_2\), and \(A,k,n\) are right-unit. The geometric exterior in normalized \(1/c\) weights is \(BS\). Fix same-sign dyads \(K,Y\) and reflect both indices for the negative choice. Their real test after common separation (as in [holo low product]) gives \(\dot\phi(\ell)\), rapidly summable at fixed even holomorphic weights \(\ell\); we may keep \(\ell\le A^{o(1)}\). We use only that common scalar at each fixed weight and mode, not a putative Kuznetsov inverse preserving it through a general Maaß transform.

The complement of the low-product packet gives \(Y\ge A^{.367}\) up to the permitted tiny soft cutoff: above \(D^2\) this is immediate; below \(D^2\), \(x\sqrt{y/H}>A^{-.188}\) with \(x=K/K_0\ll_*1,\ y=Y/Y_0\) implies \(Y\gg_*D^2H^2 A^{-.376}\), whose exponent is at least .367860. This is the only lower bound from the high packet used below.

## 1. Primitive reduction and first Voronoi

At original level \(Q_*d\) fix a primitive conductor \(L=Q_*d_f,\ d_f\mid d\), and its two auxiliary old shifts \(d_1,d_2\mid d/d_f\). The normalized old coefficient is bounded by \(O_*(\sqrt{d_1d_2})\le O_*(D_s)\); its finite local Gram multipliers will be kept as operators until after the reversion. Lift restrictions are \(d_1\mid k,\ d_2\mid A n\). Because the actual full-right primitive level is squarefree, the factor at \(S\) is the product of two true Steinberg signs divided by \(\sqrt S\). It has that form even if a later artificial term has a \(S\)-divisible first index, by exact geometric multiplicativity of the bad Hecke powers.

On the first column, write \(k=d_1 e_1 k_1\) in the exact finite inclusion–exclusion of the original \(k\)-right-unit gate, \(e_1\mid Q_*\). This is on the actual primitive source; no first-unit tail is dropped. The true additional factor \(\lambda_f(e_1)\) is a Steinberg sign divided by \(\sqrt{e_1}\), including when \(k_1\) shares one of those primes. Put \(q=t/d_1\), so \((q,Q_*)=1,\ d_f\mid q\) since the actual \(d\mid t\) is squarefree and \(d_1\mid d/d_f\). Exact reciprocity is
\[
 e_R(-e_1 k_1\bar q)=e_q(e_1 k_1\bar R)e(-e_1 k_1/(qR)).
\]
For reflected signs invert both phases. Apply [283] with composite unit denominator \(q\) and exact complement \(Q_*\). Formula (3) there follows from the same integral matrix with \(p\) replaced by \(q\): solve \(u b Q_*-a q=1\), \(u=e_1\bar R\bmod q\). Thus the true first dual phase is \(e_q(\mp m\overline{e_1 S})\), and the Atkin factor is \(W_{Q_*}\). The first primal length is \(K_1=K/(d_1e_1)\), its normalized Voronoi prefactor \(P_1=K_1/(q\sqrt{Q_*})\), and we may take the effective first dual length
\[
 U=\frac{Q_*q^2}{K_1}(1+\Gamma)^2,\qquad
 \Gamma=\frac{K}{tR},\qquad
 P_1 U\ll_* tD^2(1+\Gamma)^2.                         \tag{1}
\]
A nonempty original dyad has \(K_1\gg1\). The first weight at a dual integer has bounded modulus after this prefactor; its derivatives in the dual integer are **not** needed below. For the stated tail, the normalized primal test is smooth times \(e(\mp\Gamma z)\); the holomorphic Hankel kernel \(J_{\ell-1}(4\pi\sqrt{mK_1z/(Q_*q^2)})\) allows integration by parts outside \(m\ll_* U\), uniformly after subpower enlargement. At finite \(\ell\le A^{o(1)}\) this is the actual holomorphic Voronoi formula, not an estimate of a Maaß test with \(t\)-dependent coefficients.

## 2. Second Voronoi, including the zero peak and the true digit holes

Write \(d_n=d_2/(A,d_2)\), \(A'=A/(A,d_2)=A_{\rm bad}A_g\), where \(A_g\) is unit at \(L\). The original \(A_{\rm bad}\)-factor is a scalar of modulus \(A_{\rm bad}^{-1/2}\) and an Atkin sign only at auxiliary primes. Use the exact good inverse Hecke relation with \(b\mid(A_g,n/d_n)\), put \(\delta=b d_n\), and retain the fixed good \(\lambda_f(A_g/b)\). The variable right index is \(n/\delta\). All these divisors are right-unit. They are unchanged in the real test on the original \(Y\)-dyad.

For this next identity restore the two \(h_i=0\) axes temporarily and retain the nonzero \(|n|\) dyad. Each nonzero axis is already strict **on the original spectral array** by 2,2 and Deligne: \(n=q_i h\) gives a further Steinberg factor \(O(1/D)\) and a right norm \(O_*(\sqrt H)\) instead of \(H\). Even the unpooled baseline of [holo low product] then saves \(1/(D\sqrt H)\). The doubly-zero record is outside the nonzero dyad; no \(R_f(0)\) is introduced. Other suppressed right-divisor multiples of \(h_i\) have arbitrarily decaying tails because \(H<D\) with fixed room. In the exact right-unit source the bad fixed index is peeled before introducing these artificial Fourier modes; their estimates are for the thus written spectral array, not a replacement of a geometric \(n\)-unit condition. For holomorphic use separable smooth hats in \(h_i\), which follows by normalized real Fourier separation before the two transforms.

Apply [283](1) exactly, with \(q_1,q_2\) instead of \(s,s'\). At fixed \(n/\delta=N'\), the completion of \(h_1\equiv\pm\delta N'\bar q_2\bmod q_1\) has external \(H/q_1\), signed modes \(M\ll_*J_{\rm peak}=q_1/H\), and phases
\[
   e_{q_1}(\pm M\delta\bar q_2\,N').
\]
All nonzero-mode weights are smooth in the original \(N'/(Y/\delta)\) and \(M/J_{\rm peak}\), with arbitrary tails and uniform fixed normalized derivatives. This direct AP Poisson avoids needing to partition a noncompact Fourier inverse into arcs.

Set \(b_0=(M,q_1)\) and \(q_1'=q_1/b_0\). For \(M=0\) use \(b_0=q_1,q_1'=1\), no twist. For \(M\ne0\), \(\pm (M/b_0)\delta\bar q_2\) is a unit at \(q_1'\). Exact complement is \(b_0 q_2 d_f\), so the second normalized Voronoi prefactor (including \(H/q_1\)), dual length, and dual phase are
\[
 P_2=\frac{H Y\sqrt{b_0}}{\delta q_1^2\sqrt{q_2d_f}},\qquad
 V=\delta V_0,\quad V_0=\frac{d_f q_2 q_1^2}{b_0 Y},\qquad
 e_{q_1'}\!\left(\mp \nu\,\overline{\delta (M/b_0)b_0 d_f}\right).          \tag{2}
\]
In the inverse in (2) the factor \(b_0\) is a unit at \(q_1'\) (squarefree); the factor \(q_2\) cancels exactly. The \(M=0\) phase is 1 and the same prefactor and length formula are valid. The right transform has bounded normalized derivatives on each \(\nu\)-dyad, rapid tails beyond \(V A^{o(1)}\), and modulus \(O_*(1)\) after \(P_2\), from the actual \(J_{\ell-1}\) kernel with a smooth compact primal \(N'\)-test. There is no zero holomorphic dual index \(\nu\), nor a zero \(m\) in (1). For \(M\ne0\) there are \(O_*(J_{\rm peak}/b_0)\) modes in each nonempty exact divisor class (no added endpoint for a nonzero multiple). The zero peak costs one. In particular
\[
  (\text{peak count})\,P_2
 \ll_* \frac{Y}{\delta D^3\sqrt{b_0}}\quad(M\ne0),
\]
whereas the zero peak costs \(O_*(H Y/(\delta D^4))\).

After both transforms the Atkin divisor \(B_c\mid L\) is their product with the original \(S\)-sign and the \(e_1,A_{\rm bad}\) signs, with repeated primes canceled. On the right primes it is \(r p'\) toggled by \(b_0\) and \(e_1\); the auxiliary part is at most \(D_s\). Thus \(\sqrt{B_c}\ll_*D\sqrt{b_0 e_1 D_s}\) for a general peak. If \(M=0\) then \(b_0=q_1\) toggles both \(p,r\), merely swapping which one is present in the two-prime base \(r p'\); then \(\sqrt{B_c}\ll_*D\sqrt{e_1D_s}\). This treats the exact zero Fourier peak, not a supposed missing right Voronoi mode.

## 3. Exact full-to-new projection in the transformed arrays

We continue at fixed \(\ell\), not with a cuspidal old estimate from a prior coefficient arrangement. In full level \(L\) at infinity and \(W_{B_c}\), the normalized two-evaluation kernel decomposes into primitive old packets. At a prime \(p_b\) missing from a primitive conductor, the two local lift rows have inverse Gram of \((p_b+1)[[1,\alpha],[\alpha,1]]\), \(\alpha=\sqrt{p_b}\lambda(p_b)/(p_b+1)\). The two evaluation factors at lift \(l_i\in\{1,p_b\}\) are \(1_{l_i\mid j_i}\sqrt{l_i}\,R_f(j_i/l_i)\); multiplication by \(W_{p_b}\) exchanges the rows if \(p_b\mid B_c\). The local expansion coefficient is accordingly at most a constant times
\[
 \frac{\sqrt{l_1l_2}}{p_b+1}\frac{\alpha^\epsilon}{1-\alpha^2}
\]
in modulus, with \(\epsilon=0,1\) (and the exact sign of the inverse off-diagonal kept in the identity). If \(p_b\nmid B_c\) and only the second lift is \(p_b\), \(\epsilon=1\). Other local factors tensor independently. This is the standard normalized squarefree degeneracy-map Gram; the Atkin exchange is the action on the weight-\(\ell\) slash lifts from the lower level and the nebentypus here is trivial.

Call this local operator \(O_{p_b}^{B_c}\). Expanding the right-full **primitive** trace at \(L\) by inclusion–exclusion of exact lower-level full traces gives terms indexed by \(M_\ell\mid L\), with sign \(\mu(M_\ell)\), actual full level \(L'=L/M_\ell\), cusp \(W_{B'}\), \(B'=B_c/(B_c,M_\ell)\), and product of \(O_{p_b}^{B_c}\) for \(p_b\mid M_\ell\). To see exactness, at any primitive lower level apply its independent local old factors at all missing primes; the factors for different primes commute and are the same regardless of which order the levels are lifted. The coefficient on that full primitive packet is \(\sum_{d\mid L/L_{\rm primitive}}\mu(d)\). This proves the identity, including all proper old intersections, not just one-prime subtractions. The original auxiliary old factors at primes of \(d/d_f\) are external and commute with this inversion.

Expand the bounded old denominators in powers of \(\alpha^2\). At the unramified primes involved, express powers \(\lambda(p_b)^j\) in the Hecke basis and put their polynomial on the **left** by the Hecke relation. With left cumulative old lift \(l_1\), each term has new first positive index \(m_*=(u_1/z^2)(m/l_1)\), where \(u_1\) is composed only of those unramified primes, \(z\mid u_1\) and \(l_1 z\mid m\). Cost \(1/(l_1 z)\) in the count of actual nonzero first labels, using the true nonempty dyads. Total absolute polynomial coefficient is subpower after keeping the mandatory \(p_b^{-1/2}\) for each \(\epsilon=1\): the sum of Hecke-power coefficients at order \(j\) is at most \(2^j\), and \(2\sqrt{p_b}/(p_b+1)<1\) uniformly. Finite truncations can be made to arbitrary power accuracy using Deligne, with only polynomial auxiliary indices. The weighted variant needed for the diagonal is proved in §4.

Put the remaining fixed good \(\lambda_f(A_g/b)\) onto the second column by the direct good Hecke product, divisors \(f_0\mid (A_g/b,\nu)\). The lower spectral index is \(A_* v\), \(A_*=A_g/(bf_0)\), \(v=\nu/(f_0l_2)\) where \(l_2\) is its cumulative old lift. This is exact because \(A_*\) and every \(l_2\mid L\) are coprime. The true length is \(T=V/(f_0l_2)\), with prescribed additive phase now reduced to some modulus \(q'\mid q_1'\). The coefficient is smooth on its dyads with the same normalized derivative bounds (no polynomial multiplier was placed on it). In particular **\(A_*\) is coprime to the actual \(L'\)**. Thus all possible active-prime shared factors in the geometric modulus are allowed, not declared absent; none of its forced level part divides this fixed multiplier.

## 4. Reversion and its exact diagonal

For each fixed holomorphic weight apply the ordinary two-cusp Petersson formula on the full \(L'\) term, at infinity and \(W_{B'}\), in the same harmonic normalization. By [two cusps], its offdiagonal denominator is \(\sqrt{B'}c\), with \(L'/B'\mid c,\ (c,B')=1\), and kernel \(S_c(m_*,A_* v\overline{B'})\) (use symmetry to put the cusp inverse on the second input), times \(J_{\ell-1}(4\pi\sqrt{m_* A_* v}/(\sqrt{B'}c))\). A convention change of the common weight factor is at most polynomial in \(\ell\). The **only** diagonal is at \(B'=1\) and \(m_*=A_*v\); the opposing cusps are inequivalent otherwise. No diagonal is attributed to a nonzero frequency.

Bound this diagonal separately. Write \(m=l_1 z m_1\), \(m_*=(u_1/z)m_1\). The number of exact matches is at most the geometric mean of
\[
 \frac{U}{l_1 z}\frac{\gcd(A_*,u_1/z)}{A_*},\qquad
 \frac{V}{f_0l_2}.
\]
The first uses the divisibility \(A_*\mid(u_1/z)m_1\) on nonzero \(m_1\), and the second the actual right length. Multiplying the old \(\sqrt{l_1l_2}\) removes those two shift factors. \(P_1\sqrt U\ll_*\sqrt{K/(d_1e_1)}(1+\Gamma)\) and \(P_2\sqrt V\ll_* (H/q_1)\sqrt{Y/\delta}\). The factor \(f_0\) cancels via \(A_* f_0=A_g/b\). Also
\[
 A_{\rm bad}^{-1/2}\sqrt{b/(\delta A_g)}
       =A^{-1/2}\sqrt{(A,d_2)/d_n}\ \le\ A^{-1/2}\sqrt{D_s}.
\]
The \(M\)-count times \(H/q_1\) is \(O_*(1)\). Only primes in the original auxiliary \(d/d_f\) can enter the remaining \(\gcd(A_*,u_1/z)\), because \(A_g\) is coprime to \(L\) and to all true right primes. Weighted polynomial coefficients still have subpower sum: for a prime \(p_b\) with valuation \(e=v_{p_b}(A)\), weight its Hecke basis term at exponent \(s\) by at most \(p_b^{\min(s,e)/2}\). The order-\(j\) positive expansion is bounded by substituting the formal Satake pair \((\sqrt{p_b},1/\sqrt{p_b})\), giving at most \((\sqrt{p_b}+1/\sqrt{p_b})^j\); with \((\sqrt{p_b}/(p_b+1))^j\) this is at most one. For \(j\) larger than a fixed universal constant times \(e+1\), use instead \(p_b^{e/2}(2\sqrt{p_b}/(p_b+1))^j\) and sum its rapid tail. Total \(O(e+1)\) per prime is divisor-level. Primes in the inversion \(M_\ell\mid L\) require no such gcd weight.

With the original \(BS/\sqrt S\), true right tuples, and \(t\asymp PG\ll_*F\), the diagonal relative bound is therefore
\[
 \ll_* D_s^2\,\frac{P B G D}{N^2}(1+\Gamma)\sqrt{K Y/A}
 \ll_*D_s^2 D^4/A .                                           \tag{3}
\]
Here \(t(1+\Gamma)\ll_* F\) and \(K_0Y_0=F H D^4\asymp_* N^2D^6/A\). No regular or exceptional spectral normalization is inserted into this holomorphic diagonal.

## 5. Poisson on the regenerated c-kernel, with all possible zero shifts

With \(C'=\sqrt{m_* A_* T/B'}\), \(X=C'/c\), consider the actual smooth \(v\)-dyad of length \(T\) in the \(J_{\ell-1}\)-weighted Kloosterman kernel, including the additive phase of denominator \(q'\) from (2). Poisson in \(v\) at \(\mathcal L=\mathrm{lcm}(q',c)\) gives the exact congruence
\[
 \xi\equiv(\mathcal L/c)A_*\overline{B' x_c}
           +(\mathcal L/q')a' \pmod{\mathcal L},
 \qquad (x_c,c)=1 .
\]
For each \(\xi\) this dictates one value of \(A_*\bar x_c\bmod c\), if solvable, so at most \((A_*,c)\) roots. This reasoning requires no coprimality of c with \(q'\), \(A_*\), or the actual right primes not in \(B'\), and no recovery of \(r\). The first phase \(e_c(m_*x_c)\) is bounded by one in this upper bound. The only structural unit is \((c,B')=1\), inherent in the exact cusp geometry.

At \(X\gg A^{o(1)}\) beyond the retained derivative soft scale, use the standard two oscillatory Bessel expansion waves on the compact \(v/T\) support. Bessel amplitude is \(O_*(X^{-1/2})\); in each genuine stationary window the second-derivative test gains another \(X^{-1/2}\). The Fourier transform is thus \(O_*(T/X)\) and its possible non-small shifts satisfy \(0<|\xi|\asymp X\mathcal L/T\), with no extra \(+1\) for nonzero integers. Outside slightly enlarged windows integration by parts pays arbitrary power. For the nonstationary tails with \(\xi\ne0\), putting \(\Delta=T/\mathcal L\) gives \(\Delta\sum_{\xi\ne0}(X+|\xi|\Delta)^{-j}\ll_j X^{1-j}\) by integral comparison. Keep the isolated nonstationary \(\xi=0\) term separately: its bound is \(O_*((A_*,c)(T/c)X^{-j})\). The harmonic modulus sum over \(X\gtrsim1\), for any fixed \(j>1\), is then \(O_*((\sqrt{B'}/L')T/C')\) by the same divisor average below. Thus it belongs to the existing floor in (4), not to a purported count of nonzero stationary shifts. At \(X\ll_*1\) including transition heights, every shift including zero is bounded by the compact transform \(O_*(T\min(1,X))\), with rapid tails beyond \(O_*(1+\mathcal L/T)\). Weight two gives the actual small-\(X\) power \(X\); larger even weights give at least as much. The normalized Poisson sum is therefore \(O_*((A_*,c))\) in the large \(X\) case, and \(O_*((A_*,c)(1+T/c)\min(1,X))\) in the other case, including the genuine zero shift. This bounds all cases of shared \(r\) or other active primes, and never claims an artificial zero covector is absent in the small/transition region.

Write \(c=(L'/B')w_*\). Because \((A_*,L')=1\), the gcd average of \((A_*,c)\) against the harmonic \(w_*\)-measure is divisor-level: expand into \(d\mid(A_*,w_*)\), and sum its actual nonempty multiples. The Bessel tail at \(c>C'\) gives absolute convergence. Summing gives
\[
 O_*\!\left(\frac{\sqrt{B'}}{L'}
       \left(1+\frac{T}{C'}\right)\right).                      \tag{4}
\]
Indeed the \(T/c\) factor is only in \(c\gg_*C'\), and there is no such loss for smaller moduli.

For the main 1 in (4), \(\sqrt{B'}/L'\) divided by \(\sqrt{B_c}/L\) costs \(p_b\) per missing \(p_b\notin B_c\) and \(\sqrt{p_b}\) per missing \(p_b\in B_c\). Multiply its normalized old coefficient and the thinning \(1/l_1\) of actual first labels. Locally the factor is \(\sqrt{l_2/l_1}\) at \(p_b\notin B_c\), and \(\sqrt{l_2/l_1}/\sqrt{p_b}\) at \(p_b\in B_c\). The first can exceed one only when \(l_1=1,l_2=p_b\), whose mandatory \(\alpha\) exactly pays the square root; the second is always bounded. Further left Hecke divisor \(z\) only improves this term. Thus the complete-to-new subtraction never costs a right-prime power in this bound.

For the floor \(T/C'\), sum the actual \(m_*^{-1/2}\) over the first divisibility progression. With \(m_*=u_1m/(l_1z^2)\) this costs at most \(\sqrt U/\sqrt{l_1u_1}\). The extra \(l_2^{-1/2}\) from \(T/C'=\sqrt{B'T/(A_*m_*)}\) cancels the second lift factor; hence the floor is no worse locally in the old expansion. Since
\[
 \frac{1}{\delta\sqrt{A_{\rm bad}}}\sqrt{\frac{Vb}{A_g}}
 \le \sqrt{D_s}\sqrt{V_0/A},
\]
both shortening factors \(b,f_0\) are paid without a large fixed-index supremum. Compared to the already charged main scale with the \(\delta^{-1}\) discarded, the floor relative to it is at most
\[
 \ll_* \sqrt{D_s}\sqrt{\frac{B_c V_0}{A U}} .
\]
In bounding that ratio use \(q=t/d_1,\ U\ge Q_*q^2/K_1\), \(K_1=K/(d_1e_1)\), and (2); the peak \(b_0\) and first-mark \(e_1\) cancel against the largest possible \(\sqrt{B_c}\). The inside exponent of \(B_c V_0/(A U)\) is at most \(4\log_A D+\log_A K_0-1-.367-2(.018)+3(.0008)\). The exact worst half exponent is \(-.076240\). This absorbs even the extra \(\sqrt{D_s}\) and all ordinary soft norm factors. In particular the actual \(\xi=0\) floor, even in a lower-level packet with active shared primes, is paid here.

## 6. Final scales and a clean normalization check

In the basic unshortened top case \(t\asymp F,\ K\asymp FD^2,\ Y\asymp HD^2,\ b_0=e_1=d_f=\delta=1\), first Voronoi has length \(FD^2\) and prefactor 1. The other column has length \(D^4/H\); its prefactor summed over \(D^2/H\) peaks is \(H/D\) (each peak prefactor \(H^2/D^3\)). The regenerated opposite-cusp integer modulus has natural scale \(ND^3/H\), is a multiple of \(p r'\asymp D^2\), and has generalized denominator \(\sqrt{r p'}c\asymp D c\). Thus its free cofactor has width \(ND/H\); right Poisson at \(r c\) has prefactor \(1/N\) and dual length \(N\). These cancel as in (4), giving geometric harmonic scale \(D^{-3}\), not a same-cusp denominator \(c\) or an imposed full-right divisor of c. This is the clean full-modulus reversion, before optional root divisor recoveries.

In all cases combine (1), the right peak sum in (2), and (4). Factors \(\sqrt{b_0}\) and \(\sqrt{e_1}\) in \(\sqrt{B_c}\) cancel against the actual nonzero-\(M\) peak count and the extracted \(e_1\) Steinberg factor; for \(M=0\) use its already smaller ratio \(H/D\) and the actual swapped \(B_c\). All remaining hard auxiliary costs are bounded by \(D_s^2\); the proved floor is smaller. The ordinary per-tuple transformed offdiagonal is thus \(\ll_* D_s^2\,tY(1+\Gamma)^2/D^4\). Multiply by \(BS/\sqrt S\), sum \(O_*(D^4)\) true tuples and genuine \(g\), and divide by \(N^2D^4/P\). Since \(t\asymp PG\) and \(t(1+\Gamma)\ll_*F\), this is
\[
              O_*\!\left(D_s^2\frac{F H}{N D}\right).
\]
Its closed-frame worst exponent is \(-.388240\). The diagonal in (3) has worst \(-.198160\); this is the weakest new high-packet margin. All polynomial-tail truncations, old series truncations, integrated smooth separation errors and divisor factors are soft and can be taken well inside these gaps. Combining with the low-product rerun covers the right-full holomorphic source of this *small-Möbius comparator*. This proof uses fixed-weight Petersson and does not supply a Maaß reversion or a signed high-\(d\) spectral estimate.

[smooth unit]: first-box-switched-m-unit-smooth-right-w.md
[small Möbius]: first-box-switched-m-unit-small-mobius.md
[holo low product]: first-box-switched-m-unit-holo-low-product.md
[283]: ../codex/283-voronoi-on-the-difference-of-two-frequencies.md
[two cusps]: ../codex/295-two-cusp-product.md
