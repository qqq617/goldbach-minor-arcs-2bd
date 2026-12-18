# #478 exact uncut compact switch: four true-prime old blocks and the right new prime axes

This is a holomorphic-only reduction of the actual [full auxiliary signed Weber switch](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-uncut-weber.md) and its [uncut neutral-arm splice](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-uncut-neutral-splice.md). Keep its actual normalized coefficients and dyads, not the older finite-B or radial cut. Retain the initial original small a,d cuts, actual d_0 and all the original h/aperture and k restrictions; in particular a|k, (A,k)=1, and no additional right k- or ν-unit condition is inserted. Write Q=rp, T=t₁t₂, N=QT, P′=pt₂, R′=rt₁, q=aN, R=aR′ and A″=A/(dd₀). The four true distinct primes r,p,t₁,t₂ are A-units of size S and occur at exponent one in q, since a≤A^.000200. The signed support is ε=sign ξ=sign ν, m_sw=−εm>0, ν_+=|ν|, with exterior e_{P′}(−εν_+ k⁻¹) occurring once. The left index in the re-Petersson comparison is A″m_sw, the right index ν_+, at ∞ and the cusp scaled by W_R. Here m is a unit at all four true primes, ν_+≥1, and no unit condition on ν_+ is assumed in the old blocks.

**Result.** At every true retained M dyad up to the already verified smooth upper continuation M≪_* (ad/d₀)S⁶/K, the signed part old at some true prime is O_*(A^{−.057035}) after all original scalar summations. In the complementary all-four-new part, the entire true right nonunit union (ν_+,N)>1 is O_*(A^{−.1308625}). The constants in the margins refer to the source box and can be decreased to absorb fixed subpower losses. In particular this leaves the genuine all-four-new, both-columns true-unit compact switched component. This claim does not concern either Maaß comparison, a cut on the old B kernel, or any separate first-box proof.

## 1. The exact level projections and the two old vectors

Use the standard holomorphic orthogonal decomposition at level q into primitive-conductor isotypes, including arbitrary degeneracy vectors in the a part. For a true prime ϖ||q the old projection is the sum of the isotypes with primitive conductor missing ϖ, and the new projection is its orthogonal complement. The four projections therefore commute. Partition the old union by its first old prime in the fixed order r,p,t₁,t₂, requiring all preceding true primes present in the primitive conductor. At a given first old ϖ this is **exactly** the two-lift sector of the corresponding orthogonal subspace at q₀=q/ϖ, with those same preceding conductor conditions. Both exact Atkin–Lehner and good Hecke operators preserve primitive isotypes: they commute with the Hecke actions away from q, which distinguish the isotypes. No orthogonality between different changing levels is invoked.

For f normalized in the unnormalized Petersson inner product at q₀, chosen in an orthonormal basis of that subspace and an eigenvector of the good T_ϖ, put f₀=f and f₁=f|_κ a(√ϖ)=ϖ^{κ/2}f(ϖz), where a(s)=diag(s,s⁻¹) and the slash is the determinant-one slash. Then at q the Gram matrix is
\[
 G=(\varpi+1)
  \begin{pmatrix}1&\eta\\ \eta&1\end{pmatrix},\qquad
 \eta=\frac{\sqrt\varpi\,\lambda_f(\varpi)}{\varpi+1}\in\mathbb R.
\]
Indeed both embeddings have norm square ϖ+1. The first index is [Γ₀(q₀):Γ₀(q)]; for the second change variables by a(√ϖ), after which the same index is that of the subgroup with imposed upper-right divisibility by ϖ. Reduction of Γ₀(q₀) modulo ϖ is not restricted, since (q₀,ϖ)=1, and the two subgroups reduce to the two borels. The trace of f₁ from q to q₀ is √ϖ T_ϖ f: its summands over Γ₀(q)\Γ₀(q₀) are exactly the right slash representatives of the unramified determinant-ϖ double coset, with normalized operator ϖ^{-1/2} times that sum. This gives the off-diagonal above and also orthogonality between the two-lift blocks of the distinct base orthonormal vectors. This local proof needs no squarefreeness of q₀. The normalization agrees with the prime transition in [Iwaniec–Luo–Sarnak, §2, (2.24) and Lemmas 2.4–2.5](https://www.numdam.org/article/PMIHES_2000__91__55_0.pdf).

The true mixed Fourier projection is insertion of
\[
 G^{-1}=\frac{1}{(\varpi+1)(1-\eta^2)}
         \begin{pmatrix}1&-\eta\\-\eta&1\end{pmatrix}
\]
between evaluation on the conjugated first column and the second column. This is the same projection as sum over a full-level orthonormalization of f₀,f₁. By Deligne its diagonal entries are O(ϖ^{-1}) and the off-diagonal O(ϖ^{-3/2}) uniformly (the finitely small primes have a strictly positive determinant also by the same bound). For the normalized Fourier coefficient ρ_f(n)=a_f(n)n^{-(κ−1)/2} the actual relation is
\[
                  \rho_{f_1}(n)=\sqrt\varpi\,1_{\varpi\mid n}\rho_f(n/\varpi).
\]
The \(\Gamma(\kappa-1)/(4\pi)^{\kappa-1}\) harmonic normalization multiplies both traces identically. The factors ϖ+1 and √ϖ are not put a second time into the coefficient or the norm.

## 2. Exact mixed-cusp action and right supports

For an exact divisor B of q use \(W_B=B^{-1/2}\bigl(\begin{smallmatrix}Bx&y\\qz&Bw\end{smallmatrix}\bigr)\) of determinant 1. If (B,ϖ)=1, it is also a valid W_B of level q₀. Moreover \(a(\sqrt\varpi)W_Ba(\sqrt\varpi)^{-1}\) multiplies the upper-right entry by ϖ and divides the bottom-left by ϖ, so it gives that same level-q₀ Atkin–Lehner class. Hence both lifted directions at the actual cusp W_B agree with the corresponding two lifts of f|W_B^{(0)}. At the prime itself, \(W_\varpi a(1/\sqrt\varpi)=\bigl(\begin{smallmatrix}x&y\\q_0z&\varpi w\end{smallmatrix}\bigr)\in\Gamma_0(q_0)\) and \(W_\varpi^2\in\Gamma_0(q)\). Thus W_ϖ actually swaps f₀,f₁ with no extra factors. Multiplication of the coprime exact-divisor classes gives \(W_R=W_\varpi W_{R/\varpi}\) when ϖ|R. These class relations are modulo the corresponding Γ₀ group, with trivial multiplier and even κ, so there is no ν-dependent phase; the scaling of the right Fourier column is the exact W_R of the switched identity.

Write R₀=R if ϖ∤R and R₀=R/ϖ otherwise. At the lower level use the single normalized column of \(f|W_{R_0}^{(0)}\), denoted ρ^{R₀}_f. It is still a T_ϖ eigenvector; the unramified recurrence for a unit n gives
\(\rho_f^{R_0}(\varpi^v n)=\lambda_f(\varpi^v)\rho_f^{R_0}(n)\).
The actual positive right index is ν_+=ϖ^v n with (ϖ,n)=1. In the given window V≪_*GS², only v=0,1,2 occur for large A; in any event the recurrence has the harmless bound v+1. The first index A″m_sw is a true ϖ-unit, and remains so at length M/b′ after each good inverse-Hecke restriction b′|A″. Thus only the lift-0 row of the inverse Gram contributes. Writing λ_j=λ_f(ϖ^j), the actual right scalar multiplying the base column ρ_f^{R₀}(n) is
\[
\begin{array}{ll}
 (G^{-1})_{00}\lambda_v+(G^{-1})_{01}\sqrt\varpi\,1_{v\ge1}\lambda_{v-1},
       &\varpi\not\mid R,\\
 (G^{-1})_{00}\sqrt\varpi\,1_{v\ge1}\lambda_{v-1}+(G^{-1})_{01}\lambda_v,
       &\varpi\mid R.
\end{array}
\]
The upper row is O(ϖ^{-1}); the lower is O(ϖ^{-3/2}) when v=0 and O(ϖ^{-1/2}) otherwise. This is a bound on the **actual mixed scalar** from the signed trace, not the product of two independent diagonal bounds. If R₀=1, the evaluated lower cusp is ∞; we are using a spectral Cauchy–Schwarz bound, so need not omit any diagonal of a hypothetical lower geometry. In the present four-prime application R₀ is in fact nontrivial.

For comparison on the full all-four-new sector, use the actual first prime ϖ dividing ν_+, and its exact exponent v≥1. Its primitive conductor has ϖ exponent one, and trivial central character, hence its local representation is an unramified twist of Steinberg, not an unramified/spherical vector. Equivalently the normalized newform identity is λ_f(ϖ)=−ε_f(ϖ)/√ϖ, and λ_f(ϖ^v)=λ_f(ϖ)^v, by the once-ramified Euler factor. This applies also to the present q-vector: all its away-ϖ degeneracy dilations commute with the ϖ coefficient recurrence (their dilation index is a ϖ-unit). In the W_R column the isotype is unchanged, so the same exact recurrence holds after the cusp action. One may also see W_ϖ on every such dilated vector by conjugating it by that dilation: the lower-left entry still belongs to the primitive-level ϖ exact-divisor class, and the upper-right entry is multiplied by the dilation index. Thus each v≥1 gives an actual multiplicative ϖ^{-v/2} bound before the length reduction ν_+/ϖ^v. The other true prime constraints in the partition are simply restrictions of the n coefficient and never use positivity to move a spectral old/new projection through an arithmetic sum.

## 3. Scalar comparison at every true switched dyad

Fix a,d,d₀, the actual tuple, one smooth mode, and a signed k, using the **same** separated weights as [the small-M comparison](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-uncut-weber-small-M.md). Do not pool k and do not need cancellation of \(e_{P'}(-\epsilon\varpi^v n\bar k)\): it still belongs to the right column and has modulus one. The bound for its coefficient norm, with any exact true divisibility restrictions described above, is \(\ll_* \sqrt{V/\varpi^v}\). If this smaller interval is empty the row is zero. In all nonempty dyads the first Bessel and literal h coefficient cost O_* of the square root of their support. The congruence \(d_0m+adT h\equiv0\bmod Q\) gives at most one h for each m in the signed original h interval and at most \(O_*(1+M/S^2)\) m per h. Thus the left norm is at most \(O_*(\sqrt{H(1+M/S^2)})\). The original first Bessel satisfies the same bound uniformly at weight two and higher orders; the true upper M tail may be kept as a subpower factor in this estimate by the pre-existing ξ-smooth decay. No factor was credited for the small M branch of that prior comparison.

First use the original normalized inverse-Hecke identity for the left index A″m_sw, at A″ coprime to q and to q₀. For each divisor b′|A″ this restricts the coefficient to b′|m_sw and maps injectively to length M/b′. A″m_sw itself is **not** treated as a below-level index. Deligne pays the resulting λ_f(A″/b′); there is only a divisor-number sum. Then apply the fixed exact cusp positive holomorphic norm, e.g. [Pascadi Proposition E / Lemma H](https://arxiv.org/html/2404.04239), on the diagonal at the relevant levels (at q₀ for the old and q for the new), with level and weight harmonic normalization as above. A lower-level fixed cusp here is an exact-divisor cusp, which is unitary by the actual W_{R₀}^{(0)} and has the same self-modulus step as ∞. Positivity of each individual squared column permits the restricted orthogonal spectral subspace. The old right length \(\le V\ll q_0\), so has no above-level factor; the lower level left factor, also a safe upper bound for the full-q left norm, is
\[
               O_*\left(\sqrt{1+\frac{M}{aS^3}}\right).
\]
This factor is retained even at weakest K≈S² and actual d as large as A^.001; M need not be below q₀. The bounds apply for each even κ in the genuine rapidly truncated original sum (Lemma H and the original Γ normalization have at most polynomial κ cost and the original coefficients decay in κ).

From the actual source comparison the common prefactor is
\[
        O_*\left(\frac{K\min(1,X)Z}{d\sqrt{aT}\,G^2US}\right).
\]
There are O_*(G/a) true signed k at fixed a, counted only once. Bounding \(H\ll_*S,\ Z\ll_*1,\ V\ll_*GS^2,\ \sqrt T\asymp_* S,\ U\asymp \sqrt{A/(GS)}\), the unweighted scalar comparison (before inserting the old factor, ϖ^{-v/2} length gain, or the new marked factor) is
\[
 O_*\left(\frac{K}{a^{3/2}d\sqrt A}
       \sqrt{1+M/S^2}\sqrt{1+M/(aS^3)}\right).
\]
To bound it uniformly, write \(L=K/S^3\ll_*1\), and
\(M\ll_*\mathfrak L (ad/d_0) S^6/K\), with \(\mathfrak L\) the subpower support slack. For the main \(\sqrt{M/S^2}\) part the bound in units \(S^{7/2}/(a\sqrt A)\) is
\[
 O_*\left(\frac{\sqrt{\mathfrak L L}}{\sqrt{dd_0}}\sqrt{1+\mathfrak L d/(d_0 L)}\right)\ll_*1.
\]
For its endpoint part the bound in units \(S^3/(a\sqrt A)\) is
\[
 O_*\left(\frac{L}{\sqrt a\,d}\sqrt{1+\mathfrak L d/(d_0 L)}\right)\ll_*1.
\]
The original smooth tail absorbs larger dyadic \(\mathfrak L\) before this comparison, so neither losing an auxiliary power in d nor assuming a lower bound on L is necessary. These inequalities use the same original normalizer without borrowing a k-Parseval gain. Summing a harmonically and d,d₀ over the already fixed determinant divisors is subpower. The finite partition by marked prime and valuations is disjoint, up to ordinary true smooth dyadic decomposition.

Even the worst old coefficient contributes \(\ll_* S^{-1/2}\) before the favorable v-shortening, giving \(3\sigma-1/2\le -114070/(2\cdot 10^6)\). The new-at-all marked sector gets \(\varpi^{-v/2}\) in the actual right spectral coefficient and another \(\varpi^{-v/2}\) in its coefficient norm, giving \(\ll_*S^{-1}\) and \((5/2)\sigma-1/2\le -261725/(2\cdot 10^6)\). The literal algebraic and finite checks below do not substitute for the cusp spectral large sieve or the cited newform facts.

[Finite local Gram/normalizer/sign and rational corner checks](check_478_s_full_plain_I1_compact_m_true_prime_old.js).
