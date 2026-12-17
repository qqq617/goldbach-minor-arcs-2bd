# Shifted Kl₂ pair operator and the Type I modular-u even branch

Status: §1 is an unconditional finite local estimate at any odd prime. §§2–6 apply it to a genuinely signed branch of an **alternate smooth-s Poisson chart with prime \(R\)** of the \(U=Z\) Type I right Gram. They pay the former even-multiplicity \(u\)-trace scales in the nonzero \(\ell\)-Fourier modes of that chart. They do **not** handle the generic \(u\)-scale covariance, composite \(R\), or impose any of the previous original-denominator or determinant masks after changing basis. No assertion on the frozen theorem.

## 1. Exact local operator on a shifted pair at an odd prime

Write \(K_p(z)=p^{-1/2}S_p(1,z)\); it is real, since multiplication of the original summation variable by \(-1\) conjugates the sum. In particular \(K_p(0)=-p^{-1/2}\). For \(\delta\in\mathbb F_p^\times\) define
\[
 F_\delta(m,x)=K_p(mx)\overline{K_p((m+\delta)x)},\qquad m,x\in\mathbb F_p.
\]
For the unnormalized counting \(\ell^2\) spaces, 
\[
                         \|F_\delta\|_{2\to2}\le \sqrt{2p}+3 .       \tag{1}
\]
It also holds for the same-sign pair, exactly the same function because the \(K_p\)'s are real. This does not restrict complex signs of coefficients multiplying the pair.

Use an unnormalized first transform \(\widehat F(\xi,x)=\sum_m F_\delta(m,x)e_p(\xi m)\), and the double **unitary** additive transform \(\widetilde F(\xi,\omega)=p^{-1}\sum_x\widehat F(\xi,x)e_p(-\omega x)\). Left/right unitary transforms preserve the operator norm. Opening both Kloosterman sums and averaging over \(m\) imposes \(x/a-x/b+\xi=0\). For \(\xi,x\ne0\), substitute \(b=xa/(x+\xi a)\), then \(a=(x/\xi)(y-1)\) with \(y\ne0,1\). The complete sum becomes
\[
 \widehat F(\xi,x)=\sum_{y\ne0,1}
       e_p\!\left(\frac{x(y-1)^2}{\xi y}-\frac{\delta\xi y}{y-1}\right)
  =\sum_{v\ne0,\xi}e_p\!\left(\frac{x\xi}{v(v-\xi)}-\delta v\right),
       \qquad v=\frac{\xi y}{y-1}.                                  \tag{2}
\]
The first opening had \(1/p\) and \(m\) orthogonality returned its exact inverse. At \(x=0,\xi\ne0\), the actual first transform is 0, whereas the extension of (2) is \(-1-e_p(-\delta\xi)\) of modulus at most 2. Its artificial inclusion costs at most 2 in operator norm after normalizing the first FFT by \(p^{-1/2}\). At \(\xi=0\), the actual \(\widehat F(0,x)\) is \(-1\) for \(x\ne0\) and 1 for \(x=0\), so that entire row costs 1 in normalized operator norm. Keeping \(\xi\ne0\) and artificially extending (2) at \(x=0\), the second transform is exactly
\[
 \mathcal F(\xi,\omega)
   =\sum_{\substack{v\ne0,\xi:\\ \omega v(v-\xi)=\xi}} e_p(-\delta v).
                                                                    \tag{3}
\]
In particular its \(\omega=0\) column vanishes.

For nonzero \(\xi,\xi'\), the row Gram of (3) is the conic sum with \(v,w\) restricted as above. Completing both variables adds **exactly** the four pairs \(v\in\{0,\xi\}\), \(w\in\{0,\xi'\}\): if either quadratic factor vanishes, so does the other. The correction is the positive rank-one matrix \(r(\xi)\overline{r(\xi')}\), \(r(\xi)=1+e_p(-\delta\xi)\). The entire complete conic sum is
\[
 G_{\xi,\xi'}=
   \sum_{\xi'v(v-\xi)=\xi w(w-\xi')} e_p(\delta(w-v)).
\]
Detect the conic by additive \(p^{-1}\sum_t\). The \(t=0\) term is zero since \(\delta\ne0\). For \(t\ne0\) the two quadratic Gauss sums have product factor \(p\chi(\xi\xi')\), where \(\chi\) is quadratic; completing squares leaves
\[
 \frac{\xi'-\xi}{4t\xi\xi'}(t\xi\xi'+\delta)^2 .
\]
With \(\Delta=\xi'-\xi\) and \(z=t\xi\xi'/\delta\) this gives
\[
 G_{\xi,\xi'}=\chi(\xi\xi')e_p(\delta\Delta/2)
                 S_p(\delta\Delta/4,\delta\Delta/4).                 \tag{4}
\]
No division by \(\Delta\) was needed, and \(\xi=\xi'\) gives \(p-1\) on the complete conic. The chirps in (4) are unitary diagonal conjugation of a convolution matrix restricted to \(\xi\ne0\). On the full additive group the convolution eigenvalues are \(p\) times fibers of \(z\mapsto\delta(z+z^{-1})/4\) for \(z\ne0\), and so are between 0 and \(2p\). The actual Gram \(\mathcal F\mathcal F^*=G-r r^*\) is positive and bounded above by \(G\), proving its norm at most \(2p\). Restoring the two boundary corrections proves (1).

## 2. Smooth Type I interface and actual prime-R chart

Use the exact \(U=Z\) Type I inputs and first positive Cauchy of 4c805874, with \(V,H,P,N,F,\rho,R\) as there. In this section \(R\) is **prime**, \(u\) remains the actual prime \(\asymp N\), and \(u\ne R\); no restriction to prime \(R\) in this alternate upper bound may be used to bound the original composite-\(R\) remainder. The right nonnegative Gram is enlarged to a fixed smooth nonnegative \(\ell\) majorant before expansion, as in ecff2cf2. This does not enlarge the right sum after making a signed cut. For \(\delta_0\) the earlier logarithmic gcd profile, the actual row is \(x_u=-A/(\ell\delta_0\rho)\bmod u\), and the complete right coordinate still ranges over **all** \(x_R\bmod R\). Eligibility \(u\nmid A\delta_0\rho,\ 0<\ell<u\) is unchanged.

Here we use genuine smooth left-window-separated integer **s** weights on the right inner long label (the right copies are the true Type I comparison, not original prime \(V\)). Smooth right parent and digit hats can be separated in normalized Fourier modes after the same original log budgets; the original signed small-divisor and \(e\) coefficients remain in their legally placed outer weights. Smooth via the original endpoint comparison before the positive first variance: a relative log-small transition of a right factor/product divisor window costs log-small by counting mother integers divisible by an integer in the transition interval and applying the same shifted divisor moments as the original window reductions. For a fixed profile \(\rho,\delta_0\), actual \((s,A\rho)=1\) remains, as does \((s,uR)=1\). Let \(b\) be the unitizing Möbius divisor of \(A\rho\), and put \(s=b s_0\), \(S=V/b\). Discard only \(b\) not units at \(uR\), which have no admissible right summands. Both signs of \(h\) retain the actual smooth envelope; modulation choice and \((b,A\rho)\) do not alter the true left \(x_u\) coordinate of \(x\). The phase becomes \(e_{uR}(x h\overline{b s_0})\).

For clarity, one can run this smooth right comparison without a **pointwise \(\tau(s)\) cutoff**. The original Type I common-mode column weight is bounded; #417 §§2–3 use bounded column weights and divisor moments, not a required \(\tau(s)\) truncation. In the previous repeated-residue \(F_0^2\) bound, the #578 factor \(D_{\omega(Q)}\) can be averaged in the existing coefficient argument: \(Q=(v/d_*)S_1T_1\) in that argument, and
\[
 D_{\omega(Q)}\le D'_{\omega(v)}D'_{\omega(S_1)}D'_{\omega(T_1)}
\]
with a fixed constant increase in the factorial weights, by the multinomial bound. For \(Y\le A^{O(1)}\), \(\sum_{n\le Y}D'_{\omega(n)}\ll Y A^{o(1)}\): the count for \(\omega(n)\ge j\) is bounded by \(Y(C\log\log A)^j/j!\) through divisor counting, and \(j=O(\log A/\log\log A)\). The same estimate is harmonic in \(v\) after dyadic splitting. Cauchy per coefficient \((R,Q,k)\) as in 4c805874, then sum \(S_1,T_1\) with these weights; divisor-level selection of moving \(R\) is unchanged. Taking square roots before the final harmonic \(v\) sum proves the same \(F_0\) norms for the untruncated smooth table. For \(s_0\) scale \(S=V/b\), use the effective profile \(\rho'=\rho/b\) in this proof (\(R=S/\rho'\)); all inequalities on \(v,d_*\) remain or improve without requiring \(\rho'\ge1\). The diagonal and off-diagonal terms respectively are
\[
 NP R S^2 H^2,\qquad
 (N^2+V^2H\rho/b^3)(1+H^2\rho/V)V^2H^2/b^2 .
\]
They do not exceed the stated old normalization. The row map \(x_u\bar b=-A/(\ell\delta_0\rho b)\) is still injective. This is needed above because arbitrarily filtering the smooth s labels by \(\tau(s)\) would invalidate the next ordinary Poisson step.

Large \(b\ge A^{.004}\) in the finite Möbius sum can be paid in the terminal original linear comparison, before taking any new signed mask. The true reduced sample count is \(O_*(N^2V/\rho^2)\) and multiplication of its unit \(x\) by \(\bar b\) is a permutation. Its multiplicity in \((uR,x)\), with \(\rho\) fixed, is divisor level: factoring \(uR\) costs divisor level and the equality \(g_1d_0'=g_1'd_0\) follows from the congruence since \(NF/\rho\ll uR\); both fractions are reduced because \(d_0\) is prime and \(g_1\ll F/\rho\). If \(H\ll S=V/b\), #573 and fourth Hölder yield normalized linear fourth power
\[
 \ll_* H^2/(V b^2\rho^8)+H^3/(N^2 b^5\rho^6).
\]
This is summable after the fourth root and gives at worst \(-.00066625\) even taking \(2h-\sigma\le .005335\). If \(H\gg S\), write \(h=m s_0+h'\), \(0\le h'<s_0\). The \(h'=0\) class is \(O(H)\); each other \(m\) carries a unit phase independent of \(s_0\), and (fixed coefficient) #573 with scale \(S\) for both variables gives terminal linear norm \(\ll_*H/(V^{3/4}\rho^2)\), using \((NV/\rho)^2\gg S^4\). The \(O(A^{o(1)})\) divisors \(b\mid A\rho\) and |μ(b)|≤1 are harmless. For the remaining \(b<A^{.004}\), fix each \(b\) before the new right Gram estimate, by Cauchy at subpower divisor cost. No positivity assertion is made for a single arbitrary signed \(h\) subset of the previous Gram.

With \(c=uR\) and \(\kappa=S/\sqrt c\), Poisson in smooth \(s_0\) after exact unit zero padding gives \(S/c\sum_\nu\widehat W(\nu S/c)S_c(\nu,x h\bar b)\). Work mode by mode in separated joint smooth caps; \(h\)-weight and Poisson \(\nu\)-weight are then factors. The widths are \(|h|\ll H\), \(|\nu|\ll A^\epsilon N b/\rho<R\), where one may fix \(\epsilon<.001\) before choosing tail precision and use \(\sigma-n-.004\ge.00529\). Tails are arbitrarily small powers by the smooth derivative bounds; choose enough slack to sum the modes. The nonunit \(s_0\) classes are zero in this exact complete Kloosterman transform (there are only \(O(1+S/u+S/R)\) integer multiples in the interval in any case). Remove the following axes in the **positive** fourth upper bound before \(\ell\)-Poisson:
* \(\nu=0\) has \(S_u(0,x_u h\bar b\bar R)=-1\), and the exact \(R\)-factor is \(R-1\) at \(x_R=0\), \(-1\) otherwise. Its pointwise \(T\) cost is at most \(O_*(SH/u)\), a fixed power below \(\sqrt{VH}\).
* Nonzero \(u\mid\nu\) similarly has normalized \(u\)-Kl factor \(-1/\sqrt u\), and \(R\nmid\nu\) in the retained cap. Its pointwise cost is \(O_*(\kappa H(1+b/\rho)/\sqrt u)\), also harmless. Both bounds are on entire additive rows, not an arbitrary signed quartic cut.

Write \(z=x_u\) and \(x=x_R\); up to fixed unit scales \(B_u=\bar b\bar R^2\bmod u\), \(B_R=\bar b\bar u^2\bmod R\), the remaining table is exactly
\[
 T_{\rm reg}(z,x)=\kappa\sum_m a_m K_u(B_u m z) K_R(B_R m x),        \tag{5}
\]
where \(m=\nu h\) is a nonzero **integer**, all its residues at \(u,R\) are units, \(a_m=O_*(1)\) by integer divisor multiplicity and depends only on the fixed common mode and \(u,R,b\), not \(z,x,\ell\). Write \(J\asymp N b H/\rho\) for the product length, up to the controlled tail factors, and \(T_1\asymp J/N\) for the quotient length. One has \(2J<c\) with power slack, \(J\gg R,u\), and \(T_1\ll R\). Thus \(|m|\ll J\) is injective into the CRT pair of residues after allowing fixed constants in the support inequality. Both sign supports can be kept.

## 3. Nonzero ℓ Fourier modes and the two complete local bounds

By Poisson in actual smooth \(\ell\), the \(\ell\)-weight on a row contributes
\[
 (P/u)\sum_j\widehat\omega(jP/u)
       \sum_{z\ne0} e_u(a_j/z)(\ \cdots\ ),\qquad
                               a_j=-A j\,\overline{\delta_0\rho}.
\]
The coefficients here have total absolute mass \(O(1)\); \(|j|\gg F A^\epsilon\) is Schwartz-small, and multiples of \(u\) other than \(0\) are in this tail. Take \(j\ne0\bmod u\), so \(a_j\ne0\) by the actual A-unit gate. This use of \(a_j\) as the additive twist is distinct from the divisor-convolution coefficient \(a_m\) of (5). The \(j=0\) complete norm is already paid by \(P/u\) and #573 on unit \((z,x)\) (the \(x=0\) axis of the smooth table is itself \(O_*(SH/u)\): complete the smooth s cap modulo \(u\), leaving only Ramanujan \(s\)-frequency zero, then subtract the \(O(1+S/R)\) multiples of prime \(R\) at absolute cost, ; T_reg differs only by the already bounded removed ν axes). It is not included in the estimates below.

For any four nonzero \(u\)-scales, their complete product with \(e_u(a_j/z)\) is \(O(\sqrt u)\). The rank-2 Kloosterman sheaf is tame at 0, so the wild pole at 0 of this nontrivial Artin–Schreier twist prevents a trivial geometric constituent even if all the scales coincide; purity, bounded conductor and Deligne give the stated bound. The same bound holds for any one or two factors \(K_u^2-1\) against the twist, by expansion into bounded products of the same tame sheaves. For the complete average on \(R\), products at nonzero scales have size \(O(R^{-1/2})\) unless the scales occur with even multiplicities (two equal pairs or all equal): for Kloosterman rank two, \(SL_2\) and independence of distinct homotheties give precisely the even pattern outside square-root error. At the included \(x=0\) the contribution itself is negligible or bounded, so the same upper bounds hold. Primary facts: [Katz, Gauss Sums, Kloosterman Sums, and Monodromy Groups](https://web.math.princeton.edu/~nmk/Katz-GKM.pdf), especially the local monodromy chapters and Thm. 11.1; [Fouvry–Kowalski–Michel, A study in sums of products](https://pmc.ncbi.nlm.nih.gov/articles/PMC4375377/), rank-even Kloosterman example and their sum-of-products corollary. No trace input is needed for (1).

Also the multiplicative matrix \(\mathcal U(z,m)=K_u(mz)^2-1\) on the unit group has operator norm \(\le\sqrt u\). For a nonprincipal character \(\chi\), open the square and take the Mellin transform in \(mz\): the cases \(a+b=0\) vanish, and setting \(v=a+b,\ a/v=t\) yields exactly \(\tau(\chi)^2 J(\chi,\chi)/u\) (up to conjugating the Mellin convention). For \(\chi^2=1,\chi\ne1\) the Jacobi magnitude is 1; otherwise it is \(\sqrt u\). The principal sum is exactly \(-1/u\) after subtracting 1 on every unit, by full additive orthogonality of \(K_u^2\) and \(K_u(0)^2=1/u\). Multiplicative inversion of column indices is unitary, proving the claim. This exact op controls the nonconstant part of a same-u pair.

## 4. Actual genuinely modular u-even pairings

In the expanded quartic of (5), a witnessed even-\(u\) pair is \(m_2=m_1+u\Delta_1\) and \(m_4=m_3+u\Delta_2\) in the integers after reordering the four slots. This applies to every sign ordering because the local \(K_p\)'s are real. Keep the complex coefficient conjugations on the appropriate original slots. This main part takes \(\Delta_1,\Delta_2\ne0\), \(|\Delta_i|\ll T_1\), so \(u\Delta_i\ne0\bmod R\). The cases of exact integer coincidence and overlapping witness pairs are handled below. A single fixed \(\Delta\) has coefficient vector \(A_\Delta(m)\), the corresponding product of two \(a_m\) coefficients, with \(\|A_\Delta\|_2\ll_*\sqrt J\) in the injective CRT rectangle. The two local factors are \(1+\mathcal U(B_u z,m)\) and \(F_{u\Delta}(m,B_R x)\), allowing harmless common scalings. In the R pair, the same useful argument holds if sign slots are exchanged. We estimate the **whole inclusive witnessed modular \(u\) pairing**, including possible \(R\)-even pairs; subtract their intersection as a separate exact count in §5. The \(\ell\)-twist has modulus 1 and all x_R are complete. We do not arbitrarily restrict this operator by an earlier physical mask.

* **Two nonconstant u parts.** At fixed \(\Delta\), the pair output in \((z,x)\) is the tensor product of the \(\mathcal U\) matrix and the shifted \(F_{u\Delta}\) matrix, applied to the zero-padded CRT coefficient vector \(A_\Delta\). The op bound is \(O(\sqrt{uR})\) by §1 and §3, hence output \(\ell^2\) norm \(\ll_*\sqrt{uR J}\). Cauchy on the full pair of output coordinates, even with the actual reciprocal unit phase, and a triangle over the \(O(T_1^2)\) shift pairs gives magnitude
\[
                  \ll_* \frac{\kappa^4}{R}\,T_1^2 uR J
                    \ll_* V^2 H^3/(b\rho).                         \tag{6}
\]
The factor \(1/R\) is the original complete-right Parseval average, not an extra estimate.
* **One nonconstant u part.** For fixed shifts, sum \(z\) first: the other pair is constant at \(u\), so the trace against \(e_u(a_j/z)\) is \(O(\sqrt u)\) as a coefficient on the nonconstant pair. Group \(m\) modulo \(R\), with \(O(1+J/R)\) injective integer lifts per residue. The compressed two coefficient vectors have norms \(\ll_*J/\sqrt R\) and \(\ll_*\sqrt u\,J/\sqrt R\), respectively. Applying (1) to each and Cauchy in \(x\) gives
\[
                  \ll_* \frac{\kappa^4}{R}\,T_1^2 \sqrt u J^2
                    \ll_* V H^4\sqrt u/\rho .                        \tag{7}
\]
The same argument covers the reflected one-nonconstant case. If both \(u\) parts are constant, \(\sum_{z\ne0}e_u(a_j/z)=-1\) exactly, so (7) improves by \(\sqrt u\).

These calculations retain genuine modular pair relations and require neither pointwise control of the u-complete cyclic four-product with a fixed additive height nor an estimate for non-paired u scales. All bounds per \(u,R\) may be multiplied by the \(\ell\)-Poisson coefficient total \(O(1)\).

## 5. Literal R-even and raw-equality intersections

Here \(R\)-scales are the residue classes of the \(m_i\) in (5), **not** original long denominators or original local ratios. If restrict (6)–(7) to the \(R\)-generic branch, subtract the \(R\)-even intersection explicitly. If the \(R\)-pairing matches the chosen \(u\) pairs, then \(R\mid u\Delta_i\) implies \(\Delta_1=\Delta_2=0\), and there are \(O_*(J^2)\) integer records. If the \(R\)-pairing is crossed, two congruences give \(\Delta_1=\pm\Delta_2\) as integers (all \(|\Delta|\ll T_1\ll R\)) and one congruence matches the two base \(m\)'s modulo \(R\), giving \(O_*(J^2 T_1/R)\) records. All equal R scales lie in this finite union. The \(R\)-average is bounded absolutely by \(O(1)\) on those, and the complete twisted u trace is \(O(\sqrt u)\). These counts pay the intersections directly, with no claim that an already paid nonnegative R-block remains bounded after an arbitrary u mask.

On \(R\)-generic scales with \(\Delta_1=0\) or \(\Delta_2=0\), use \(O_*(J^2T_1)\) records and the local bound \(O(\sqrt{u/R})\); the other masks only suppress this absolute count. For the intersection of distinct choices of \(u\) pairing, all four \(u\)-scales agree, so \(O_*(J T_1^3)\) records suffice on the same \(R\)-generic bound and §5's R-even counting still applies to its complement. Thus exact finite inclusion-exclusion of the three \(u\) pairings is permitted instead of inferring positivity for their union.

## 6. Actual budgets and remainder

The right target aggregate in 4c805874 is \(NP V^3H^2/\rho\); with \(\ll NR\) available \((u,R)\) this is \(P(VH)^2\) per such row-modulus pair. Dividing (6) and (7) by it gives respectively \(H/(P b\rho)\) and \(H^2\sqrt u/(P V\rho)\), the second improving by \(\sqrt u\) when both u parts are constant. Dividing the raw counts of §5 by it gives ratios \(\sqrt u/(P b^2)\) (R-even internal), \(H\sqrt u/(P V b)\) (R-even crossed), \(H\sqrt{u/R}/(P b\rho)\) (raw equality, R-generic), and \(H^2\sqrt{u/R}/(P u\rho^2)\) (all u scales equal, R-generic). After the actual earlier left Cauchy each ratio enters through its square root and multiplies \(H/(\sqrt{VF}\rho^2)\); no new sample size or extra \(\rho\) count is inserted. On the same independent enclosing corner frame, the worst \(W_\rho\)-normalized powers for (6)/(7) are \(-.065965,-.0671775\); both u constants gives \(-.13969\), R-even internal/crossed \(-.069845,-.14357\), raw equality \(-.06851125\), all u same \(-.13714375\). These are conditional on this **prime-R smooth-s** chart. All are fixed negative margins, so the smooth modes, fixed divisor subpower costs, and final harmonic \(\rho\) sum are harmless. For comparison, raw \(J^4/u^2\) counting and two complete local square-root bounds on u-even and R-generic had worst \(+.00788125\); the tensor/one-sided operator uses the genuine modular quotients to remove that loss.

The \(u\)-odd/generic former trace scales with nonzero \(\ell\) Fourier frequency and genuinely mixed \(R\) correlation remain open. Full completion in \(\nu\) or reversing (5) alone gives the original convolution, not a bulk estimate. No generic u cross or composite-R transfer is asserted.

Finite checker: python -B collab/dot/check_first_box_shifted_kl2_pair.py. Exact cyclotomic arithmetic tests 3,650 first transforms (including axes), 3,016 conic Grams (including diagonal and rank-one correction), 334 convolution modes, and 14,739 literal U-pair/R-even overlaps with 1,847 R-even hits. Sixteen rational corners verify the analytic normalization formulas; no estimates are inferred from the finite comparisons.
