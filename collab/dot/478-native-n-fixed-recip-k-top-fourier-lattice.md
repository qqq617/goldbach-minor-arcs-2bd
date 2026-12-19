# #478 reciprocal-k top: longer fixed-A joint Fourier rectangles by the true h lattice

This is a larger signed Fourier selector in the **same freshly expanded raw unit chart** as [the direct short-mode proof](478-native-n-fixed-recip-k-top-short-joint-fourier.md). Keep actual fixed even A, all tight incoming and outgoing dyad labels there, and the actual ordinary smooth \(j\asymp J\), with all signed \(k,\epsilon\), proper good joins and full period lock. The normative parent is its exact equation (1), with \((xjZ,N)=1\), the original **only Q-unit** u gate, and no artificial u/D or prior projective mask. The raw nonunit correction and any earlier ANOVA terms are not identified with a subset of this Fourier chart.

Use any fixed signed canonical unit-mode rectangle \(|m|\le M_R\) mod \(R'=rt_1\), \(|n|\le M_P\) mod \(P'=pt_2\), with both mode labels nonzero at all their own primes. Put
\[
 {\cal M}=M_R M_P,\qquad {\cal D}=(1+M_R/S)(1+M_P/S),\qquad M_R,M_P\ge1 .
\]
The bound is a fixed margin .004000 negative for
\[
 {\cal M}{\cal D}\ll_* A^{.260000}
\]
(with a fixed constant-comparability allowance). In particular products up to \(A^{.260000}\) with both radius caps at most \(A^{.143000}\) are included. Some longer asymmetric rectangles are also included using the displayed multiplicity factor. The wider generic dense signed modes remain open.

## 1. Keep the true h congruence in the exact mode formula

The actual right label \(\lambda\) is positive in \(v^*\asymp V^*\). At fixed true tuple, signed k, a,\(\delta\), x,m,n the exact lock and sole h sum are
\[
 \lambda\equiv-Kj-kR'nx\bmod N,\quad K=P'm+\epsilon R'n,\quad
 \frac1Q\sum_h \omega_H(h)c_Q(\delta\lambda-\epsilon aTh)
\]
with amplitude \(1/V^*\) after the two local affine expansions and exact v progression inversion. No new scalar is inserted. The true m,n unit masks imply K is an N-unit (both signs), and \(\delta,a,T\) are Q-units. The actual left test has its original shifted aperture and is uniformly bounded as in the cited parent, with the same old \(X_{\rm old}(1+D_0)^{-D}\), original joint real dual profiles evaluated at \(t=\lambda/V^*\), and harmonic envelope. Nothing here averages A.

Use the exact squarefree Ramanujan expansion
\[
 \frac{c_Q(B)}{Q}=\sum_{d\mid Q}\mu(Q/d)\frac dQ\,\mathbf1_{d\mid B},
 \qquad B=\delta\lambda-\epsilon aTh.
\]
For a fixed actual h and d the congruence requires \(\lambda=\lambda_h+d w\) for one class \(\lambda_h\bmod d\). Since K is a d-unit, the original common mode lock then selects **one true** \(j=j_h+d z\) modulo d, and leaves exactly
\[
 w\equiv -Kz+c_{h,d}\pmod{N/d},\qquad
 c_{h,d}=-(\lambda_h+Kj_h+kR'nx)/d .
\]
Choose the integer representatives in the displayed original congruences, so \(c_{h,d}\) is integral. The ranges in this translated integer rectangle have widths \(O_*(J/d)\) and \(O_*(V^*/d)\); both signs and the +1 integer endpoints are preserved. In particular no smoothing or binning of h residues replaces the literal \(\omega_H\). Its actual \(\ell^1\) sum is \(O_*(H)\), with \(H\ll_*S\). Formula (1) from the parent is used with the actual phase; it is permissible to bound its surviving signed component by the following absolute counts. This estimate does not remove the Möbius signs from any identity for the residual.

## 2. Planar translated lattice count and true mode multiplicity

For \(b\mid N\) define
\(\Lambda(K,b)=\{(z,w)\in\mathbb Z^2:w+Kz\equiv0\bmod b\}\) (determinant \(b\)). Since \(T=N/Q\mid N/d\) for every real Ramanujan divisor d, all the actual lattices lie in the same \(\Lambda(K,T)\). Let \(\ell_T\) be its Euclidean shortest nonzero vector length. For a translated rectangle of side widths \(L_1,L_2\) in a planar lattice of determinant b with shortest length \(\ell\),
\[
 \#\text{points}\ll 1+\frac{\max(L_1,L_2)}{\ell}+\frac{L_1L_2}{b}.
\]
Here is a uniform proof, including thin intervals or translated endpoints. The shortest vector is primitive in its lattice, hence it extends to an integral lattice basis. Parallel translated lattice lines have spacing \(b/\ell\); their number is \(O(1+\max(L_i)\ell/b)\), and occupancy on each line is at most one plus its intersection length divided by \(\ell\). The intersection-length function of a rectangle across a parallel family is continuous piecewise linear, with variation at most twice its maximum (the axis-parallel endpoint case has the same bound with possible jumps). Its integral is area, so the sum on equally spaced lines is at most \(L_1L_2/(b/\ell)+O(\max(L_i))\). Finally \(\ell^2\ll b\), e.g. by pigeonhole on a square of \((\lceil\sqrt b\rceil+1)^2\) integer points in the b cosets. Substituting proves the bound. Apply it with \(b=N/d\) and lower bound \(\ell\ge\ell_T\).

After the \(d/Q\) coefficients and the sum of actual h weights, the inner j,\(\lambda\) bound at fixed remaining constants and one mode is therefore
\[
 O_*\!\left(H\left[\,1+\frac{\max(J,V^*)}{Q\ell_T}
                      +\frac{J V^*}{Q N}\right]\right).
 \tag{2}
\]
This is before the exact \(1/V^*\) and prime sums. It includes nonprimitive shortest slopes, with no replacement by generic lattice spacing.

Modulo \(t_1,t_2\) the true \(K\) reads \(p t_2m\bmod t_1,\ \epsilon r t_1n\bmod t_2\). These factors are genuine units; independently of the unit character mask, every residue mod T therefore has at most \(O_*({\cal D})\) canonical \((m,n)\) preimages in the actual signed rectangle. This counts possible repetitions when a label radius exceeds one of the true primes. If \(1\le L<cS\) for a fixed \(c>0\) smaller than both true normalized primes, a nonzero \((z,w)\in\Lambda(K,T)\) of length at most L must have \(z\ne0\), \(z\) T-unit: otherwise \(z=0\) would imply \(w\equiv0\bmod T\), and each true prime is bigger than \(L\). It determines \(K\equiv-w\bar z\bmod T\). Hence at most \(O(L^2)\) distinct K residues have \(\ell_T\le L\), with no independence assumption on the prime product. For the actual pair multiplicity this is \(\ll_*\min({\cal M},{\cal D}L^2)\) mode pairs. Summing dyadic intervals below \(cS\), splitting at \(\sqrt{{\cal M}/{\cal D}}\) when it is ≥1, and bounding the remaining terms above \(cS\) by \({\cal M}/S\), yields
\[
 \sum_{\substack{|m|\le M_R,\ |n|\le M_P\\\text{both complete labels units}}}
 \ell_T^{-1}\ll_*\sqrt{{\cal M}{\cal D}} .
\]
The last tail is harmless under the displayed cap (which is smaller than \(S^2\)); if the splitting point is below 1, the trivial \(\ell_T\ge1\) suffices. This uses the **same** true K across every d arm and needs no distribution of primes.

## 3. Physical comparison and exact fixed corners

Use the exact original outside scalar described in the parent. The old raw comparison before Fourier inversion has the actual \(J\cdot N/V^*\) j and Y widths and \(HU/Q\asymp1\). The present step replaces these by (2) times \(1/V^*\); it does not spend \(HU/Q\) a second time. At fixed x,k,tuple, sum (2) over the actual mode rectangle, then count at most \(O_*(S^4)\asymp_*N\) true tuples. The relative bound after dividing by the raw reference is
\[
 \ll_* \frac HJ
       \left[
        {\cal M}+\frac{\max(J,V^*)}{Q}\sqrt{{\cal M}{\cal D}}
           +\frac{J V^*}{Q N}{\cal M}\right].
\]
The primitivity condition and the actual j,x unit masks can be retained by this upper count (we do not claim they become a rectangular coefficient). The translated x slit, with x fixed in the lattice count, has exactly the one \(A^{.002300}\) increase in the parent. It costs no other real derivative or k replication. The same estimates apply after taking the genuine negligible smooth x tails before counting.

Using \(H\ll_* S\), \(V^*\ll_* S^3 A^{.002275}\), and \(J\gg_* S^3 A^{-.005330}\) as actually derived from the tight all-join support, the relative ratio is at most
\[
 \ll_* {\cal M}S^{-2}A^{.005330}
             +\sqrt{{\cal M}{\cal D}}\,S^{-1} A^{.007605}.
\]
The last exponent is the actual \(.002275+.005330\) for \(V^*/J\), used only once in \(\max(1,V^*/J)\). The still unchanged parent raw reserve .000750 and x .002300 produce, at the worst \(\sigma=.145000\), the two exponents
\[
 .000750+.002300+.260000-.290000+.005330=-.021620,
 \quad
 .000750+.002300+.130000-.145000+.007605=-.004345 .
\]
Thus the stated −.004000 leaves the needed .000345 soft reserve. There is no conditional sign assumption on the geometric coefficients in this selected estimate. It is stronger than a bound on a short \(\lambda\) cap (that cap would be empty on the real dyad), but is not a signed bound where the mode-pair mass remains large. No result here installs the x,j,Z-unit selector in an earlier centered ANOVA component; only the canonical fresh raw-unit affine identity is being expanded.

### Correlated extension to \({\cal M}{\cal D}\ll_* A^{.270000}\)

One can keep the same \(\sigma=\log_A S\) when using the actual lower exponent
\[
 j_0=\tfrac12+\tfrac12g-\tfrac72\sigma+\tfrac12\eta
   +\tfrac12\log_A y_\beta+\tfrac12\log_A y_v-\tfrac12\log_A(V_D/S^3)-\log_A\delta
\]
for \(J/S^3\) from the cited short-mode proof. Put \(v_0=.002275\) for the upper exponent of \(V^*/S^3\). After the unchanged .003050 allowance for the parent and x translation, the first/area budget is
\[
 .003050+.270000-2\sigma+\max(-j_0,v_0).
\]
Its two affine branches have respective maxima \(-.016930\) at \(\sigma=.147655\) and \(-.014675\) at \(\sigma=.145000\), with all other tags at their same adverse legal endpoints. The boundary budget
\[
 .003050+.135000-\sigma+\max(0,v_0-j_0)
\]
has branch maxima \(-.006950\) at \(\sigma=.145000\) and \(-.002000\) at \(\sigma=.147655\). The other scale bounds are unchanged; in particular \(.270000<2(.145000)\) keeps the large-\(\ell_T\) tail inside the same square-root estimate. This gives a conservative strict margin .001500 for this larger product including the same fixed soft losses. The earlier .004000 margin still applies to its original .260000 product. Both are native raw-unit bounds only.

[Exact shifted residues, lattice endpoints, mode multiplicity and exponent checker](check_478_native_n_fixed_recip_k_top_fourier_lattice.js).

The checker verifies 61,440 translated fixed-h cosets in the nested lattices (29,579 exact points in each direction), 82,560 Ramanujan decompositions, 984 canonical residue multiplicity entries, 996 genuine short-slope checks, and 128 fixed corners. The conservative independent-corner numerators are −86,480 and −17,380 over 4,000,000; the correlated check is stricter and not needed.