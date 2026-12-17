# Native first-box J, \(R=1\): the positive own-marker norm

This is the first part of a same-table cleanup in the [native \(R=1\) unit-at-\(P_0\) b-lift comparison](2026-12-17-first-box-native-j-pre-cauchy-digit.md). It uses the original digit modes, true short companions \(e=jP\), exact c- and b-unit gates, and the specified lift representative \(x^{(0)}=0\bmod b\). For a first-side raw label \(v=P v_0\), write its \(\gamma\)-table using the [directed marker's exact Poisson identity](2026-12-17-first-box-native-j-directed-opposite-marker.md). Mark the **same** short prime, \(P\mid y\). This note estimates its complete **positive** marked norm and its cross with the entire original table, without GRH beyond the same unconditional analytic inputs of J and #578. It does not by itself transfer an upper bound to an arbitrary signed right-label restriction or justify the mixed terms with the previously paid opposite markers.

Let \(F\) be the original actual table (indexed by \(c,x_0,b,\gamma\)), let \(F_P\) sum raw labels with true short prime \(P\), and put \(D=\sum_P D_P F_P\), where \(D_P\) takes the indicated Fourier subsum. Use the weighted positive norm for \(W/B\), with the exact weight \(b/B\), all true \((c,x_0,b)\) and \(\gamma\) unit at \(P_0\) with its small-part residues retained. Normalize by \(\mathscr D=C_0 N S^2\), where \(C_0=NV_b=NS/B\). One may apply the same orthogonal nonprincipal projection \(Q\) at \(P_0\) from the earlier notes to the entire array: it contracts this norm. No change in its lift representative or in the actual \(\gamma\) coordinates is made.

## 1. Fixed \(P\) and the positive own norm

In the exact Fourier sum for \(F_P\), set \(y=P z\). Since \(P\) is a unit at \(bc\) by the original \(v\)-gate, this is precisely \(1/P\) times the original \(\gamma\)-table with denominator \(v'=P^2 v_0\) and digit length \(H'=HP\), retaining the actual cap as a function of normalized digit and the original coefficient of \(v\). In particular \(\gamma\) is unchanged: the effective digit satisfies \(a'\equiv\gamma v'\ (b)\), and \(P_0\nmid a'\) remains exact. The terminal Fourier label is nonzero (the c-sample is a unit). Restoring the full smooth Fourier sum before this partition keeps the same uniform derivative/tail budgets; no selected hard dual cutoff is used as an independent common table.

For the whole fixed-\(P\) positive square, both right denominators contain \(P^2\); cancel that factor from the lift difference because \((P,b)=1\), and use the left sample \(X=x_0/P^2\bmod c\). This is injective at fixed P by multiplying back the known unit. In a dyad \(P\asymp R\), the reduced denominator length is \(V=S/R\), \(H'\asymp HR\). The transformed expansion is exactly the rectangular I(7) in [the directed note §2](2026-12-17-first-box-native-j-directed-opposite-marker.md), here with equal lengths, and the pre-character #578 norm. The fixed-\(P\) nonzero coefficient energy is \(\ll_* V^2(H')^2(1+BH'/V)\), **retaining** the rank-two occupancy term. Its arithmetic shape is \(V^3H'/B\). Its zero rational difference separately has \(\ll_*V H'\) records per b. True \(P_0\)-unit digits are just retained b-dependent gates in the absolute record-collision bound. The factor \(P^{-2}\) from the two marked columns is **outside** the whole expanded pair.

After true left-sample Cauchy and division by \(\mathscr D\), the fixed-\(P\) norm squared is at most
\[
 \ll_* \frac{V H'}{S^2 P^2}
   \left\{B+
     \sqrt{\frac{C_0^2+V^3H'/B}{C_0N}}\sqrt{1+BH'/V}\right\}.
\]
At this point \(H'/V\ll_*1\) in the actual profile, with worst exponent \(-.05245\), although \(BH'/V\) can exceed 1. Apply Cauchy to \(\sum_P D_P F_P\) at the same physical left position in a dyad, at cost \(O_*(R)\), then sum the \(O_*(R)\) norms. These two factors cancel \(P^{-2}\), since \(V H'=SH\). No b, c or left-position sum is repeated in that process. Sum dyads by norm triangle. Thus
\[
 \frac{\|D\|^2}{\mathscr D}
 \ll_* \frac{BH}{S}
    +\frac{H}{S}
      \sqrt{\frac{C_0^2+S^3H/(B R^2)}{C_0N}}
      \sqrt{1+BHR^2/S}
\]
with the worst dyad on the right understood. The exact relative exponent is at most \(-.0223325\); the zero-difference term is at most \(-.11495\). If one sums only the fixed-\(P\) squares instead of the positive total square, omit one R factor, giving maximum \(-.0848325\). These norms admit further fixed original label partitions, for example a true long prime: at fixed P, sum the disjoint group squares in the expansion and then use the same absolute record-count bound with a matched-label gate, never a pointwise implication for a signed gate.

## 2. The complete comparison, and what it does not delete

For the original full positive unit-\(\gamma\) table, [peer J's whole bound](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c411030b2e8a706735ab48b469fc799908d690cc/collab/dot/2026-12-16-first-box-handoff.md#L5030-L5049) is applicable with \(R=1\). More explicitly, use the exact I(7) coefficient energy and pre-character #578 as in that bound: restricting the original same common table to \(P_0\nmid a\) just retains a bounded record gate in that counting argument. It gives
\[
 \frac{\|F\|^2}{\mathscr D}
 \ll_* BH/S+\sqrt{H^2/(BS)+H^3/N^2}
 \ll_* A^{.0178025}.
\]
No signed old overlap is used in this whole positive upper bound. Therefore the exact whole-array identity
\[
 \|QF\|^2-\|Q(F-D)\|^2
      =2\Re\langle QF,QD\rangle-\|QD\|^2
\]
has relative absolute size \(O_*(A^{-.002265})\), by contraction and Cauchy with the preceding two bounds. The same conclusion holds without Q. This pays both own-marker removals of the **full** positive comparison, including their own intersection via the marked norm. The number is a relative \(W/B\) exponent, not the same exponent for the original linear error.

The two positive shape exponents used here are \(S^3H/(B R^2 C_0^2)\le A^{-.02934+o(1)}\) and \(B H R^2/S\le A^{.01005+o(1)}\), from the same 64 exact corners. Mixed terms with an existing opposite marker or an exact same-long/same-short signed complement must be handled in their own matching grouped norms before claiming the joint ordinary complement. Neither follows by bounding arbitrary signed submasks of the complete identity.

[Exact marker/lift and closed-frame audit](check_first_box_native_j_own_marker_positive.py): 1,416 marker phase records, 630 reduced lift phases, 64 exact rational corners. No analytic estimate is formalized.
