# Sharper native near lifts and entire opposite CRT coincidences

This is a refinement of the proved high-projected native near-lift estimate ([57e125f6](2026-12-17-native-d8-projected-near-lift-transfer.md)). Keep its same true \((u,R)\) measure, original caps and weights, genuine \(d\ne 0\) corners, eight distinct right primes, and the new actual orthogonal projectors. No transfers from the earlier two-unit projector are used. In that exact signed projected distinct-eight, one may jointly remove:

* any selected different-corner pair of true integer representatives at the same full CRT position with \(|n_i-n_j|\le c L_*\), now with \(L_*=A^{.00285}\);
* either entire opposite-corner physical coincidence \(X_1=X_3\) or \(X_2=X_4\), with **no** condition on their lift separation.

All finite intersections of these events are included. Put \(\mathcal P=S/N\) and \(\mathcal V_4=N^2 S^7 H^4\). The bound has the same structure as the first near-lift result, with
\[
  \mathcal A_1=A^\epsilon\mathcal V_4
      \left(\mathcal P L_*^2+L_*^4+\mathcal P S/H^2\right)
\]
in place of its previous uniform \(\mathcal P L_*^4\mathcal V_4\): it is
\(\ll \mathcal A_1+\sqrt{\mathcal A_1(M_P+L_{\rm rep})}\).
The worst exponent is \(+.015935<+.016\), with .000065 fixed margin. This removes actual high-norm boundary events; it is not an estimate on the surviving distinct-four-position signed bulk. In particular the opposite-coincidence deletion does not permit dropping an adjacent physical coincidence with no short lift event.

## 1. Preserve the distinct free-slot costs

Use the full-grid off-origin moment bounds, genuine representative tails/angle treatment, and fixed-color recovery of the preceding note unchanged. Recall the off-origin second and fourth moments \(O(A^\epsilon C^2 SH)\), \(O(A^\epsilon C^2(SH)^2\mathcal P)\). Each free slot has sup \(O(A^\epsilon S)\), and the genuine combined origin is handled before any split. A near-connected raw component of size 2 incurs \(L_*\), while one of size \(\ge3\) incurs no extra cost relative to \((SH)^{s/2}\); here \(V=S/H\ge A^{.14745}\) compensates the slot-offset factors. Every off-origin integer used for recovering a prime is nonzero by its CRT class.

Collapse to a connected **two-corner** component and let \(r_*\) be its number of marked raw slots.

* For \(r_*=2\) there is exactly one size-two slot component and there are two free slots. The energy of the shared coefficient, summed over \(c,X\), is \(\ll A^\epsilon C^2(SH)^4\mathcal P L_*^2\), using the mixed free-slot fourth moment once.
* For \(r_*=3\) the three slots must form one raw component, since a marked slot is incident to a selected edge and hence cannot be isolated. Thus there is no \(L_*\) loss, one free slot uses only the **second** moment, and this energy is \(\ll A^\epsilon C^2(SH)^4\).
* For \(r_*=4\) there are at most two size-two components and no free slots. The energy is \(\ll A^\epsilon C^2(SH)^4 L_*^4\) from point count; it does not also incur \(\mathcal P\).
* If it is an opposite physical equality without any near edge, there are four free slots. For a genuine nonzero-angle corner this means using the full-angle product minus its true \(B_0\) off the origin, where \(B_0\ll A^\epsilon SH\); represent that term in the bound by two constant free factors \(\sqrt{SH}\). In the common \(X\) coefficient's square, take two free factors by pointwise \(S\) and the remaining mixed product by the fourth moment. Its energy is \(\ll A^\epsilon C^2 S^4(SH)^2\mathcal P = A^\epsilon \mathcal V_4\mathcal P S/H^2\).

For adjacent components the point energy can multiply by \(S\) in the preprojection diagonal Frobenius calculation, exactly as in the previous proof. For opposite components it is used directly, with **no** extra \(S\); in particular the last bullet is only used in this situation. In an intersection a physical-only opposite edge plus a near edge between the same two corners can use the marked estimate instead, since its physical coincidence is already forced by the near edge. If there are two disjoint two-corner components, their cross kernel again has Schur norm at most one, and the bound is the **geometric mean** of their two energy budgets. This covers heterogeneous intersections: for example \(r_*=2\) and \(r_*=4\) give \(A^\epsilon\mathcal V_4\sqrt{\mathcal P}L_*^3\), not \(\mathcal P L_*^4\). The two disconnected components are either both adjacent in the same orientation or both opposite.

The exact contraction kernels are those of the new projectors on the full grids, with point vectors \(P e_x,Q e_y\): adjacent matched entries first aggregate before projection; opposite matched entries evaluate the other two genuine projected corners at the shared point. The two-component cross kernels are \(|P(x,x')|^2\), \(|Q(y,y')|^2\), or their product. These have Schur norm at most one even though the high-right projection has no simple diagonal support formula. Only fixed-level orthogonality of the projections is used.

## 2. Larger connected components and all intersections

For connected components of three or four corners, physical-opposite equalities alone cannot connect them. At least one near edge appears. If \(r_*\ge3\) marked slots, the previous three/four-corner proof is unchanged: the extra physical equalities merely identify \(X\), giving no new marked slots or weights, and impose no further dependence on a free slot. The combined bounds, divided by \(\mathcal V_4\), are at most
\[
        A^\epsilon\max\left(\frac{\mathcal P}{\sqrt{SH}},
                              \frac{\mathcal P L_*^4}{S}\right).
\]
For example when \(r_*=3\) there is one size-three raw component and no \(L_*\); for a three-corner component there are three free slots, while a four-corner component has five, and taking respectively one sup \(S\) and the needed second/fourth moments gives \(A^\epsilon C^2 S(SH)^{7/2}\mathcal P\). All \(r_*\ge4\) variants have the \(C^2(SH)^4\mathcal P L_*^4\) bound (one remaining projected Frobenius if there are only three corners).

With the new physical edges it is possible that a connected three- or four-corner component has only \(r_*=2\). Its one near raw edge contributes \(SH L_*\). For three corners there are four free slots; bound two by sup \(S\) in the \(c,X\) square and use the mixed fourth moment for the other two. Cauchy with the remaining genuine projected Frobenius gives \(A^\epsilon C^2 S^2(SH)^3\mathcal P L_*\). For four corners take two of the six free slots in sup \(S\) and use fourth moments of the other four in the \(c,X\) sum; the same bound follows. In terms of \(\mathcal V_4\), this is \(A^\epsilon\mathcal P L_*/H\). The maximum of all larger-component exponents is at most \(-.139450\) before small losses, from this last bound. An unmarked physical-only corner in a connected component is handled by its two full free slots or the genuine \(B_0\) bound represented by two \(\sqrt{SH}\) slots; it does not introduce a false lift mark.

To combine everything, take finite inclusion–exclusion on the eight actual lift slots and the two actual opposite physical masks, with the genuine same-lift subtraction only inside each marked table as already audited. For opposite physical-only corners the stated \(B_0\) off-origin budget is valid before projection. Same-corner nonzero-\(d\) gates at a partially marked corner either leave its original signed free slot or pay the known divisor \(q\mid n\) in the marked \(B_0\) branch; if all its slots are already marked, the gate can be bounded by one only inside the resulting positive majorant. This covers all mixed intersections without relying on positivity of a signed union. The remaining projected color tables are returned to the original weights using the same centered-error expectation and contraction into the old six-or-fewer-label budgets as before. The numerical maxima in \(\mathcal A_1\) are \(+.015935,+.011400,+.005350\), respectively. The last is \(2\sigma-z-2h=2-3z-2q\), as in the left spectral comparison.

[Finite combined-lift configurations and exact corner audit](check_native_d8_projected_lift_refinement_and_opposite.py).
