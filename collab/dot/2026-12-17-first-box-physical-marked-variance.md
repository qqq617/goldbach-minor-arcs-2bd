# First-box 56: simultaneous marked-prime centering in the original positive m-variance

This is a new comparison in the **physical first positive variance before m-Poisson**, not in the old positive digit-band norm. Both true marked \(\ell\)-factor means can be removed there, separately and simultaneously. The exact remaining signed comparison has genuine centered local factors at both marks. It is not a bound for that remaining nonzero comparison, and no old signed covariance or digit mask has been transported.

## 1. Original sampled norm and exact reduction of each mean

Use the original type \(56\) support of [446 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/446-six-remaining-right-factorizations-in-two-boxes.md) and [531 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/531-only-one-right-pair-in-the-first-box.md), as checked in [the true marked-digit quotient](2026-12-17-first-box-marked-prime-digit.md). Thus \(\ell=D_5P_0j_0\), with independently genuine, uniquely marked primes \(D_5,P_0\), coprime to each other, to \(j_0\), and to \(A\). The genuine \(j_0<A^{.00262}\) may be composite or \(1\). Other scales are \(u\asymp N,\ p\asymp S,\ \ell\asymp P,\ MN\asymp_{\log}A\); \(u,p\) are true primes not dividing \(A\), and \(P\ll N\ll S\). Keep the original separately weighted true left and right prime intervals, after the same authorized original real-label separation as in 517. The left prime coefficients have the actual fixed smooth/log weights allowed by partial summation, not arbitrary extra restrictions on the left prime values. Outer original joint coefficients stay in the earlier Cauchy norm; choose the same nonnegative smooth \(m\)-cap \(\psi(m/M)\), nonnegative weight \(w(\ell/P)\), and true \(\ell\)-predicate on the positive side, as in [the original factor retention](2026-12-17-first-box-original-ell-factor-retention.md). In particular, a right or left coefficient may depend on a fixed separated mode, but not on independently varying \(v\) in its reduced estimate below.

On \((m,\ell)=1\), the original inner centered table is \(G_{\ell,m}(t)\) at \(t=A\bar m\pmod\ell\), where
\[
 G_{\ell,m}(t)=\sum_{p}\beta_p\left[
     \sum_{u\equiv t\;(\ell)}\alpha_u 1_{p\mid A-mu}
     -\frac{1_{(m,p)=1}}{\varphi(\ell)\varphi(p)}\sum_u\alpha_u
                           \right] .
 \tag{1}
\]
When \((m,\ell)>1\) the original true and center expressions both vanish. Formula (1) is exact on the true unit row: \(u\) is a unit at \(\ell p\), \(p\nmid A\), and \((\ell,p)=1\). The sampled Hilbert norm is
\[
 \|L\|_{\rm phys}^2=
 \sum_{\ell}\sum_{\substack{m\\(m,\ell)=1}}
        w(\ell/P)\psi(m/M)\,
                  |L_{\ell,m}(A\bar m\bmod\ell)|^2 .
 \tag{2}
\]
Its target is \(MN^2/P\) times an inverse-log or fixed power. It is *not* an average over all \(t\) at fixed \(m\).

For \(b=D_5,P_0\), or \(D_5P_0\), put \(v=\ell/b\) and let \(P_b\) average the complete unit \(b\)-coordinate of the function of \(t\), fixing \(t_v\) by the true unit CRT. Write
\[
 \mathcal G_{v,m}
   =\sum_{u,p}\alpha_u\beta_p\left[
        1_{vp\mid A-mu}
            -\frac{1_{(m u,vp)=1}}{\varphi(vp)}\right] .
\]
At a sampled unit row, averaging (1) gives the exact identity
\[
        (P_b G)_{\ell,m}(A\bar m\bmod\ell)
                      =\frac{\mathcal G_{v,m}}{\varphi(b)} .
 \tag{3}
\]
Indeed the true AP numerator is summed once over each eligible \(u\equiv A\bar m\pmod v\); all its \(b\)-coordinates are units because the true \(u>b\) is distinct from each marking prime (and is coprime to their product). The center is independent of \(t\), so it acquires no extra factor beyond \(\varphi(\ell)=\varphi(b)\varphi(v)\). Since \(\mathcal G_{v,m}\) itself vanishes when \((m,v)>1\), in the nonnegative square of (3) we can drop \((m,b)=1\). For a dyadic actual \(b\asymp B\), \(v\asymp R=P/B\), this proves
\[
 \|P_b G\|_{\rm phys,\,B}^2
 \ll \sum_{b\asymp B}\frac{1}{\varphi(b)^2}
                \sum_{v\asymp R}\sum_m \psi(m/M)|\mathcal G_{v,m}|^2 .
 \tag{4}
\]
Here the left notation means the part of the sampled square on original rows whose chosen factor has that scale; on the right the nonnegative \(v\)-sum can be enlarged to all the containing integers. No true \(\alpha_u\) or \(\beta_p\) is widened as a signed inner weight. The optional smooth majorant of the \(v\)-range is irrelevant to the estimates below. Each actual \(b\) is a prime or a product of the two distinct marked primes, with \(\varphi(b)\asymp b\); there are \(O(B)\) values up to divisor-level label multiplicity.

## 2. Full reduced variance proved at its actual scales

Uniformly for each fixed \(b\)-scale and allowed original prime coefficients, we prove
\[
             \sum_{v\asymp R,m}\psi(m/M)|\mathcal G_{v,m}|^2
                      \ll_\epsilon (MN^2/R) A^{-\delta+\epsilon}
 \tag{5}
\]
with a fixed \(\delta>0\) depending only on the stated corners. This is a rederivation at reduced \(R\); no invocation is made of an upstream theorem whose stated original \(q\)-range excludes \(v\).

**Complete periods.** Expand the square on actual prime \(u,d,p,r\). For \(p\ne r\), the complete residue density of the product of the two centered terms is
\[
       \frac{1}{v p r}\left(
                      1_{u\equiv d\;(v)}-\frac{1}{\varphi(v)}
                       \right).
 \tag{6}
\]
The true product occupies the single congruence class mod \(v p r\) exactly when \(u\equiv d\pmod v\). A mixed term is the \(vp\)-hit progression with the \(r\)-unit condition, so its density is \((1-1/r)/(vp\,\varphi(vr))=1/(vpr\,\varphi(v))\). The double center has the same latter density by the complete unit count. These four contributions give (6), and the \(p=r\) formula is the same with \(v p\) as the whole modulus and the covariance \(1_{u\equiv d\;(v p)}-1/\varphi(v p)\).

After the \(\alpha\)-sums the bracket of (6) is the nonnegative unit class variance
\[
 V_v=\frac1{\varphi(v)}
                  \sum_{\substack{\chi\bmod v\\\chi\ne\chi_0}}
                    \left|\sum_u\alpha_u \chi(u)\right|^2
       \ll A^\epsilon N .
 \tag{7}
\]
Here we use the project's Dirichlet GRH for the actual prime interval weights: the explicit formula gives the usual \(\sqrt N\) times fixed logarithmic powers for a nonprincipal character, also for induced characters after removing primes dividing the modulus; partial summation covers the authorized smooth/log weights. It is not an assertion for arbitrary additional prime-subset weights. The \(v=1\) variance is zero. Summing (7), with \(M\widehat\psi(0)/(vpr)\) and the bounded original right envelopes, costs \(A^\epsilon MN\). The same-\(p\) complete true part also costs \(A^\epsilon MN\) because \(vp>N\) throughout, so its left condition forces equality; the same-\(p\) complete centered part is \(\ll A^\epsilon MN^2/(RS)\). Removing same-left terms from the distinct-\(p\) complete true mean likewise costs at most \(A^\epsilon MN\).

**Actual diagonals.** In the true product when \(p=r\), the original \(vp\)-hit class and the fact that \(m\) is a unit there force \(u=d\), as above. In every same-\(u\) true product \(v,p,r\) divide the nonzero integer \(A-mu\). It is nonzero because the true prime \(u\nmid A\), so the total is \(A^\epsilon MN\) by integer divisors. We treat these actual diagonals separately from their complete means, without inserting them into the distinct nonzero phase.

**Mixed and double terms.** In a mixed term, split \(1_{(m,r)=1}=1-1_{r\mid m}\) on the true \(vp\)-hit, which already forces the \(v\)-unit condition. The unrestricted progression has no relevant nonzero tail because \(RS/M\) lies below one by a fixed power in all the actual reduced scales. If \(p=r\), the second progression is empty. If \(p\ne r\), set \(m=r m'\), reducing to the one \(vp\)-class at scale \(M/r\). The nonzero-mode error per fixed tuple is
\[
 \ll A^\epsilon\frac{M}{r v p\,\varphi(vr)}\,H_R,\qquad
                          H_R=R S^2/M .
\]
The bound \(\sum_{n\ne0}|\widehat\psi(c n/H_R)|\ll H_R\) follows by rapid decay also when \(H_R<1\); no short digit is then artificially made nonempty. Summing the actual \(O(R N^2 S^2)\) possible labels gives at most \(A^\epsilon(MN^2/R)H_R/S\). The other mixed term is its opposite copy. The double center is the unit progression on \(v[p,r]\), with two center denominators. Expand the unit condition by divisors; each smooth progression differs from its density by \(O(1)\), uniformly also for an empty or long progression. The resulting summed error is \(A^\epsilon N^2/R\). The four complete means were already combined in (6).

**Distinct true residual.** For \(u\ne d,\ p\ne r\), the \(m\)-Poisson real scale is the *actual* \(\ell_{\rm red}=v\), and its common digit \(H_R\) is as just defined. When \(b=P_0\), \(R=D_5j_0\) in scale, so \(.08979\le\log_A H_R\le .092855\). Repeat the projective argument of 517 §§3–4 and [516 equation (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/516-simultaneous-multiples-in-the-fourth-moment.md) after the already treated reduced means: write \(u-d=v g'\) on a genuine half-orientation; \(g'\ll N/R\ll u,r\) in this case. The modulus \(ur\) and residue \(A g'\bar d\) give the same nonzero projective sample as in the marked-digit quotient, with divisor-level fibers by the primitive \(g'/d\). The actual row count is \(\ll A^\epsilon N^2S\) because \(v\mid u-d\). All real modes of the reduced cap are fixed uniformly for \(v,p,r,u\) at their reduced scales. Its normalized row bound is \((H_R^2/S+H_R^2/N)^{1/4}\ll A^{-.026085+\epsilon}\), and its original scale is \(M/(R S^2)\). This is a valid application of the projective moment, not of a full first-square theorem with a reduced \(q\) hypothesis.

When \(b=D_5\), \(R=e\) in scale and
\(\log_A H_R=\eta+2\sigma+z-1\le-.047080\).
When \(b=D_5P_0\), \(R=j_0\) and the same exponent is at most \(-.106960\). In both cases the exact distinct true hit is a single class mod \(vpr\). Every nonzero \(m\)-Poisson term is arbitrary-power small directly from \(\widehat\psi(n/H_R)\), even after summing all the original polynomially many labels. No projective input is used here, and the potentially larger \(F'=N/R\) (including \(R=1\)) does not cause a lift or common-factor assumption. Combining the estimates proves (5); \(R/N\) loses at most \(-.08727\) for \(P_0\), \(-.22745\) for \(D_5\), and \(-.28733\) for \(D_5P_0\), so complete and diagonal pieces all have fixed slack. The parameter statements are always up to the already allowed subpower envelopes.

## 3. Simultaneous physical centering and exact residual

In (4), summing the \(O(B)\) actual factors and their \(B^{-2}\) weight matches the correct original normalization:
\[
       B\cdot B^{-2}\cdot \frac{MN^2}{R}
                        =\frac{MN^2}{P}.
\]
Taking the dyadic union of (5) gives a strict power saving in the physical squared norm for each \(P_{P_0}G,P_{D_5}G,P_{D_5P_0}G\), with the norms themselves small after square root. The conditional averages commute algebraically on the full true unit CRT coordinates. They are **not** assumed contractions of the sampled norm (2); the simultaneous product mean was estimated independently at \(R=j_0\). Consequently the exact inclusion identity
\[
 G^\circ=(I-P_{D_5})(I-P_{P_0})G
       = G-P_{D_5}G-P_{P_0}G+P_{D_5P_0}G
\]
and the triangle inequality in the actual weighted norm (2) prove that \(G\) and \(G^\circ\) give equivalent sufficient physical variance bounds, up to a fixed power smaller than \((MN^2/P)^{1/2}\).

The \(t\)-constant original center of (1) is annihilated. On actual \(t=A\bar m\pmod\ell\), the exact new centered true wave is
\[
 \sum_{u,p}\alpha_u\beta_p\,1_{p\mid A-mu}\,
 1_{u\equiv t\;(j_0)}
 \left(1_{u\equiv t\;(D_5)}-\frac1{D_5-1}\right)
 \left(1_{u\equiv t\;(P_0)}-\frac1{P_0-1}\right).
 \tag{8}
\]
Each local indicator is centered on its real unit fiber, including arbitrary composite \(j_0\) held fixed. There is no new principal \(p\)-center in (8).

For distinct \(p,r\), the complete \(m\)-mean of the squared wave (8) is exactly \(M\widehat\psi(0)/(\ell p r)\) times the full unit counting norm of the left AP vector after projection to characters nonprincipal at **both** \(D_5,P_0\). Indeed \(m\) unit at \(\ell\) permutes its unit residues through \(t=A\bar m\), and at fixed \(t,u,d\) the two right prime hits independently specify their \(p,r\) classes. This is bounded by \(V_\ell\ll A^\epsilon N\) as in (7), so the complete means are \(\ll A^\epsilon MN\) with \(P/N\) saving. The same-right complete term is left diagonal because \(p>N\), again costing at most \(A^\epsilon MN\).

The actual left or right diagonal of (8) is also bounded by \(A^\epsilon MN\): a shared true \(p=r\) forces \(u=d\) on the hits, and for \(u=d\) both right primes divide \(A-mu\ne0\). At each of the two marked primes \(s=D_5,P_0\) use
\[
 |1_{u\equiv t(s)}-1/(s-1)|^2
                \le 2\,1_{s\mid A-mu}+2/(s-1)^2 .
\]
The true indicator gives divisor-level \(s\) counts, and the constant branch permits all actual primes at that scale with summable squared weights \(\sum_s(s-1)^{-2}\). The factor \(j_0\mid A-mu\) and the right primes also cost at most divisors. This bound concerns the actual original physical diagonals, not their signed images after an incompatible covariance cut.

It remains to bound the nonzero \(m\)-average of the genuinely distinct \(u,d,p,r\) in (8), retaining the two actual centered local factors. The three independently reduced positive norms paid in (5) do not show that this remaining term has cancellation. No assertion is made about smallness of a one-mark mean in the old \(k\)-band norm, and no earlier signed k-mask, rank mask, content mask, or quotient has been moved through this physical projection.

[Exact physical means, complete residue covariance, and rational scale checks](check-first-box-physical-marked-variance.py).
