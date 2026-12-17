# Selected fixed-target divisor gate in the high-projected native D8

Independently of the high near-lift and opposite-physical cut, one may remove the original [fixed-target cross-representative divisor union](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/87f2933be8b9bdb4437ddf8f70a3f485d0bcc320) from the **new** high-projected distinct-eight norm. This only concerns one designated target prime role \(s\) (with its actual sum), and any \(s\)-divisible representative at a different corner. It is a separate alternative, not a simultaneous union with near/opposite, two target roles, or different target corners.

Set \(L=A^\epsilon(1+H^2/S)(1+S/N)\mathcal V_4\) as in the original native estimate, and write \(M_P\) for the new original-weight high-projected norm. The entire signed union is
\[
                      \ll L+\sqrt{L M_P}.                       \tag{1}
\]
The exponent of \(L/\mathcal V_4\) is at most \(+.015420\) before small losses. Finite Young and the established repeated-label transfer then give the same kind of exact high-projected distinct-eight sufficient complement with this one target gate absent. That complement is not estimated.

## Exact marks and native positive inputs

Use the actual true-level nonzero-angle tables, with the original additive left projection already applied. Fix the single shared eight-color selector and the same cap arrays as in the native fixed-target note. At fixed \(s\), every selected source matrix \(A_s\) is exactly the one marked leg table from that proof: the original summed source prime on the leg with \(s\mid h\), the unchanged singleton on the other leg, minus its *actual masked* \(B_0\), with combined origin handled in the genuine angle. The target \(B_s\) is the actual native corner with its \(s\) role fixed. These are unchanged as matrices before applying the new high projectors. In particular no mask is moved through a projector. For two or three selected source marks the source or target arrays may be different orientations, caps or colors; each is still literally one of those single \(s\)-indexed arrays with its own original weights.

Use the two PSD stack energy bounds of the native fixed-target note, §2: for **each individual** such array \(A_s\), and \(B_s\), in either orientation \(Z_s\),
\[
 \sum_c\left\|\sum_s Z_s Z_s^*\right\|_F^2\ll L,\qquad
 \sum_c\left\|\sum_s Z_s^* Z_s\right\|_F^2\ll L .
 \tag{2}
\]
These are the native positive anchor and equal-prime bounds at the actual fixed cap modes; no hypothetical mixed high-projected stack incidence is used here. Additional target weights of modulus at most the allowed envelope do not change these positive bounds. The high projections \(P_c,Q_c\) are fixed by the level before prime coloring/marks. For \(Z_s'=P_c Z_s Q_c\),
\[
   0\le \sum_s Z_s' Z_s'^*
       \le P_c(\sum_s Z_s Z_s^*)P_c^* ,
\]
and similarly for the other orientation. Frobenius monotonicity for PSD matrices follows from \(\operatorname{Tr}(X^2)\le\operatorname{Tr}(XY)\le\operatorname{Tr}(Y^2)\) if \(0\le X\le Y\). Thus (2) is retained, even though a projected \(Z_s'\) need not be banded. In particular the horizontal stack \([Z_s']_s\), vertical stack \([Z_s']_s^{\rm col}\), and block diagonal \({\rm diag}(Z_s')\) all have summed Schatten-fourth energies \(\ll L\). For the last, \(\sum_s\|Z_s'\|_{S_4}^4\le\|\sum_s Z_s'Z_s'^*\|_F^2\) since all PSD cross traces are nonnegative. Apply this to adjoints as well.

## All finite intersections in the same measures

Two marks on both legs of one source force \(s\mid c d\), then \(s\mid d\) since the level is a unit at \(s\). They are impossible in the genuine nonzero short angle, with arbitrary-power tails outside its effective range, exactly as before. Hence any remaining intersection consists of one, two or three **different** source corners, and at fixed \(s\) its full signed product of matrices is the corresponding \(s\)-stack trace (with the actual masked same-lift correction in each marked array). This is an equality of expansions, not a positive enlargement of mask events.

For one marked source, the native one-edge adjacent stack proof uses (2) after contraction: e.g. \(\sum_s A_s' B_s'^*\) is the product of two horizontal stacks, so its Frobenius fourth-root pair is \(\ll\sqrt L\) after summing squares in levels. The two intervening genuine unmarked projected matrices \(D,E\) contribute \((M_4(D)M_4(E))^{1/4}\). For opposite, Frobenius Cauchy on products with \(D,E\) gives the same inequality using the PSD stacks in (2), with no extra \(s\)-multiplicity.

For two sources, three corners carry \(s\); cyclically put the unmarked projected \(D\) last. The other three factors are exactly a horizontal stack, a block diagonal middle matrix, and a vertical stack, with adjoints in the required alternating slots. Matrix multiplication enforces the same \(s\) through them. Schatten Hölder with exponents \(4,4,4,4\) at fixed level, then Hölder in levels, gives \(O(L^{3/4} M_4(D)^{1/4})\). For three sources and the target, all four have \(s\); use horizontal, two block diagonals and vertical, giving \(O(L)\). These arguments do not expand any high projection in physical bands.

Average the same shared prime coloring, recovering the required original-weight layout. For the unmarked corner(s), the centered selector error table has at least one centered slot in each copy of each corner; any term with seven or eight distinct primes has a centered singleton and vanishes in expectation. The original native unprojected six-or-fewer bound is uniform for its other terms, and applying the fixed high projections is contractive for each color (no GRH bound for the color subsets). Hence \(\mathbb E M_4(D),\mathbb E M_4(E)\ll M_P+L\), following the established color-noise argument. Probability Cauchy/Hölder and finite signed inclusion–exclusion give (1), since \(L^{3/4}M_P^{1/4}\le L+\sqrt{L M_P}\). No older near/opposite or two-target cases are inserted in this union.

[Exact heterogeneous stack and PSD contraction audit](check_native_d8_high_projected_single_target_divisibility.py).
