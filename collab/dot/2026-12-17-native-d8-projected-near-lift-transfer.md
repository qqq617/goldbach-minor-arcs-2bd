# Same-CRT near-lift collisions in the new native high-projected distinct-eight

Use the true composite-\(R\) one-axis auxiliary norm, its [joint low spectral legs](2026-12-17-native-d8-joint-low-spectral-legs.md) and [the Bernoulli repeated-label transfer](2026-12-17-native-d8-bernoulli-projector-transfer.md). All projections are on the same native physical \(u\times R\) grid; in particular here the right high projector is the orthogonal complement of the low-effective-conductor subspace. This is a separate estimate on the actual new projected distinct-eight, not a transfer of an original two-true-prime signed mask.

Keep \(c=uR\asymp C=NS,\ u\asymp N\) prime, \(R\asymp S\) integer, \((u,R)=1\), the original weights, true \(d\ne0\) angular corners, and eight distinct right prime roles. In different corners mark any two actual signed-oriented Poisson integer lifts \(n_i=p_i h_i\) and \(n_j=p_j h_j\) satisfying
\[
           n_i\equiv n_j\pmod c,\qquad |n_i-n_j|\le c L_*,
           \qquad L_*=A^{.0014}.                               \tag{1}
\]
The congruence forces the same full CRT position. The union of these events pays
\[
 \ll_\epsilon
     A^\epsilon (S/N) L_*^4\,\mathcal V_4
    +\left(A^\epsilon (S/N)L_*^4\mathcal V_4\right)^{1/2}
         (M_P+L_{\rm rep})^{1/2},\qquad
       \mathcal V_4=N^2 S^7H^4 .                              \tag{2}
\]
Here \(M_P\) is the current high-projected positive fourth norm and
\(L_{\rm rep}\) is the established native unprojected repeated-label budget. Since \(.0056+\max(\sigma-z)=.015835\), there is a strict .000165 margin to .016; Young removes (1) in the new projected distinct-eight together with the Bernoulli repeat transfer, without claiming any bound on the complementary signed term. This is not a wide single-axis difference condition. The hats and original \(d\ne0\) condition are retained, and the projected remainder stays at its actual original weights.

## 1. Full-grid colored single-cap moments needed here

For a fixed color with arbitrary bounded prime-slot weights (independent of the level and position) and true smooth cap(s) in the digit, write \(T(c,X)\) for its original sum at \(X\bmod c\), with true excluded primes \(p\mid c\) omitted. On \(X\ne0\),
\(\sum_p|T_p(c,X)|\ll A^\epsilon S\): by exact digit Poisson, \(p h=X+c k\) in a slot of actual scale \(L\) implies \(O(S/L)\) k's in the Schwartz bulk, and each nonzero \(X+c k\) has only divisor-many p choices. The \(L\) amplitude cancels its window; dyadic tails sum by sufficiently many powers. No lower bound on the additive order of \(X\) is needed.

Uniformly over these fixed colors,
\[
 \sum_{c}\sum_{X\ne0\bmod c}|T(c,X)|^2\ll A^\epsilon C^2 SH,\qquad
 \sum_{c}\sum_{X\ne0\bmod c}|T(c,X)|^4
             \ll A^\epsilon C^2(SH)^2\,(S/N).                 \tag{3}
\]
Here levels are ordered \((u,R)\) with the actual positive bounded weights. To verify (3), use the unit moment [573(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md) only after reducing \(X\) by its exact gcd with \(c\). At most divisor-many \(u,b\) lead to the same reduced modulus \(c'=u b\). Any additional right prime divisor of the *original* level not excluded by \(c'\) amounts to only \(O(1)\) prime choices per level; their actual pointwise bounds are \(O(H)\). Taking powers after adding this correction costs at most \(O(C^2 H^m)\) for \(m=2,4\), within (3). Thus (573) is used with its own fixed table, not with a moving arbitrary prime subset.

If the left coordinate \(x\ne0\), the reduced modulus is \(c'=u b\) with \(b\mid R\). For \(b\asymp B\), multiplicity of the original \(R\)'s is \(O(S/B)\), and \(c'\asymp N B\). The unit second moment with this multiplicity is \(\ll A^\epsilon C (N B) SH\), since \(N^2\gg SH\). For the fourth relative to \(C^2(SH)^2\), the better of the unit fourth moment and the unit second moment times the pointwise bound gives
\[
     A^\epsilon\min\left( B/S+\frac{S^2 H}{N^2B},\ \frac BH+\frac{S}{N^2B}\right).
\]
The secondary term \(S/(N^2 B)\), from \(SH\) in the unit second moment multiplied by \(S^2\), is bounded by \(S/N\) for all \(B\ge1\). If \(B\le S H/N\) the first part of the second envelope is \(\le S/N\); otherwise the first envelope is \(O(S/N)\). Sum the dyadic B's.

On \(x=0,\ X\ne0\), reduce to \(m=R/(R,y)>1\), with multiplicity \(O(S/m)\) at a reduced dyadic modulus. Use each actual digit cap \(L=H,H_0\) with \(a=0\) deleted separately, which is exact since these coefficients cancel in the real high pass. For \(m<L A^{-\epsilon_0}\), full smooth digit Poisson is arbitrary small on a reduced unit phase, and removing the artificially inserted zero digit leaves \(O(S)\). Including all original \(R\)'s this costs \(O(LS^3)\) in the second moment for one \(u\). For \(m\gtrsim L A^{-\epsilon_0}\), the unit second moment with multiplicity is \(\ll A^\epsilon S(m+SL/m)SL\ll A^{O(\epsilon+\epsilon_0)} S^3 L\), also for the combined modes after Minkowski. Sum over \(u\) for \(O(A^\epsilon N S^3H)\). Multiplying by the pointwise \(S^2\) gives \(O(A^\epsilon N S^5H)\) in the fourth moment, smaller than its budget in (3) because \(S/(NH)\ll1\). Fix the preliminary losses below the final margin. Mixed free slots are handled by Cauchy or by the same individual (3), without moving a slot cap with the physical position.

The entire native angle table \(U\), for any fixed permitted coloring, also has \(\sum_c\|U_c\|_F^2\ll A^\epsilon C^2(SH)^2(S/N)\). The full-angle off-origin part follows from (3) and pointwise same-prime corrections. For the genuine same-lift \(B_0\) off origin use \(p q n=X+c k\): fixing each of the \(O(S/J)\) k's at actual scale \(J=\max(L_p,L_q)\) recovers all \(p,q,n\) by the divisor bound on the same nonzero integer. Thus \(B_0(X)\ll SH\) off origin uniformly with arbitrary dyadic tails, while its \(L^1\) per level is \(\ll N S^2H\) by counting \(p,q,n\). The product gives squared Frobenius \(\ll C(SH)^2\) per level. At \(X=0\) the genuine \(d\ne0\) angle has one nonzero representative that is a multiple of \(c\), arbitrary Schwartz small; work off origin in both split terms and do not bound the raw two origin terms separately. The existing full additive left projector kills any extra physical constant from the separate \(n=0\) Fourier convention.

## 2. Exact finite near-lift graph under the **new** projections

In each slot the actual Poisson representative n is specified by
\(n=p h\equiv X\bmod c\), with its actual \(L\widehat\phi(-L h/c)\).
Absorb the original orientation into its hat once. Restrict the true nonzero-angle corner off origin as above and truncate the lift tails to arbitrary negative power. Thus every retained \(n\) is nonzero even when \(X\) is nonunit. Any selection of projected entries can be made after that tail estimate: the projections are contractions, and a representative cutoff is introduced before any inclusion–exclusion.

Use one common eight-color selector for the eight genuinely distinct prime roles, so distinctness does not couple independent sums in a fixed realization. In an intersection of (1) events, join the eight original slots by the selected edges. A connected slot component of size \(s\ge2\) lies at a single true position \(X\), and consists of the integer anchor \(n\equiv X\bmod c\) with offsets \(c j_i,\ |j_i|\ll_s L_*\). A spanning tree gives \(O_s(L_*^{s-1})\) offset choices. Each of the resulting \(n_i\ne0\) recovers its own associated right prime by divisors and hence its actual \(h_i\). Sum the anchor with the actual translated Schwartz envelope of the largest cap-scale slot, of width \(S/\max_i L_i\). The component weight is
\[
     \ll A^\epsilon (SH)^{s/2} V^{1-s/2} L_*^{s-1},
                     \qquad V=S/H.                            \tag{4}
\]
For \(s=2\) the factor is \(L_*\); for \(s\ge3\) it is at most 1 throughout the box. This procedure does not assume that the near-lift graph is a matching, or use a divisor bound for an artificial zero \(n_i\).

Collapse the slots to corners. In a marked corner, impose its genuine nonzero-angle condition by finite split of full angle minus same-lift. If one slot is free in its same-lift piece, its right prime divides the known marked \(n_i\), hence it costs at most \(O(A^\epsilon H)\). If both slots are marked, its same-lift condition only restricts a set in an already positive absolute majorant. Unrestricted free slots are the actual single-color \(T_i\), summed signed before taking their modulus. Thus the free-slot magnitudes \(F_i\) have (3) and \(F_i\ll A^\epsilon S\), also when replaced by the bound \(H\) on a same-lift branch. An unmarked corner remains its genuine nonzero-angle table.

Write \(P,Q\) for the actual orthogonal left and right contractions on the full coordinate spaces, including the full additive left projection. A physical point contributes the projected point matrix \(P e_x e_y^*Q\). Its coordinate norms are at most 1, and \(\sum_{x'}|P(x,x')|^2=P(x,x)\le1\) (same for \(Q\)). This is the only projection input to the graph estimate; in particular it does not use sparsity or a formula for the new high-right kernel. At each level the contractions are chosen before any colors or representative labels. Exactly, cyclic multiplication of projected point matrices has kernels \(P(x_1,x_4)P(x_3,x_2)Q(y_1,y_2)Q(y_3,y_4)\) in the original corner orientation. On an adjacent shared point, first aggregate the unprojected coefficients into a diagonal matrix, then apply \(P\operatorname{diag}(D)P\) (or \(Q\operatorname{diag}(D)Q\)); the other-side point vector has norm at most one. On an opposite shared point the remaining matrices are already projected, so their entries in the point contraction are the actual projected entries. No support claim is made after projection.

Put \(\mathcal A_0=A^\epsilon\mathcal V_4(S/N)L_*^4\). A connected two-corner component has two, three, or four marked slots. Its weight at \(X\) is bounded by \((SH)^{r/2} L_*^{t_2}\prod_{\rm free} F_i(X)\) when \(r\) slots are marked and \(t_2\le r/2\le2\) counts size-two raw components. Its squared sum in \(c,X\) is \(\ll A^\epsilon C^2(SH)^4(S/N)L_*^4\), by (3) for the zero, one or two free slots. For adjacent corners, sum \(y\) (or \(x\)) before Frobenius on the surviving projected diagonal matrix; this adds at most \(S\) and thus has squared norm \(\ll\mathcal A_0\). The two remaining projected matrices are controlled by Schatten Cauchy. For opposite corners use the exact remaining two projected entries at \(X\) and \(\sum_X|M(X)|^4\le\|M\|_{S_4}^4\), giving the same bound or better. For two separate two-corner components, the cross kernels are \(|P(x,x')|^2\) or \(|Q(y,y')|^2\) or their product; they have Schur norm at most 1. This gives \(O(\mathcal A_0)\) without claiming physical locations in the two components are distinct.

For a three-corner connected component with \(r=3\) marked slots, one of its three free slots can use the pointwise \(S\), the other two use the fourth moment in (3), and the remaining genuine isolated projected matrix uses the Frobenius bound that follows (3). The result is at most \(A^\epsilon C^2 S(SH)^{7/2}(S/N)L_*^{t_2}\). If \(r\ge4\), there are at most two free slots and the result is \(A^\epsilon C^2(SH)^4(S/N)L_*^{t_2}\). Both are within \(\mathcal A_0\). For a four-corner connected component at most four free slots remain, and the fixed-level point trace is bounded by the product of the uniform projector norm factors. Apply Hölder with (3) and the count \(O(C^2)\) of positions, giving \(A^\epsilon C^2(SH)^4(S/N)L_*^{t_2}\) with \(t_2\le4\), also within \(\mathcal A_0\). These bounds cover all graphs on the four marked or unmarked corners.

Finally each residual unmarked projected color table has summed fourth moment in expectation \(\ll M_P+L_{\rm rep}\): expand its two color indicators around their means, keep the actual original weighted high-projected table, and apply contraction into the old *unprojected* fixed-color error norms. Each fourth trace of a centered error has at least four marked prime slots; all seven- and eight-distinct terms vanish under the shared coloring, and the remaining old low-j estimate is uniform. This is taken only on the genuinely unmarked corner. Probability Cauchy on the two-corner cases now gives (2). Exact finite inclusion–exclusion over (1), with the \(d=0\) split only on marked corners as described above, gives the union estimate. There is no inference from old signed subparts to their new intersections, nor any estimate for unrelated axis closeness. Combined with the Bernoulli transfer, Young leaves the original-weight high-projected distinct-eight with all events (1) absent as a sufficient target, and still no closure of that complement.

[Finite intersection and exact corner audit](check_native_d8_projected_near_lift_transfer.py).
