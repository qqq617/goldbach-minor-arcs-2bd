# One-sided payment of the entire one-share unequal-angle constant branch

This is a bound for the **real upper contribution** to the same positive shared \((h,a)\) rank-one covariance of [RankOneSameDirection](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneSameDirection.md) and [RankOneSharedRoles](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneSharedRoles.md). Fix the actual color palette before taking that covariance. This pays the exact constant summand \(-1/p^2\) in
\[
     D_p(z)D_p(z')=-p^{-1}\{D_p(z)+D_p(z')\}-p^{-2}\quad (z\ne z')
\]
for exactly one shared right prime p at a genuinely unequal original integer angle, with all other original tuple gates. Work on the **whole** applicable class, **no \(\lambda_2\), shortest-phase, or direction-pair mask**. The two linear centered summands are not estimated here. The estimate is one-sided, not an absolute bound or a signed deletion in the original linear rank-one sum.

## 1. Exact conjugate packet and square

At a shared outer frame \(f,d,\nu,a_r,h,a\), fix its real modes and one shared role i. For a true prime \(p\) in that role and an original signed angle integer z, let \(\mathscr T(p,z)\) be the actual set of eligible original right tuples whose ith slot is exactly \((p,z)\). Keep the genuine per-tuple rank-one direction restriction and \(t\nmid\nu\xi_0\) of the defining covariance if present. These are conditions on each tuple separately. A tuple's real/prime/digit coefficient \(w(\tau)\) includes its actual angular test for z and the remaining slot tests, its genuine \(S/q\), and all bounded normalized real mode factors on the shared dual frame. Define
\[
 v_z=\sum_{\tau\in\mathscr T(p,z)}
          w(\tau)\,1_{(a,Q(\tau))=1}
                  \prod_{\ell\ne i} D_{p_\ell}(z_\ell) .
\]
Here \(D_{p_\ell}(z_\ell)=1_{p_\ell\mid dh-A_0-dac z_\ell}-1/p_\ell\) is the actual dual center at the frame, and c is the original \(f/a_r\). Omit **only** the ith center; its true output \((a,p)=1\) is still in the underlying a-unit gate in \(v_z\). First and second copies use \(v_z\) and its **actual complex conjugate** \(\overline{v_{z'}}\), including all real-mode signs. Any real left weights outside this covariance are handled by its original positive Cauchy envelope. Do not replace the second copy by an independent sign or a different modal coefficient.

Temporarily allow the other three roles to share or not share, without a pair-dependent selector. Ordered distinct angular labels at the common p give the exact constant expression
\[
 -\frac1{p^2}\sum_{z\ne z'}v_z\overline{v_{z'}}
      =-\frac{1}{p^2}\Big|\sum_z v_z\Big|^2
                            +\frac1{p^2}\sum_z |v_z|^2
      \le \frac1{p^2}\sum_z |v_z|^2 .
\tag{1}
\]
This is a real inequality on the **sum** of the signed constant expressions, not a termwise sign claim. The whole Schwartz tails may be compacted in the original genuine integer angle support with arbitrary-power error, so two unequal original angles cannot be congruent at p; the exact local identity applies using the actual a-unit and c-unit. If two tuples with this same p had the same geometric primitive direction, its actual \(\xi_0\) is a p-unit and would force \(z=z'\bmod p\), hence \(z=z'\) on that signed \(o(p)\) support. Thus unequal-angle pairs never need a same-direction deletion in (1). We have not restricted (1) to a metric or shortest-phase subset of pairs.

## 2. Its diagonal and the exact shared-prime correction

At each fixed \(p,z\), the same genuine local readbacks give
\[
         |v_z|\ll_*\prod_{\ell\ne i}L_\ell=P_\theta/L_i .
\]
Indeed for every remaining true centered spike its prime divides the nonzero \(dh-A_0-dac z_\ell\); sum over its genuine signed angles then recover that prime divisor-many. For a harmonic use its actual \(1/p_\ell\) against a true \(O(S)\) dyad, and preserve all output right-unit gates. The common prime/angle weight \(w(\tau)\) at the omitted slot has a uniform Schwartz envelope at \(L_i\). Its square-sum therefore contributes only \(O_*(L_i)\) angles. Summing (1) over the true shared prime dyad gives the pointwise covariance upper bound
\[
                       O_*(P_\theta^2/(S L_i)).
\tag{2}
\]

To restore the exactly-one-shared-role sector subtract the **literal** union of additional shared roles from the left side of (1). Partition that union by its first other shared role j in a fixed role order. Every retained extra cross term still has the same actual constant \(-1/p^2\) at role i, not the original product of its two centers. There are two genuinely independent original integer angles at this omitted shared slot; its true p cost is
\(\sum_{p\sim S}p^{-2}\,O_*(L_i^2)\ll_* L_i^2/S\).
At the extra shared role j, the real complete local factor is **still** its two centered factors. Expand its four exact spike/harmonic combinations: two spikes force an actual same integer angle because the shared a,d,c are p-units, one shared prime is recovered from the nonzero carrier, and its total cost is \(O_*(L_j)\); one or two harmonics give \(O_*(L_j^2/S)\ll_*L_j\). Every other role is handled as in the existing shared role covariance proof, retaining the literal primes/angles until the positive estimate. Thus the **actual constant overlap correction** at fixed j is bounded absolutely by \(O_*(P_\theta^2/(S L_j))\). This bound is applied to bounded constant coefficients and genuine centers in exactly this covariance, not to the signed whole shared-role expression multiplied by an arbitrary mask. The partition by first j may then be upper-bounded absolutely without summing overlapping signed contributions. Additional overlaps only improve or can be dropped in this positive count.

Both (2) and the correction consequently have a covariance saving \(S L_*\), where \(L_*\gg_* L_q\) is the actual relevant role width. The same common \(h,a\) integration and rank-one covariance normalization of RankOneSharedRoles apply, since all weights are held on those genuine frames. With \(P_\theta=L_q\prod_{p\text{-roles}}L_i\), the remaining angular multiplier at the original final linear scale is
\[
 L\left(\frac{\prod_{p\text{-roles}}L_i}{L^3}\right)^{1/2}
       (S L_*)^{-1/4}
          \ll_* S^{-1/4}L^{3/4}\ll_* L^{1/4}.
\]
The last inequality is exactly the original \(K\gg_*\sqrt S\) condition. Thus the upper contribution is strictly paid with the same enclosing exponent
\[
      (.0085-.1340)/2+.1500925/4=-.025226875
\]
and actual summable b,g weights. This crucially uses the negative square **globally** on the applicable pair class before any shortest-basis, \(\lambda_2\), A₀-phase or asymptotic lattice mask. It therefore removes the constant summand only as a one-sided upper bound for the defining positive covariance. The two genuinely signed seven-active linear terms and the primitive-b critical zero-share part are unchanged.
[Exact finite checker](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneOneShareConstantCheck.py).
