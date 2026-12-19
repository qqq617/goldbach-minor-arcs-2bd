# #478 rotated opposed factors: retain the Möbius sign in the common packing gcd

This proves a new whole-dyad scope of the **same** primitive divisor-one holomorphic rotated comparison before the \(b,\xi\) Poisson. Retain the [exact high-lcm local factorization](478-relative-rotated-dual-high-lcm-annex.md), [opposed factor split](478-relative-rotated-opposed-exclusive-factor-dyads.md) and [literal A-nonunit split](478-relative-rotated-opposed-A-nonunit-polygon.md), including actual signs, level, original full physical \(m,v\) tests and harmonic weight. No statement is made about later projected masks, other Hecke terms, or Maaß. The analytic input is conditional on the standing Dirichlet GRH.

Write \(\gamma=\log_A G_c,\ \eta=\log_A(E_mE_v)\) for the actual common and exclusive profile dyads. This note covers
\[
 \gamma,\eta\ge0,\qquad
 \eta\le.255000,\qquad \gamma+\eta\le.285000,\qquad
 .8\gamma+1.8\eta\ge.449300 .
\]
The normalized exponent is at most \(-.00047800\) before freely small losses. For example \(\gamma=.035,\ \log_A E_m=\log_A E_v=.1175\) lies here and outside all three original opposed A-nonunit, h-only and k-only polygons. This is not a multiplication of the old independently clipped h and k conclusions: the Möbius sign changes the treatment of the actual common packing gcd on **both** rows.

## 1. The same positions and factorized coefficients

Use the exact notation \(g_c,C_0,q_0=QC_0,a_g=(A,g_c), f\mid A,e_v=f\tilde e_v,A_*=A/(a_gf)\). At fixed \(g_c,C_0,f\) and the actual true-prime tuple, do the same three cross-mask expansions in \(t,a,b\):
\[
 e_m=L_m j,\quad m_0=a n,\qquad
 \tilde e_v=L_v j',\quad v_0=b n',\qquad
 L_m=[t,b],\quad L_v=[t,a]/([t,a],f).
\]
Both columns are \(q_0\)-unit in their denominators, and the unchanged residual multiplier \(A_*/f\) is a \(q_0\)-unit. Retain all fixed g and f constraints, the true shortening \(v=(g_c/a_g)\tilde e_v v_0\), the individually retained unit masks and the same \(\sqrt{(a,f)}\) divisor cost. The \(e_m,e_v\) μ signs come directly from the exact local Kloosterman reduction, not from the cross-mask expansions.

The exact Euler density \(\varphi(g_0)/g_0\) factors as in the opposed proof. To specify its dependence on the now moving packing gcd, put \({\cal P}=\{\ell:\ell\mid g_c,\ \ell\nmid Q C_0\}\). Since \(C=g_c e_m e_v C_0\), precisely the factors in \({\cal P}\) which do not divide \(e_m e_v\) contribute Euler density. On the original disjoint \(e_m,e_v\) support this equals
\[
 \prod_{\ell\in{\cal P}}(1-\ell^{-1})\,w_g(e_m)w_g(e_v),
 \qquad
 w_g(y)=\prod_{\ell\mid y,\ \ell\in{\cal P}}(1-\ell^{-1})^{-1}.
\]
Use this factored extension through the signed crossing Möbius sums: it agrees exactly on surviving true profiles and weights off the profile cancel under the same signed masks. No factor from \(Q\)-shared g valuations has been added.

At this genuinely common \(q_0\), separate the unchanged compact real test in the same five real variables as for the k-pool: actual signed k on a fixed sign dyad, the two exclusive factors and the two corresponding positive numerators. The exact \(k\) phase stays \(e_{R'}(-\epsilon k\overline{P'}\,g_c e_m m_0)\), and the exact u phase stays \(e_Q(-\bar u\,(g_c/a_g)\tilde e_v v_0)\). The signed \(Q^{-1}K_Q(u)\) is the original finite multiplier at fixed true primes, independent of k. The original k list and its arithmetic units are independent of both rows. Thus the exact finite k-weighted factor belongs to the left vector and the exact u-weighted factor belongs to the right vector. Use no second \(\ell^1\) cost for either after making its corresponding row bound. The underlying \(q_0\) Kloosterman operator has norm at most \(q_0\) exactly as in the parent.

## 2. Large packing gcd: group before the packed norm

We spell out the left column. Put \(\delta=(j,n)\), \(j=\delta j_1,\ n=\delta n_1\), with \((j_1,n_1)=1\). The true packed \(q_0\) residue is \(a n_1/(L_m j_1)\) independent of \(\delta\) (which is a \(q_0\)-unit). On grouping one range \(\delta\asymp D\), the coefficient at this primitive fraction contains
\[
 e_{R'}\!\left(-\epsilon k\overline{P'}\,g_c L_m a j_1n_1\,\delta^2\right).
\]
It is genuinely a quadratic \(\delta\) phase at fixed original k, not a phase on an arbitrarily switched numerator. The right column is identical with \(\delta=(j',n')\), ratio \(b n_1'/(L_v j_1')\) and phase
\[
 e_Q\!\left(-\bar u\,(g_c/a_g)L_v b j_1'n_1'\,\delta^2\right).
\]
There may be different packing gcds in the two columns. Do not impose equality between them. The fixed factors in the actual Möbius signs are \(L_mj_1\) and \(fL_vj_1'\), respectively. Squarefreeness, the residual profile and each retained individual unit gate give only fixed-label constants and exact \((\delta,L)=1\) conditions on the corresponding row. For example \(\mu(L_mj_1\delta)=\mu(L_mj_1)\mu(\delta)1_{(\delta,L_mj_1)=1}\); the gates at \(q_0,A_*,A_g=A/a_g\) and those inherited from fixed f are coprimality of products with fixed integers. In the right row the exact \((\tilde e_v,A_g)=1\) is of this same form; never assume f and \(A_g\) themselves are coprime. Cross-profile \(t,a,b\) remain fixed in the two shortened lists, so none of their Möbius signs depends on the subsequently grouped \(\delta\).

The [Liu–Zhan theorem](https://doi.org/10.1016/0019-3577%2896%2985095-6) under Dirichlet GRH bounds \(\sum_{\delta\le x}\mu(\delta)e(\alpha\delta^2)\) by \(O_\varepsilon(x^{7/8+\varepsilon})\), uniformly in \(\alpha\); see the explicit \(1-2^{-(2k-1)}\) exponent stated on p. 202 of [He–Huang, Acta Arith. 175](https://www.impan.pl/shop/en/publication/transaction/download/product/91740). Only the homogeneous quadratic theorem is used. For completeness, the exact convolution for a fixed \(L\) is
\[
 \mu(n)1_{(n,L)=1}
 =\sum_{\substack{d\mid n\\p\mid d\Rightarrow p\mid L}}\mu(n/d).
\]
This is prime-by-prime, with \(\sum_{j=0}^a\mu(p^j)=0\) for \(a\ge1\). Its harmonic cost in the homogeneous quadratic estimate is \(\prod_{p\mid L}(1-p^{-7/8})^{-1}\ll_\varepsilon A^\varepsilon\) for polynomial-sized L; rescaling n merely changes \(\alpha\). To insert \(w_g\), expand it exactly as \(\sum_{s\mid\delta,\ p\mid s\Rightarrow p\in{\cal P}}\mu^2(s)\prod_{p\mid s}(p-1)^{-1}\), using \(w_g(B_0\delta)=w_g(B_0)w_g(\delta)\) on the genuine \((B_0,\delta)=1\) support. For \(\delta=sx\) keep the actual \((s,L)=1\) and enforce \((x,sL)=1\) with \(\mu(sx)=\mu(s)\mu(x)\) there. The new absolute harmonic factor \(\prod_p(1+p^{-7/8}/(p-1))\) is finite. This proves the same \(O_*(D^{7/8})\) bound for either genuine quadratic row, with arbitrarily small extra powers of A.

At any fixed separated real Fourier mode, the two modes on that row are **linear** in \(\delta\), with variation on each actual \(\delta\asymp D\) interval \(O(1+|\ell_1|+|\ell_2|)\). In fact each normalized coordinate is linear in \(\delta\) and bounded on the actual support \(e_m\asymp E_m,m_0\asymp W/(g_cE_m)\) (and similarly for the right). Their two compact interval conditions at fixed primitive fraction just intersect the \(\delta\) interval; derivative variation of their bounded smooth cutoffs is \(O(1)\). Treat these two linear modes by Abel summation using the just-proved homogeneous bound on partial intervals, at the displayed explicit mode cost. This is **not** an assumption of a uniform theorem for arbitrary quadratic-plus-linear polynomials. On the left apply the estimate uniformly at each true k, then take the actual \(\ell^1\) k weight \(O_*(G)\); on the right apply it at each true u, then take \(Q^{-1}\sum_u |K_Q(u)|\ll_*1\). These are large-gcd alternatives to the small-gcd period estimates only.

If the unscaled row apertures are \(E',M'\), the number of primitive pairs in this \(D\)-block is \(O_*(E'M'/D^2)\), with the genuine positive empty cases. Primitive denominator sizes are comparable to \(E'/D\). In one packed \(q_0\) fibre at fixed first primitive pair, the equality is \(j_1 n_2-j_2 n_1=l q_0\) after removing the unit constants. For each integer l the new denominator is in one residue class modulo \(j_1\), with \(O(1)\) lifts in its comparable range, and its numerator is then fixed. Thus the same collision bound \(O_*(1+E'M'/(D^2 q_0))\) holds **after grouping** \(\delta\asymp D\). Cauchy on this remaining fibre costs its square root. The grouped entry size \(D^{7/8}\) against the pair count \(E'M'/D^2\) gives an actual multiplicative \(D^{-1/8}\) in the row norm, with the stated real Fourier cost. This norm is not obtained by assigning an independent cancellation factor to a previously squared sum.

## 3. Small packing gcd: original signed h/k periods

For packing gcds \(\delta\le A^d\), use the fixed-\(\delta\) true weighted lists without Möbius savings. The left list \(n_1\ll W/(g_cE_m a\delta)\) has the simple additive k atoms on its actual \(R'/(g_c,R')\) period; that period is at least \(t_1\gg G\). The original **signed** frequencies k are distinct there, so its weighted mass is at most the minimum of trivial \(G^2\) times the list length and \(G\) times the list length plus one true period. Relative to its \(G\) row norm, the gain is at least
\[
 \tfrac12\min\{g,\ 2\sigma-(\gamma+\eta)-d-.000500\}
\]
on the stated positive branch, using \(a\le E_v,\ R'\asymp S^2,\ W\gg_* S^4G^{-1}A^{-.000500}\). Every divisor other than the actual \((g_c,R')\) in that period is a unit. The bound keeps the endpoint and is also valid for an empty list.

On the right the actual multiplier is \(\beta(v)=Q^{-1}\sum_{u\bmod Q}^* K_Q(u)e_Q(-v\bar u)\). By inversion and finite Parseval, \(\sum_{v\bmod Q}|\beta(v)|^2\ll_* H\). If \(g_c\) shares a prime p of Q, the p-frequency in v vanishes, so the full p-unit h sum is \(-1\) and the actual shorter r-period mass is \(O_*(H/p^2)\); similarly for a shared r. If both are shared, the constant is \(Q^{-1}\sum_h\omega_H(h)\). Thus on the actual unit-rescaled positive list \(L\), its weighted square is \(O_*(\min(L,H(1+L/Q)))\), including one possible partial period and the empty case. Here \(L\ll V_D a_g f/(g_cE_v b\delta)\) is the literal aperture (take that quotient as the envelope, whether or not integer entries exist). The true rescaling \(b,\delta,\tilde e_v\) are Q-units, and \(b\le E_m\). With \(H\ll_*S,\ V_D\gg_* S^3 A^{-.000275}\), the gain is at least
\[
 \tfrac12\min\{\sigma,\ 2\sigma-(\gamma+\eta)-d-.000275\}.
\]
The original k and u phase quantities have not been enlarged across a signed summand; these were weighted squares before packed-fibre Cauchy. Both lists may be combined at the same \(q_0\) since their two finite multipliers are independent on the common real separated mode. Apply the bounds to the four exact small/large packing-gcd combinations, not a post-return spectral restriction.

## 4. Real mode cost and exact envelope

The genuine five compact coordinates have per-order derivative rate \(A^{.000500}\), including mixed derivatives, by the same fixed real k/D/ν separation and the two regenerated Bessel differentiations as in the actual k-pool. Keep the same reciprocal real phase and all existing soft dyads. With \(R=A^{.000600}\) the five-coordinate scaled Fourier Cauchy–Plancherel costs \(R^{5/2}\); to account for the two possible large-gcd Abel factors, use the weighted Fourier \(\ell^1\) norm with product of at most two linear frequencies. Divide each factor by R inside its polynomial weight. Cauchy with inverse weight \((1+|\ell|/R)^{-3}\) in dimension five then uses at most **five** normalized derivatives and costs \(R^{5/2+2}=A^{.002700}\) in total. Thus no growth of two arbitrary real frequencies is hidden in the quadratic theorem. Add the unchanged \(A^{.001000}\) harmonic \(\kappa\) allowance, not a second \(R^{5/2}\) or k count. The literal pre-Poisson absolute real/physical scalar is the one in the A-nonunit comparison.

Take \(c_*=\gamma+\eta\) here only as an exponent, distinct from the geometric modulus, and \(d=.8(.294790-c_*)\). On the stated polygon \(c_*\ge .449300/1.8>.2496\) and \(c_*\le .285\); hence \(d\ge .007832\). The gains in §3 are both at least \(d/8\): for the left, \(2\sigma\ge.295290\) yields exactly the lower bound \((.294790-c_*-d)/2=d/8\), well below \(g/2\); and the right has an extra .0001125. All large blocks \(D\gg A^d\) give the same \(d/8\) by §2. Sum the small gcds harmonically and the large gcd groups dyadically, with all freely small factors chosen below .000100 in aggregate.

Finally, both original packed wraps are bounded since \(\eta\le .255\), \(c_*\le .285\). Sum the exact cross divisors with the same \(\sqrt{(a,f)}\) debt and the fixed f label by a divisor count. Reimburse the same \(\sqrt{(A,g_c)}\) by the true g-weighted summation after the fixed-q₀ contractions. No \(a_g,f\) factor was removed twice. The original normalizer ceiling with the \(A^{.003700}\) total allowance is
\[
 .0003625+.5037175+.003700-\gamma-2\eta-d/4
 =.5077800-.0589580-.8\gamma-1.8\eta
 \le -.00047800 .
\]
The genuine low opposite/profile part of the rotated bulk has no such conclusion.

[Exact Euler, packing residues, grouped collisions and rational checks](check_478_relative_rotated_opposed_Mobius_packing_dyads.js).