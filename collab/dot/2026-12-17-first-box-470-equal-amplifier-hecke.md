# First box, #470/#471: the equal-amplifier unit-j low Maaß branch

This is a strict saving in the **alternative** U=XY, marked S=Y, outer l=Ve, inner R=D comparison of [#531 §3](../codex/531-only-one-right-pair-in-the-first-box.md). It applies to the equal-amplifier, nonzero unit-j part of the low original-level Maaß expansion in [#469](../codex/469-keeping-the-equal-dilation-prime-out-of-the-large-index.md), not to the entire geometric equal-amplifier term before the spectral separation. Unequal amplifiers, any unpaid holomorphic/continuous contributions, and the frozen theorem are not estimated here. This does not combine with smooth-left native J, prime-left J, or the peer true-centered XY fixed-g moments. The analytic inputs are the existing written #287, #351, #438, #467, #469 and #470; this is not a Lean formalization of them.

## 1. Precisely which comparison and slots

Use the original #440/#471 two projections and positive comparison, with **the same** compact w1,w2 and the same actual prime slots before enlargement. Write d_*=log_A D only in this paragraph, and use q=π+η, σ=y, f=x+y+d_*-q, h=2q+f−1. Work on the #531 closed containing frame
x∈[.14995,.15005], y∈[.25995,.26005], π∈[.49995,.5], η∈[.06245,.0625], d_*∈[.199815,.20006].
Take log_A P=α=.018, and ξ=log_A δ∈[0,.01801] (choose the projection tolerance ≤.00001). In the remainder of the proof H_0=H/δ, C'=C/δ, F_*=F/(Pδ), H_1=P H_0, R_*=S/H_0 for the **equal** amplifier, θ=7/64 and d_0=1−2θ=25/32. These are the actual #469 scales, including the original J dyad and G; there is no new physical frequency or prime-interval enlargement. Write z_0=.00250.

The original template is k=a k_0 with k_0=h_1 t−h_2 s and genuine h_1,h_2≠0, s,t distinct true primes of scale S, a∼P a true amplification prime, and δg|(s−t). Q=s t. In particular a∤Q and a∤A. All arguments here take the already separated nonzero j, (j,Q)=1 on the original capped low Maaß spectrum. In the original #469 expansion the three rows are
\[
 \begin{array}{c|c|c|c}
 & B&r&\text{factor}\\ \hline
 \mathrm{main}&Ag&1&\lambda_f(a)\\
 \mathrm{correction\ I}&Ag/a&1&-{\bf1}_{a\mid g}\\
 \mathrm{correction\ II}&Ag&a&-{\bf1}_{a\nmid g,\ a\mid k_0}.
 \end{array}
\]
Within each row e|B, v=r e and the original layer index k_0/v is present only when v|k_0. The j and Bessel caps are those left by #469 §3; they are **not reoptimized** with B or v. The signed ±k_0 combination is retained until the very same Voronoi transform as in #469. In the main row where r=1, set e_A=(e,A), so e=e_A e_g with e_A|A and e_g|g. For fixed e_A and dyadic E∼e the number of eligible e after t widening is at most O_*(E/e_A) and O_*(F_*). Here and below O_* permits arbitrarily small fixed powers, as in the inputs. The decomposition by e_A is made before enlarging the t-spectral square; there are divisor-many e_A, and e_g|g is only used to bound the thick dyadic set, never asserted for the enlarged positions.

In the #287(5) first spectral square, \(\mathfrak L^2=1+\sqrt{AF_*}/S^2\ll1\); the second square is normalized by \(S^2JH_1^2\) for the amplified main row. When the second square has a relative bound \(\mathcal E\), its actual contribution to #440(3), divided by \(\mathcal D_{\delta,G}\), is
\[
 \ll_* \frac{F_* S^{3/2}H_1}{C'}
 (G/F_*)^{1-\theta}(J/S)^{1/2-\theta}\,\mathcal E^{1/2}.             \tag{1}
\]
The undamped exponent of its first prefactor is \(x+\tfrac52 y+d_*-1-\xi\le .000235\). This is obtained by retaining \(G(F_*/G)^\theta\) and \(\sqrt J(S/J)^\theta\) from #469 rather than suppressing them at their upper lengths. Factors \(G/F_*,J/S\) may be \(\log^{O(1)} A\), and such upper losses fit the strict margins.

## 2. A short amplifier belongs in the common second column

For every fixed common mode of #469 §3, the a/P dependence of the geometric kernel has already separated into a scalar Fourier weight in a. This uses the unchanged actual \(\Lambda_a=Ag\,a H_0 S|j|/(Qc^2)\) and the log-scale derivative bounds in #351(3), so the Fourier multiplier in a/P can be fixed before any widening. In the main row the congruence before digit Poisson is \(h_1\equiv e n\bar t\bmod s\) for \(n=k_0/e\); the dual phase is \(\mathrm e_s(\pm m\overline{e\ell})\), with no a or t in it. After separating the compact m/T, j/J, \(\ell/R_*\) and a/P modes, the main product is exactly of the form
\[
 \left(\sum_{(j,Q)=1} F(j/J)\lambda_f(j)\right)
 \left(\sum_{a\in I}\zeta_a\lambda_f(a)\right)
 \left(\sum_{|m|\asymp T}b_m R_{f|W_t}^{(Q)}(m)\right).
\]
Here I is one of the existing common disjoint blocks, \(\zeta_a\) includes the **fixed** a mode, and both F and \(b_m\) are common over t. The coefficients may depend on fixed s,e and the common modes. The extracted scalar mode coefficients may depend on g,s,t,f but are used only by absolute bounds with summable mode costs. The only genuine per-t restrictions in this expression concern whole positions (such as e's old eligibility and \(\delta g\mid s-t\)); they do not change the m-coefficient array per a. All a are automatically prime to Q, so Hecke at a commutes with the original Atkin–Lehner W_t, also on the whole oldspace. No normalization by the first coefficient of an old vector is required. For the main row there is neither an \(a\mid k_0\) condition nor an \(a\nmid e\) condition. The previous partition by I handles any g-dependent allowed choices of a before this step.

Use the usual layer-out Hecke relation (the same identity used by #438 §2):
\[
 \lambda_f(a)R_{f|W_t}(m)
     =R_{f|W_t}(a m)+{\bf1}_{a\mid m}R_{f|W_t}(m/a).
\]
For negative m apply the same identity with signed integers (equivalently keep the original parity). Define \(b_I^+(n)=\sum_{a\in I:a\mid n}\zeta_a b_{n/a}\) and \(b_I^-(n)=\sum_{a\in I}\zeta_a b_{a n}\). Their supports have |n|∼P T and |n|∼T/P respectively, omitting empty integer intervals, and
\[
                  \sum_I(\|b_I^+\|_2^2+\|b_I^-\|_2^2)
                              \ll_* P\|b\|_2^2.                    \tag{2}
\]
For \(b^+\), first Cauchy on the divisor-many choices \(a\mid n\), then sum \(a,m\). For \(b^-\), Cauchy over O(P) possible a in its own I, then sum n,a and use divisor-many \(a\mid m\) in the resulting sum. Disjointness of I is used before summing the norms; it does not require the image supports to be disjoint. Only the unchanged smooth j column must be smooth in #438, and it is untouched.

Now fix e,s; remove the still actual g choices with the same divisor bound from \(\delta g\mid s-t,\ s\ne t\), and enlarge to the whole t family **inside the nonnegative second square**. Apply #438(1) via its usual Atkin–Lehner allowance. By (2), the charge relative to the original P squared normalization is \(P^{-1}(1+(PT)^2/S^3)\) (the contracted branch only decreases the length). Coefficients depending on t were not widened and no arbitrary t-dependent gates are inserted into \(b_I^\pm\).

## 3. Nonzero Voronoi modes, including large e_A

For e≤H_0 let \(M=S R_* e=S^2 e/H_0\). The unmerged dual b_m has the same #469(4) normalization as in #468(3), with B=1,K=R_*. Its coefficient norm without any spectral factor is controlled by the spacing bound #439(9), now with one amplifier outside the coefficient array:
\[
 \sum_{|m|\asymp T}|b_m|^2
    \ll_* \frac1e (T/M)^{d_0}\min(R_*,1+S/T).
\]
Here the Voronoi scalar H_0 and the common \(\Lambda_a^{-\theta}\) are already separated, so the displayed formula includes the actual \((M/T)^{2\theta}\) weighting but not a P factor. The bound also follows by spacing of the reciprocals modulo s, since \(0<|\ell|\ll_* R_*<s\); for T small use the pointwise \(R_*\) limit. Large T tails are taken to arbitrary order. For T≤S, \(P^2T^2/S^3\ll1\), and
\[
 (T/M)^{d_0}\min(R_*,S/T)
          \le R_*^{1-d_0}(S/M)^{d_0}
          =R_*^{-(1-4\theta)}e^{-d_0}.
\]
For T≥S the minimum in the norm bound is O(1).

First restrict \(e_A\le A^{z_0}\). The *true* divisibility before widening gives \(e\ll_* A^{z_0}F_*\), so in both maps of §2
\[
 P T\ll_* P S^2 e/H_0
          \ll_* A^{z_0} S^2 F/H .
\]
This identity is why neither \(\delta\) nor \(P\) remains in the rectangular loss: \(P F_*/H_0=F/H=A^{-(2q-1)+o(1)}\). Summing 1/e in any actual dyadic set costs at most a logarithm. Thus the relative second-square cost is
\[
             \ll_* P^{-1}(1+A^{2z_0} S(F/H)^2).                    \tag{3}
\]
Its worst exponent is −.002550.

For \(e_A>A^{z_0}\) do **not** amplify the support. Use the old scalar \(P^{-1}\sum_a\zeta_a\lambda_f(a)\) and the distinct #467/#469 column bound for fixed e, \(1/e+R_*/S^{3/4}\). For fixed e_A the 1/e part over this dyad costs O_*(1/e_A); the other part is \(O_*(F_*R_*/S^{3/4})\). The divisor-many e_A and dyads cost only small losses. Hence the relative square bound is
\[
                    \ll_* A^{-z_0}+F_*R_*/S^{3/4}.                 \tag{4}
\]
Its worst exponent is −.002500. Proof (4) uses the real e list collected before the positive widening, not a false divisibility of e by the widened g.

## 4. Main-row axes, zero ℓ, and high e

For e≥H_0, use the original high-v estimate of #469, summing e divisor-level in the true positions and using the original scalar bound for the a sum. On the dyadic difference length \(|k_0|\asymp H_0 S/\Delta\), its relative square is
\[
 \Delta^{2\theta}(1+H_0/(\Delta e))(1/H_0+1/(\Delta e))
          \ll_* (S H_0)^{2\theta}/H_0 .
\]
This is at most \(A^{-.06353046875+o(1)}\). The untransformed \(\ell=0\) mode in the low-e Voronoi calculation retains the original relative \(H_0/(S e)+1/S\); the actual-position e sum is divisor-level. Hence it costs at most \(A^{-.087390+o(1)}\). Neither is an arbitrary signed masking of the new m-columns.

The added h_1=0 or h_2=0 axes, with \(k_0\ne0\), must be subtracted in the **same** low spectral cutoff and with the same a and e masks as used for the complete transform. In the main row \((e,s t)=1\), so the varying nonzero digit is e times an integer \(|j_0|\ll_* H_0/(\Delta e)\). The spectral index is the fixed prime s times \(j_0\) (or the fixed prime t, when the labels are swapped). First separate a/P, j/J and \(j_0/(H_0/(\Delta e))\) on this difference dyad using the original #469 §3/#351 derivative bounds; the loss is the same \(\Delta^\theta\). Do not drop the divisor condition before forming this axis column. Its support has length \(\ll_* S H_0/(\Delta e)\) and its coefficient square sum is \(\ll_*H_0/(\Delta e)\); empty integer windows contribute nothing. With s fixed (or fix t on the other axis), this is a common second column. Apply both Hecke maps of §2 to it as well. #438 allows arbitrary coefficients at multiples of the **fixed** level prime, so no unproved unramified assertion at that prime enters. In the other axis one switches which prime is fixed, never letting the marked multiplier vary inside #438. The normalized cost per e is at most
\[
 \frac{\Delta^{2\theta-1}}{P H_0 e}
           +\frac{\Delta^{2\theta-3} P H_0}{S e^3}.                  \tag{5}
\]
This sums over all eligible e up to logarithms, even with both e_A regions restored, and has maximum exponent −.069390. The true zero difference \(k_0=0\) was not added (the two axes cannot meet except at the excluded origin). This verifies the exact difference between the extended Voronoi sum and its genuine two digit axes.

## 5. The two exact correction rows

For correction I fix a before Cauchy, retaining a|g. The number of (s,t) with \(a\mid(s-t)\) is \(\ll S^2/P\), since a∼P≪S. For each such distinct pair the real g, e and disjoint-block multiplicity is at most divisor-level. The **first** actual square of #287(5) is therefore \(O_*(S^2/P)\): apply its per-level \(1+\sqrt{B/e}/Q\) bound with \(B=Ag/a\). The **second** square may use #469 unchanged, widening t only after its nonnegative expansion and costing \(O_*(S^2 J H_0^2)\) at fixed a (with the stated \(\Lambda\) factors outside). On summing a by triangle, its \(P\) count was already in H_1; there is a net \(P^{-1/2}\) relative to (1). This is not a density gain on the extended t square.

For correction II, fix a; necessarily a∤A g, hence a∤e, and \(v=a e\). The actual constraint \(a\mid k_0\) remains encoded by \(v\mid k_0\). For \(v\ge H_0\) use the preceding \(O_*((S H_0)^{2\theta}/H_0)\) estimate on true positions. For \(v\le H_0\), the actual axis bound is
\[
 \Delta^{2\theta}(1+H_0/(\Delta v))/(H_0\Delta v)
           \ll_* (H_0 v)^{-1}+v^{-2},
\]
and the zero mode is \(O_*(H_0/(S v)+1/S)\). These use \(v\ge P\) and divisor-level summation on the actual positions. For the nonzero Voronoi modes use #469's old \(1/v+R_*/S^{3/4}\) charge. The valid number of v on a dyad \(v\sim aE\) is \(O_*(\min(E,F_*))\), counting the actual e **not** arbitrary v. Thus the sum of 1/v costs at most \(O_*(P^{-1})\); the other part costs \(O_*(F_*R_*/S^{3/4})\). Its combined relative second square saves \(P^{-1}\) (worst exponent −.018). After summing the true a and inserting (1), each correction row has worst relative exponent −.008765.

## 6. Quantitative conclusion and unclaimed parts

The checker evaluates all 64 rational corners, allowing the enlarged \(\xi\) endpoint .01801. The \(1+\sqrt{A F_*}/S^2\) term is uniformly bounded (its nonconstant exponent is at most −.005070). The weighted main row, by (1) and the worse of (3), (4), (5), and the old zero/high-e pieces, has worst exponent −.001015. Both corrections are stricter. In particular the **whole genuine equal-amplifier, nonzero unit-j, low original Maaß contribution** to #440(3) on this alternative #531 frame admits a fixed power saving. All small losses and tails can be fixed after this margin is established.

For orientation only, the original #468/#469 estimates retaining the prefactors of (1) already save on the corresponding low-Maaß \(\delta\ge A^{.00040}\), \(G\le F_*A^{-.00040}\), or \(J\le S A^{-.00075}\) blocks (individual relative exponents −.000165, −.00012125, −.00005796875). They are local to this signed comparison. The true different-amplifier small-δ, top-G, top-J unit piece remains; none of the equal-amplifier Hecke merging asserts a bound for it. Use the original row/spectral decomposition, not subtraction from any J, D8, or peer XY norm.

[Exact exponent and formal Hecke merge audit](check_first_box_470_equal_amplifier_hecke.py).
