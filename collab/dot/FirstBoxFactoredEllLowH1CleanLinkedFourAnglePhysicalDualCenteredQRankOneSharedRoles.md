# Shared-prime slices of the same dual rank-one positive covariance

Use the **same** dual additive positive covariance, same shared \(f,d,\nu,a_r,h,a\) frames and admissible rank-one right tuples of [RankOneSameDirection](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneSameDirection.md). This annex bounds, in absolute value, the two literal covariance slices

1. at least three shared actual right prime roles;
2. exactly two shared actual right prime roles, with unequal original integer angles in at least one shared role.

They apply also after restricting to different geometric directions, by performing the absolute expanded count on that subset. They do **not** remove terms from the original signed rank-one sum. Zero/one shared prime and the exactly-two case with both angles equal remain open in this comparison (except already bounded same-direction terms).

First use the standard exact fixed-palette expectation on the original right tuples: assign each prime one of the four named role colors, average the restricted linear right expressions with the fixed factor \(4^4\), and form the positive covariance separately in each palette. Because each original tuple has four distinct actual primes this is an exact averaging of the linear comparison before its Cauchy step. Inside each resulting positive square, any shared prime must have the same original role in its two copies. We do not assert that squaring after the palette average equals averaging the squares. All ensuing bounds are uniform in the palette and keep the genuine angle weights where they occur in the exact dual expression.

## 1. Local count on the two actual copies at common dual address

The true centered dual factor at an actual right slot prime \(p\) and signed integer angle \(z\) is
\[
  1_{p\nmid a}\left(1_{p\mid C(z)}-1/p\right),
  \qquad C(z)=d h-A_0-d a c z,\quad c=f/a_r .
\]
These are exactly the original transformed genuine \(\xi\)-unit centers. Here \(A_0\ne0\bmod d\), so \(C(z)\ne0\) including genuine \(z=0\), either sign, or \(h=0\). The local a-unit and the actual units \(d,c\) at a right p are kept. Write \(L_i\) for the genuine organic angular width of role i (use \(L_q\) in the synthetic q role); original smooth tests have uniform Schwartz bounds at those signed widths. As in the antecedent comparison, cap right angle representatives on an effective \(o(p)\) signed aperture before any “same integer” inference. The discarded Schwartz tails are arbitrary-power small in the full dual positive square: all surviving dyadic arithmetic ranges have polynomial volume, and at a tail coordinate fixed stronger decay at its actual width dominates all the other finite factors. Equivalently sum such tails with growing dyadic decay. No two retained unequal integer angles can be congruent modulo their true p, including opposite signed angles, since their absolute difference is \(o(p)\).

Expand the four centered factors in each copy into its literal \(2^4\) spike/harmonic patterns, thus retaining every \(16\times16\) pair pattern and the original factors \(1/p\) of each harmonic occurrence. Take absolute values only in these covariance slices. For an unshared role each copy costs \(O_*(L_i)\): at a true spike choose a signed angle then recover p from the polynomial-height nonzero \(C(z)\); at a harmonic sum the honest \(1/p\) over its true prime dyad and angles. There is no estimate for an own-prime coefficient by differentiating it.

For a shared prime at role i:

* **Two spikes.** Subtract the two true local congruences to get \(p\mid d a c(z-z')\). The actual units imply \(z=z'\) as integers on the organic caps. Each common signed angle then permits divisor-many p from the same nonzero carrier. The weighted cost is \(O_*(L_i)\).
* **One spike and one harmonic**, either ordering. Choose the genuine spike angle and recover p, then use all actual other angles at expense \(O_*(L_i/p)\). The bound is \(O_*(L_i^2/S)\).
* **Both harmonic.** Sum the true shared prime once with \(1/p^2\), giving \(O_*(L_i^2/S)\).

Thus the shared role costs \(O_*(L_i)\), not \(L_i^2\); when that role is required to have **unequal integer angles** the double spike is empty and its cost is \(O_*(L_i^2/S)\). These pointwise positive bounds hold for every pattern on the actual paired tuples; further direction or matching flags can be kept in the counted subset and bounded by the unrestricted local products only after taking absolute values. In the exactly-two slice partition by the first designated unequal shared role if both are unequal, so there is no signed union inequality.

## 2. Original comparison and strict target

Put \(P_\theta=L_q L_0L_1L_2\). At a fixed quality-controlled dual frame, the absolute sum over a selected pair of tuples is \(O_*(P_\theta^2/B_{\rm sav})\). In slice 1 use \(B_{\rm sav}=\prod_{i\ {\rm shared}}L_i\); in slice 2 use \(B_{\rm sav}=S L_j\) where j is the other shared role. This is a statement for the actual local pattern expansion at their common address, not a smallness assumption about either separate wave. Superfluous overlap flags can now only decrease this positive upper bound.

Exactly as in RankOneSameDirection, the common front is \(\mathcal K/(a_r T)\) and the true dual address count is \(O_*(T\,a_r E/f)\). Thus the selected part of the positive comparison square, with the outer Cauchy address count, contributes at most \(O_*((E\mathcal K/f) P_\theta/\sqrt{B_{\rm sav}})\) before outer left-frame sums. The genuine \(d=f t\) and \(\nu\) counts, divisor-many \(a_r\mid f\), and \(\sum_{f\ge F_1} f^{-2}\ll1/F_1\) give the ratio
\[
       O_*\!\left(\frac{E}{F_1 X}
                     \frac{\mathcal K P_\theta}{S L^3}
                     B_{\rm sav}^{-1/2}\right)
\]
relative to \(WJ_0 S X L^3\). Take the original linear square root and use \(\mathcal N_4\sqrt{E/(F_1X)}\asymp_*(J_0/(F/G))\sqrt H L/(b^2g^2\sqrt{F_1})\). The remaining angular factor is
\[
             L \left(\frac{L_0 L_1 L_2}{L^3}\right)^{1/2}
                            B_{\rm sav}^{-1/4}.
\]
Sort the three p widths \(\ell_1\gg_*\ell_2\gg_*\ell_3\), with \(\ell_i\ll_*L\) and \(L_q\asymp_*\ell_3\). In slice 1 the smallest possible triple product is \(\asymp_*L_q\ell_2\ell_3\), and a fourth shared width is \(\gg_*1\); the displayed angular factor is at most
\[
       O_*(L^{-1/2}\ell_1^{1/2}\ell_2^{1/4}
                         (\ell_3/L_q)^{1/4})=O_*(L^{1/4}).
\]
In slice 2 the other shared width is \(\gg_*L_q\), so the factor is at most \(O_*(S^{-1/4}L^{3/4})\), also at most \(O_*(L^{1/4})\) because \(L^2\ll_* S\) on the original \(K\gg_*\sqrt S\) scale. No artificial equality of unequal angle widths is used. With \(H\le A^{.0085}\), \(F_1\ge A^{.1340}\), \(L\ll_* A^{.1500925}\), \(J_0/(F/G)\ll_*1\), and summable original \(b^{-2}g^{-2}\), both sectors have normalized exponent at most
\[
        (.0085-.1340)/2+.1500925/4=-.025226875.
\]
The remaining shared role slices and all genuine high inducing signed off-diagonal remain outside this proof.
[Exact shared-prime pattern checker](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneSharedRolesCheck.py).
