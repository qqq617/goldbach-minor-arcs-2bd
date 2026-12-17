# Native first-box J, \(R=1\): the double opposite-marker intersection

This supplement to [the single directed cut](2026-12-17-first-box-native-j-directed-opposite-marker.md) concerns **the same native positive b-lift comparison**, not the independent \(R=P_0\) ridge. Work on the actual both-distinct long and short labels \(s\ne t,\ P_1\ne P_2\), after the pre-Cauchy digit cut and with the multiplicative projection at \(P_0\) taken at the same representative \(x^{(0)}\equiv0\bmod b\). This note estimates the exact intersection of the two directed Fourier restrictions, not a principal or complete-square upper bound silently restricted to a subtensor.

## 1. Double marker and both real shapes

In the same \(\gamma\)-tables of the directed note, impose \(P_2\mid y_1,\ P_1\mid y_2\) before the orthogonal projection. Write \(v=P_1 v_0,\ w=P_2 w_0\), \(E=P_1P_2\), where the true \(v_0=j_1s,w_0=j_2t\) have possibly different short companions. In each Fourier sum make the integer substitution \(y_1=P_2 z_1,\ y_2=P_1 z_2\). The exact two phase arguments become \(E v_0 z_1\), \(E w_0 z_2\); the signed hats have rescaled digit lengths \(HP_2,HP_1\), respectively. Thus the two marked tables are \(1/P_2,1/P_1\) times the respective ordinary \(\gamma\)-tables with denominators \(Ev_0,Ew_0\), retaining the original right weights. The tail \(\gamma_0\bmod j_0\) has not changed; both actual digit congruences are \(a_i'\equiv\gamma (E v_i')\bmod b\), thus remain \(P_0\)-units, and \(P_i\) are units at c and b. Completing the unprojected \(\gamma\)-pair gives, after cancellation of the unit E,
\[
 b\mid a_1' w_0-a_2' v_0,\qquad
 e_c\!\left(\frac{a_1'w_0-a_2'v_0}{b}\,x_0\bar E\overline{v_0w_0}\right),
 \qquad \text{prefactor }\frac1E .
\]
No mode outside the two original physical Fourier restrictions is introduced by these equalities.

Fix the dyads and actual \(P_1,P_2\); the true c-sample \(x_0/E\) is injective at fixed pair, since multiplying by the unit E recovers \(x_0\). The right rectangular data for §2 of the directed note are
\[
 V_1=S/P_1,\quad V_2=S/P_2,\quad H_1=HP_2,\quad H_2=HP_1,\quad
 H_1/V_1=H_2/V_2=HE/S.
\]
In particular \(H_i<V_i\) by a fixed margin. Keep **both terms** of its unequal I(7) estimate, including the rank-two occupancy \(BH_1/V_1=BHE/S\), which is permitted to exceed 1. The resultant square-root coefficient energy is at most \(\ll_* S H(1+BHE/S)^{1/2}\), since \(V_1V_2H_1H_2=S^2H^2\). The pre-character #578 capacity is \(C_0^2+S^3H/(BE)\), by the actual short aperture \(HE/(BS)\). The divisor and unit gates at the fixed pair profiles, and arbitrary right restrictions \(s\ne t,\ P_1\ne P_2\), are allowed exactly as in the single-marker collision count. The extra factor \(1/E\) cancels the number of prime pairs on these dyads after applying Cauchy to each true left sample. This gives relative bound
\[
 \ll_* \frac H S\sqrt{\frac{C_0^2+S^3H/(BE)}{C_0 N}}\,
                  (1+BHE/S)^{1/2}.
\]
Under the true closed frame, the shape excess \(S^3H/(BE C_0^2)\) has exponent at most \(-.02934\), but the possible collision excess \(BHE/S\) has exponent \(+.01005\). The resulting relative maximum is \(-.0223325\), not the unamplified \(-.0273575\). The zero rational difference costs \(BH/S\) separately: fixed \(P_1,P_2,b\) count \(\ll_*V_2H_1=SH\) by the unequal equality count in the directed note, times \(1/E\); sum b and the actual pairs.

## 2. Principal subtraction at the same tail coordinate

Orthogonality expresses the nonprincipal pairing as the above full pairing minus a principal pairing in the fixed \(\gamma_0\bmod j_0\) fibre. Keep the exact weight \(b/(B(P_0-1))\) and same lift representative: at fixed \(P_1,P_2,b,\gamma_0\), the two principal sums after class summation are evaluated at \(x=x_0/(bE)\), have digit lengths \(H_i\), lengths \(V_i\), and still only \(P_0\)-unit digits with the actual tail congruence \(a_i'\equiv\gamma_0 E v_i'\bmod j_0\). There is no independent replacement of the small-part residues. For fixed b and marks, the sample \((c,x)\) remains injective by undoing the known unit \(bE\); no new recovery of b from a canceled \(P_0\) is needed here.

First allow \(s=t\) when bounding this principal pairing, keeping \(P_1\ne P_2\) explicitly. At fixed labels the two true digit/tail arrays are common over \(c,x\) and have bounded coefficients independent of the left sample. Use Hölder for the cross on at most \(C_0N\) actual positions, then #573 \(m=2\) for each right table; the capacities are
\[
    D_i=C_0^2+V_i^3 H_i .
\]
Before the \(1/E\) prefactor the fourth-norm product is \((D_1D_2)^{1/4} S H\), since \(\sqrt{V_1H_1V_2H_2}=SH\). Sum the \(O_*(E)\) mark pairs after the true left sample bound. Because \(\sum_{b,\gamma_0} b/[B(P_0-1)]\ll_* J_*^2\), \(J_*=A^{.00262+o(1)}\), the principal pairing on this broad group is relatively
\[
 \ll_*\frac H S\sqrt{V_b}\,J_*^2
          \left[\left(1+\frac{V_1^3 H_1}{C_0^2}\right)
                \left(1+\frac{V_2^3 H_2}{C_0^2}\right)\right]^{1/4}.
\]
No GRH mark-convolution interpolation is needed in this double-marker principal step: both \(P_i\)'s were fixed in the sample Hölder step. Write \(p_i=\log_A P_i\), \(p_i=\lambda-a_i\) with \(0\le a_i\le .00262\). The two shape exponents before taking positive parts are
\[
 V_1^3H_1/C_0^2:\ 2r+2\lambda+q-1-n+3a_1-a_2,\qquad
 V_2^3H_2/C_0^2:\ 2r+2\lambda+q-1-n+3a_2-a_1 .
\]
Each can reach \(+.03578\), but keeping the paired positive parts gives full relative maximum \(-.0055875\) over the exact closed corners. Even the separate coarse maxima give a strictly negative bound.

Finally **subtract the exact \(s=t\) principal intersection** rather than restricting the preceding signed cross bound. With \(s=t\), set \(X_*=x_0/(bsE)\bmod c\); the right denominators after pulling out s are \(j_1,j_2\). At each tail residue use the exact progression of step \(j_0\) minus its \(a_i'\equiv0\bmod P_0\) refinement of step b. Poisson on step \(L_i\in\{j_0,b\}\) on side i has height \(|z_i|\lesssim_* c L_i/(H P_{3-i})\), with \(j_i z_i\equiv L_i X_*(c)\), and front \(H P_{3-i}/L_i\). At the first peak multiply the centered integer by E; its height is \(\lesssim_*c P_1j_1 L_1/H\ll cB^2 A^\epsilon/H<c/2\). Consequently
\[
 E j_1 z_1=\operatorname{center}\!\left(\frac{L_1x_0}{bs}\bmod c\right)\ne0 .
\]
For each fixed true \(c,x_0,b,s,L_1\) this determines divisor-many actual ordered \(P_1,P_2\), also divisor-many \(j_1\); at each such pair the centered congruence on side two determines divisor-many \(j_2\). Tails are uniform by the same smooth hats and size ratios as in the directed proof. Multiplying the two peak amplitudes and \(1/E\) gives \(\ll_*H^2/(L_1L_2)\). Summing the true small-part residues and b yields \(O_*(H^2)\) per actual \(c,x_0,s\); the relative same-long intersection is \(H^2/(BS)\), exponent \(-.054715\). This is the principal correction on the actual \(s\ne t\) slice, not signed monotonicity or a restriction of a contracted norm. The actual \(P_1\ne P_2\) cut is kept at fixed primes throughout.

Thus (with the analytic inputs of the directed note) the double marker is paid as its own signed term. Combining with a separately verified reflected single marker requires the exact linear union \(A+B-A\cap B\) using the **same** raw Fourier tables and subsequent projection. Nothing here estimates the genuine doubly unmarked, both-distinct nonprincipal residual.

[Exact double-scale phase and frame check](check_first_box_native_j_double_opposite_marker.py) verifies 3,888 iterated-marker phase records, 354 reduced lift phases, 216 centered product equalities and the 64 exact frame corners. No analytic estimate is formalized.

## 3. Reflection and the exact two-marker deletion

Take the mode triangle before the original norm as in J, so within each comparison the two factors are the same fixed original table and its conjugate. Exchanging the two genuine right labels, their digit hats and their Fourier indices preserves the true both-distinct and unit/tail γ gates; the fixed-representative principal projection is real self-adjoint. Thus the reflected single is the conjugate of the verified directed single (or equivalently the uniform directed proof with the two retained modes exchanged). On the raw pair apply the identity for the two indicator events, A+B−AB, before evaluating the same projected pairing. The three verified estimates therefore pay their union, with no bound here on the doubly unmarked nonprincipal correlation.
