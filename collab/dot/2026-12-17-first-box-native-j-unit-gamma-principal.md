# Native first-box J, \(R=1\): principal at the genuine large lift prime

This is an additional payment **under Dirichlet GRH**, in the same positive comparison as [the pre-Cauchy digit cut](2026-12-17-first-box-native-j-pre-cauchy-digit.md) and [its two overlaps](2026-12-17-first-box-native-j-unit-gamma-overlaps.md). It uses the true first-box short companion \(e=j_1P_1\) with its actual prime and separated smooth weights, not an arbitrary coefficient on an integer of size B. There is no transfer to \(R=P_0\). The true both-distinct remainder will also be multiplicatively nonprincipal at the large prime \(P_0\).

## 1. Exact principal projection with a specified lift representative

Keep \(b=j_0P_0\), \(j_0\le J_*:=A^{.00262+o(1)}\), \(P_0\nmid j_0\); retain log-size profiles. Let \(c=ur\), \(C_0=NV_b\), \(S=B V_b\), true \(x_0=A g\overline{d_0}\bmod c\) as before. Since \((b,c)=1\), take the lift \(x^{(0)}=x_0\bmod c,\ x^{(0)}=0\bmod b\). This representative may be nonunit modulo b; J's true lift square allows this. Group the lift frequencies by \(\gamma=a\bar v\bmod b\), \(P_0\nmid a\) after the linear deletion. At this specified representative the grouped coefficient is
\[
 F_\gamma(c,x_0,b)=
 \sum_{\substack{v=e s,\ (v,c b)=1\\
                   a\bar v=\gamma\ (b),\ P_0\nmid a}}
 z_{v,a}\,e_c\!\left(a x\bar v\right),\qquad x=x_0\bar b\bmod c .
\]
Indeed \(\mathrm e_{cb}(a x^{(0)}\bar v)=\mathrm e_c(a x_0\overline{b v})\); the b-factor of CRT is 1 at this lift. The full lift sum has factor b and equals \(b\sum_{\gamma}|F_\gamma|^2\).

For each \(\gamma_0=\gamma\bmod j_0\) (including nonunits at the small part) project onto the constant function on \((\mathbb Z/P_0)^*\), in the ordinary additive-array norm at this fixed representative. The exact principal part of \(W/B\) is the sum, over the true \(c,x_0,b,\gamma_0\), of
\[
    \frac{b}{B(P_0-1)}\,|T_{b,\gamma_0}(c,x)|^2,\qquad
 T_{b,\gamma_0}(c,x)=
      \sum_{\gamma:\ \gamma\bmod j_0=\gamma_0,\,P_0\nmid\gamma}F_\gamma(c,x_0,b).
\]
Thus \(T\) is the same smooth common table with the retained congruence \(a\equiv\gamma_0 e s\bmod j_0\). The original right gates reduce to \((s,c)=1,\ (e,j_0)=1,\ P_1\ne P_0\), together with the unchanged independent gates; \(s,u,r\) are longer than b or e, and \(s\) occurring as a true level prime is still excluded. **Nonunit e residues modulo \(j_0\) never enter the actual table**, and are not added to its principal or correction columns.

Over fixed \(j_0\), the map \((c,x_0,b)\mapsto(c,x_0\bar b)\) has divisor-level multiplicity, including \(P_0\mid g\). In fact equality at fixed c is equality of the reduced fractions \(g/(d_0b)\): the cross height is \(O(N F B)\ll c\), and prime sizes fix \(u,r\) from c. Since \((g,d_0)=1\) and \(d_0\gg b\), the unique prime of size N in the reduced denominator is \(d_0\). If \(P_0\nmid g\), \(P_0\) also survives and is identified above the fixed tiny part \(j_0\). If \(P_0\mid g\), it must divide the known nonzero integer \(u-d_0\); there are divisor-many P0 choices (and likewise one may enumerate g dividing this difference). Each choice of \(b=j_0P_0\) gives \(g\) from the exact fraction, then \(\ell\). This proves the multiplicity even in the canceled case. At fixed \(j_0\) the number of actual sample positions is \(\ll_* C_0 N B/j_0\).

## 2. GRH mark multiplier and the large principal projection

Remove the two masks \(P_1\ne P_0\), \(P_0\nmid a\) by exact linear inclusion-exclusion in T; bound the resulting four contributions in the positive norm by triangle. Keep \((e,j_0)=1\) throughout. In the unmasked column \(T\) is common for **all \(b=j_0P_0\)** at fixed \(j_0,\gamma_0\), with its argument \(x=x_0\bar b\). Here use the original separated real modes as in [peer I's preparation](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c411030b2e8a706735ab48b469fc799908d690cc/collab/dot/2026-12-16-first-box-handoff.md#L4872-L4886): after \(v=e s\), separate any remaining smooth dependence on \(v/S\) and \(a/H\) in \(e/B,s/V_b,a/H\) by common Fourier modes. Logarithmic derivative costs are absorbed in the mode tails. Fix \(j_1\) in \(e=j_1P_1\), so the true \(\mu(e)=-\mu(j_1)\), the prime \(P_1\) has its original interval/normalized smooth cap and possible logarithmic weight, and independent unit exclusions are unchanged. This is not a GRH bound for arbitrary prime weights. One may truncate Schwartz tails to \(|a|\le H A^\epsilon<\min(u,r)\) for the following estimates.

Expand \(a=\gamma_0 e s\bmod j_0\) with additive \(\omega\bmod j_0\), with coefficient \(1/j_0\), then split \(e=\eta\bmod j_0\) over its true unit classes. The inner single-long-prime table \(T_0(c,X)\) now has weight \(e_{j_0}(\omega a-\omega\gamma_0\eta s)\) and no e or \(P_0\) dependence, and the mark e acts by \(X=x\bar e\). The additive twist is entirely in the common \(T_0\) table after fixing \(\eta,\omega\): #573 applies to it with arbitrary bounded joint coefficients and lengths \(V_b,H\). In particular its fourth norm squared over the full \((c,X)\) array is
\[
      \ll_* C_0 V_b H
\]
since \(V_b^3 H\ll C_0^2\). This estimate and Fourier separation are uniform in the actual \(\omega,\gamma_0,\eta\).

For a nonprincipal \(\chi_c\), the mark multiplier restricted to \(\eta\) has size \(\ll_* B^{1/2}J_*^{1/2}\). To see this, expand the progression modulo \(j_0\) in Dirichlet characters on its **unit group**, with sum of absolute Fourier coefficients 1. At fixed \(j_1\) the prime sum at scale \(B/j_1\) involves \(\chi_c\) (or its conjugate) times the character modulo \(j_0\). This product is nonprincipal since \((c,j_0)=1\) and \(\chi_c\) is nonprincipal; it can be imprimitive. Dirichlet GRH gives the \(\ll_*(B/j_1)^{1/2}\) bound uniformly in polynomial-size conductors, by the [explicit formula under GRH, Goldmakher, proof of Proposition 2.1](https://web.williams.edu/Mathematics/lg5/SCS.pdf#page=5) and partial summation in the actual normalized cap. Passing to an inducing character changes at most divisor-many prime factors of the modulus, and the original A exclusions also cost only a small power. Summing \(j_1^{-1/2}\) proves the multiplier bound. The trivial \(L^\infty\) mark bound is \(\ll_*B\). For this mark convolution composed with removal of the mean in \(x\), orthogonality at each c and interpolation between \(L^2\) and \(L^\infty\) give an \(L^4\) bound \(\ll_* B^{3/4}J_*^{1/4}\); subtracting the mean is a contraction in \(L^2\) and costs at most two in \(L^\infty\). This is uniform over the true c and hence also in the averaged fourth norm. Full \((c,X)\) expansion in the #573 norm is used only **after** this uniform convolution norm, not for a c-dependent kernel.

The \(\chi_c\)-principal part is pointwise \(\ll_* S H/C_0\) even with the tail gate: each nonzero digit in the cap is a c-unit, the Ramanujan sum on \(c=ur\) is 1, and there are \(\ll_* SH\) actual records. Summing the weights \(O(j_0/B)\) over \(\gamma_0,b,j_0\) costs \(O_*(J_*^2)\), so this is relatively \(O_*(J_*^2 H^2/C_0^2)\).

For the nonprincipal part the \(\omega\)-sum is averaged and triangle in \(L^4\) in \(\eta\) loses at most \(j_0\), hence the fourth norm squared at fixed \(j_0,\gamma_0\) is at most
\[
       \ll_* j_0^{2} B^{3/2} J_*^{1/2}\, C_0V_bH .
\]
The factor \(b/[B(P_0-1)]\) is \(O_*(j_0/B)\). Use the recovered left sample multiplicity and Cauchy on its \(\ll_* C_0 N B/j_0\) positions, then sum \(\gamma_0\) and all \(j_0\). The cost relative to \(C_0 N S^2\) for \(W/B\) is at most
\[
       \ll_* \frac{H}{S}\sqrt{V_b}\, J_*^5 .
\]
Here the per-\(j_0\) weight after \(\gamma_0\) is \(j_0^{7/2}\), summed with the outside \(J_*^{1/2}\); the b-dependent weight and the true number of positions have not been charged twice.

## 3. Exact mask corrections, and disjoint overlap order

For the correction \(P_1=P_0\), at each fixed \(b\) keep each of the at most \(J_*\) genuine \(e=j_1P_0\) separately, carrying all its tail digit restrictions. Its phase is the single-long table at the true \(x/e\); the fixed-b sample map stays injective at fixed e. #573, \(m=2\), with \(V_b,H\) and capacity \(C_0^2\) applies. Triangle in the true weighted \(L^2\) on the left sample costs at most \(J_*^2\) in the squared norm. Summation over \(\gamma_0,b,j_0\) with the principal weight costs \(J_*^2\) again. This correction is at most
\[
   \ll_* J_*^4\,\frac{V_b H}{S^2}\sqrt{V_b}.
\]

For the correction \(P_0\mid a\), set \(a=P_0h\), \(0<|h|\lesssim H/P_0\), and use \(x_0\overline{j_0}\) as the true unit sample, because the exponent \(e_c(a x\bar v)\) becomes \(e_c(h x_0\overline{j_0 v})\). All actual tail restrictions and the optional intersection \(P_1=P_0\) are just bounded coefficients at fixed b, \(\gamma_0\), common over this left sample. The same fourth moment with \(S,H/P_0\) gives, for each of these two pieces,
\[
 \ll_* J_*^2\,\frac{H J_*}{B S}
      \sqrt{\frac{C_0^2+S^3 H J_*/B}{C_0N}} .
\]
The sign of the intersection is the opposite one in the original linear inclusion-exclusion, prior to norm bounds. Nonzero \(a\) becomes nonzero h; the zero digit is not silently added.

The full principal norm and all originally grouped principal norms are nonnegative. For combination with the two earlier overlaps, apply the principal and complementary orthogonal projections **within** each positive same-long group (fixed s), or each positive same-short group (fixed \(P_1\)), or the positive fixed \((s,P_1)\) group. Keep whole groups until after projection. Each such principal norm is bounded by the corresponding unprojected group by contraction. Same-long grouping and the intersection groups are bounded by the same-long proof; the full same-short group consists of its earlier signed distinct-long part plus the intersection, with both independently bounded. Then exact inclusion-exclusion subtracts the two projected overlap norms and adds their projected intersection. In particular no contraction is asserted on a signed \(s\ne t\) piece. The final both-distinct covariance has only \(\gamma\) multiplicatively nonprincipal at \(P_0\), in the standard unit basis at the specified lift, not a new small-tail primitive character assertion.

In the same native 64-corner frame the conditional relative maxima are: genuine principal main \(-.0142575\); \(P_1=P_0\) correction \(-.0793275\); \(P_0\mid a\) and its intersection, two capacities \(-.0819475,-.0355275\); x-principal \(-.74476\). The shape input \(V_b^3 H/C_0^2\) has maximum exponent \(-.03458\). These are relative \(W/B\) (squared original ratio) bounds. The simultaneous both-distinct, multiplicative nonprincipal at \(P_0\) residual remains open.

[Finite phase/projection, canceled-prime injection and frame check](check_first_box_native_j_unit_gamma_principal.py). No analytic estimate is formalized.
