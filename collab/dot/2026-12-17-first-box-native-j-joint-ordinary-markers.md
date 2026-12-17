# Native first-box J, \(R=1\): joint own/opposite Fourier-unit complement

This supplements the [own-marker positive norm](2026-12-17-first-box-native-j-own-marker-positive.md) and the [exact opposite-marker union](2026-12-17-first-box-native-j-double-opposite-marker.md), in the same \(R=1\) native comparison. Retain the exact pre-Cauchy digit cut, specified lift, small-tail \(\gamma_0\) gates, common smooth digit modes, and multiplicative nonprincipal projection \(Q_\gamma\) at actual \(P_0\). The normalization is \(\mathscr D=C_0NS^2\) for \(W/B\). This pays all the mixed own-marker terms in the previously narrowed comparison; it does **not** estimate the actual now-ordinary complement.

## 1. The same finite tables and exact indicator order

A raw first-side label \(v=e_1s=P_1v_0\) has physical Fourier coordinate \(y_1\) in the exact \(\gamma\)-Poisson formula; the second \(w=e_2t=P_2w_0\) has \(y_2\). Define on these same original variables
\[
 O_1={\bf1}_{P_1\mid y_1},\quad O_2={\bf1}_{P_2\mid y_2},
 \qquad A={\bf1}_{P_1\mid y_2},\quad B_o={\bf1}_{P_2\mid y_1}.
\]
Do not reinterpret a second marker after rescaling the first: e.g. both markers on \(y_2\) mean \(P_1P_2\mid y_2\) in the **original** table, for \(P_1\ne P_2\). Put \(S_o={\bf1}_{s=t}\), \(P_o={\bf1}_{P_1=P_2}\). The actual difference between the previous opposite-free comparison and the joint ordinary table is the exact signed pairing, after projection on each gamma table, of raw coefficients weighted by
\[
 (1-S_o)(1-P_o)(1-A)(1-B_o)
                        (O_1+O_2-O_1O_2).
\]
Expand \((1-A)(1-B_o)=1-A-B_o+AB_o\) and use conjugation for reflections. The raw coefficients on both sides carry the same actual common cap and its conjugate (or two common modes with the swap and uniform bounds); real cuts, distinctness gates and the projector at the specified lift are symmetric under the swap. This is linear inclusion-exclusion, not monotonicity of a signed submask.

For each true \(P\) write \(F_P\) for the original table of first-side labels whose short prime is \(P\), and \(F=\sum_PF_P\). For a fixed unit integer \(K\mid y\) on a single table write \(D_K\) for that Fourier subsum. On an original right denominator \(v\), it is exactly the table at \(Kv\), digit length \(HK\), times \(1/K\), by the \(\gamma\)-Poisson identity, with the same lift and the same \(\gamma\). All \(K\)'s below are made of actual primes of these right labels, hence are units at \(cb\) on the corresponding rows; the digit \(P_0\)-unit condition and all \(\gamma_0\)'s are unchanged. The base mixed terms use \(F\) and \(D=\sum_PD_PF_P\). At fixed \(P\) the directed terms use
\[
 F_P,\quad D_PF_P,\quad
 U_P=\sum_{P'\ne P}D_PF_{P'},\quad
 Z_P=\sum_{P'\ne P}D_{PP'}F_{P'}.
\]
For the double-opposite terms fix the actual ordered distinct pair \(P,P'\), and on the first side use \(U_{P,P'}=D_{P'}F_P\) or \(Z_{P,P'}=D_{PP'}F_P\); the second side swaps \(P,P'\).

The exact \(s,t\) and short-label handling is as follows.

* For the base terms with no opposite marker, subtract the \(s=t\) and \(P=P'\) pairings and add their joint intersection. Each same-label pairing is a sum of cross pairings within a fixed true long, true short, or joint true label group, not an arbitrary signed mask.
* For a directed marker and for the double marker, \(P\ne P'\) is a literal right label exclusion inside the fixed P right table, or an outer index restriction on \((P,P')\). Then subtract the \(s=t\) pairing. It is precisely the same mixed inner product with each norm additionally grouped by the common long prime s. In particular the Cauchy on the \(P'\)-sum in \(Z_P\) is valid separately in each such group.
* In every such exact pairing put \(Q_\gamma\) on each side before Cauchy and use contraction **in the corresponding positive group norm**. Equivalently the projected cross is the full cross minus the principal cross at that tail, and both are bounded by the same positive group estimates. There is no assertion that projection contracts a signed distinct-label submask. All needed \(s\ne t\), \(P\ne P'\), and both-label intersections come from the preceding exact linear operations.

## 2. The positive norms and the actual large-digit profile

At fixed outer mark profile, each positive square here has a common mark in its two transformed denominators. Remove that common unit from the left sample (injectivity at the fixed mark is unchanged), and write the reduced right length \(V\), the digit length \(J_d\), and the single-column prefactor \(1/M_d\). The complete b-lift and the exact \(\gamma\)-unit gate produce the same record-count problem I(7) as in [the rectangular proof](2026-12-17-first-box-native-j-directed-opposite-marker.md#2-unequal-rectangular-i7-before-the-multiplicative-principal-subtraction), or in [the double marker supplement](2026-12-17-first-box-native-j-double-opposite-marker.md). At this stage, if keeping an extra fixed long label on both sides, the sum of the positive group norms has the same bound: after the exact expansion its record weight contains the single raw gate that the two long labels agree. I(7) bounds the squared coefficients by absolute **pair counts of raw records** and includes these coefficient masks. The zero rational difference is likewise just a subset of the original record count. There is no extra Cauchy factor for the number of such long groups.

In the largest of these transforms \(J_d=HP P'\) and \(V=S/P'\) (or the reflected scales). Thus \(J_d/V\) can slightly exceed 1 on the physical frame; the argument does not use #573 or a moment hypothesis \(J_d\le V\). The rectangular I(7) proof itself does not require that inequality: for a gcd profile the two first-record lengths are the literal \(J_d/\alpha,J_d/\beta\); the two-variable lattice still has determinant \(s_1\), with rank-two cost \(B J_d\mathcal R/V\). In the rank-one argument the original pair difference is nonzero; after dividing by \(b_*=(b_1,b_2)\), the reduced equality \(I t_1-J s_1=b_* d_* k\ne0\) determines \(b_*,d_*\) to divisor-level. The first-record and scalar-multiple volumes multiply exactly as in the rectangular proof, regardless of \(J_d/V>1\). If some original digit is divisible by its whole denominator, it is simply an allowed gcd profile, not a unit-frequency assertion before reduction.

For a nonzero difference after the genuine gcd reduction, \((k,Q)=1\) exactly as in I(7): \(\Delta\) is a unit at \(s_1t_1\), b is a unit at the reduced labels, and \(d_*=(\Delta/b,\mathcal R)\) removes the remaining gcd. The **actual** range is
\[
   0<|k|/Q=\frac{|a_1/v_1-a_2/v_2|}{b}\ll_* J_d/(B V)
           \le A^{-.05245+o(1)}
\]
in the largest relevant frame (smaller on the other rows). It yields bounded multiplicity of the integer representatives \(k\bmod Q\), even though the original raw digits can exceed their raw denominator length; if \(Q=1\) and the aperture is \(<1\) there is no nonzero k. The gate \((c,\alpha\beta d_*)=1\) stays in the fixed profile until it can be dropped in its own positive norm. Thus the pre-character #578 estimate is applicable with shape \(V^3J_d/B\) and the **full** factor \(1+B J_d/V\) in squared coefficient energy.

After true sample Cauchy, the relative positive norm squared at the fixed mark profile is at most
\[
 \frac{V J_d}{S^2 M_d^2}
 \left\{B+\sqrt{\frac{C_0^2+V^3J_d/B}{C_0N}}
                           \sqrt{1+B J_d/V}\right\}
 \quad\text{up to }\ll_* .
\]
The first term is the separate zero rational difference. Apply this to the following positive aggregate norms, with \(p,p'\) denoting actual primes in the indicated dyads, not new formal moduli. The last power count is the number of outer groups times any Cauchy factor in a **sum of columns**.

| Grouped table | \(V\) | \(J_d\) | \(M_d\) | Count/Cauchy | Relative max |
|---|---:|---:|---:|---:|---:|
| \(F\), whole original positive comparison | \(S\) | \(H\) | 1 | 1 | \(+.0178025\) |
| \(D\), whole own-marker table | \(S/p\) | \(Hp\) | \(p\) | \(p^2\) | \(-.0223325\) |
| \(F_P\), fixed short groups | \(S/p\) | \(H\) | 1 | \(p\) | \(-.0273575\) |
| \(D_P F_P\), fixed own short groups | \(S/p\) | \(Hp\) | \(p\) | \(p\) | \(-.0848325\) |
| \(U_P\), opposing table for fixed P | \(S\) | \(Hp\) | \(p\) | \(p\) | \(+.0490525\) |
| \(Z_P\), opposite plus its own in second table | \(S/p'\) | \(Hpp'\) | \(pp'\) | \(p(p')^2\) | \(+.0228275\) |
| \(U_{P,P'}\), opposite with both prime groups fixed | \(S/p\) | \(Hp'\) | \(p'\) | \(pp'\) | \(-.0223325\) |
| \(Z_{P,P'}\), opposite plus own with both groups fixed | \(S/p\) | \(Hpp'\) | \(pp'\) | \(pp'\) | \(-.0370525\) |

Here the \(p^2\) and \(p(p')^2\) rows use exactly one extra Cauchy (in the own sum in \(D\), or the \(P'\)-sum inside \(Z_P\)), at fixed left sample, b, \(\gamma\), and any imposed long group s. No unproved orthogonality across different prime scalings is used. Distinct prime dyads are handled by norm triangle. The whole-original row is the precise \([BH/S+\sqrt{H^2/(BS)+H^3/N^2}]\) relative whole positive bound of the [own norm note §2](2026-12-17-first-box-native-j-own-marker-positive.md#2-the-complete-comparison-and-what-it-does-not-delete), not a bound on a signed restricted component.

## 3. All actual mixed terms and the remaining sign

Here are the absolute relative maxima from Cauchy on the *matching* positive groups above. The table gives one representative of each reflection; the same-label corrections in §1 use the indicated extra grouped versions (or the stronger fixed-short rows for base terms), so have no worse exponent. The table is for the exact closed frame, including both independently varying short tails.

| Existing opposite factor | Own factor to remove | Positive norm pair | Relative max |
|---|---|---|---:|
| 1 | \(O_1\) or \(O_2\) | \(D,F\) | \(-.002265\) |
| 1 | \(O_1O_2\) | \(D,D\) | \(-.0223325\) |
| \(A\) | \(O_1\) | \(D_PF_P,U_P\) | \(-.01789\) |
| \(A\) | \(O_2\) | \(F_P,Z_P\) | \(-.002265\) |
| \(A\) | \(O_1O_2\) | \(D_PF_P,Z_P\) | \(-.0310025\) |
| \(AB_o\) | \(O_1\) or \(O_2\) | \(Z_{P,P'},U_{P',P}\) | \(-.0303475\) |
| \(AB_o\) | \(O_1O_2\) | \(Z_{P,P'},Z_{P',P}\) | \(-.0396725\) |

In particular the \(Z_P\) row is not estimated by dropping its shape term: it is the marginal row whose relative positive exponent is \(+.0228275\), and whose actual signed mixed bound uses the matching shared-short \(F_P\) norm. The positive terms control all principal intersections at the same time via contraction, or alternatively via the exact identity \(Q_\gamma=I-\text{principal}\) on each of the above groups.

The new outstanding signed comparison therefore has \(s\ne t,\ P_1\ne P_2\) and both \(y_1,y_2\) coprime to \(P_1P_2\), with the same lift conventions and the same unit-at-\(P_0\) \(\gamma\) table projected nonprincipal. In fact \(P_0\mid y_i\) is already killed by this projection: in the exact \(e_b(-\gamma v_i y_i\bar c)\) coefficient, such a raw Fourier term is constant on every \(\gamma_0\) fibre as \(\gamma\bmod P_0\) varies, hence has zero nonprincipal projection. Fourier variables were c-units from \(v_i y_i\equiv x_0(c)\). Thus the actual dual variables in the remainder may be taken unit at \(cP_0P_1P_2\); no unit claim at all of \(j_0\) is made. An upper bound with a fixed saving for this true signed ordinary remainder is still missing.

[Exact mixed-frame and indicator audit](check_first_box_native_j_joint_ordinary_markers.py): 64 indicator records, 76 constant-\(P_0\) phase checks, and 128 independent-tail corners. No analytic estimate is formally verified. The conditional use of the prior \(P_0\)-principal and directed cuts is exactly as in those notes; the positive mixed-term estimates here themselves do not add a GRH step.
