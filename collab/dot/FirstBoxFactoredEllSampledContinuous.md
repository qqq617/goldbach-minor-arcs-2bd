# Complete continuous spectrum of the sampled opposite-cusp comparison

In the original signed nonzero-\(n\), four-distinct sampled cusp of 316a2f3f, use the actual pooled \(q\)-coefficient norm of 862998a8 and the exact \(d\)-unit expansion of 06072385. This note pays the **entire continuous component** on the same enlarged positive sufficient sample, with strict room relative to the requested \(A^{-.0054}\) sampled-fourth saving. It does not pay cuspidal packets retaining three or all four right primes, and does not transfer to a different wide-\(h\) comparison.

## 1. Same physical level and right-unit support

The \(r\mid A\) removal uses the positive fourth-norm triangle *before* the expansion, as in 06072385. Thus \(m=\prod_{i=1}^4r_i\) has distinct true right primes, \((A,bm)=1\), and both Fourier indices \(n,Ak\) are units at every \(r_i\): \(0<|n|\ll_\varepsilon A^\varepsilon F\), and \(k=B_m/q\) is a unit at \(m\) by the actual four-prime digit constraints. For every original Möbius term \(e\mid A,\ e\mid d\), put
\[
 L_0=be,\qquad L=L_0 m.
\]
The level \(L\) and relative exact-divisor involution \(W_{bm}\) are those of the original kernel \(S_d(n,Ak\overline{bm})\) with \(d\equiv0\bmod e\) and \((d,bm)=1\). In particular the geometric denominator is \(d\sqrt{bm}\), not \(d\sqrt L\); the common prefactor is \(Q P_*\sqrt{bm}\), where \(Q=S/b\) and \(P_*=PA^{o(1)}\). All \(e\)-terms stay in their original Möbius sum. The base \(be\) can have arbitrary prime powers; only the four distinct right primes are external to it.

## 2. Exact continuous change of frame on Plancherel fibers

Use the actual \(L^2\) Plancherel measures for trivial-character \(\Gamma_0(L')\backslash\mathbb H\), with unscaled hyperbolic area. For \(r\nmid L'\) and \(\alpha_r=\operatorname{diag}(\sqrt r,1/\sqrt r)\), the normalized degeneracy maps from level \(L'\) to level \(L'r\) are
\[
 I_1F=(r+1)^{-1/2}F,\qquad I_rF=(r+1)^{-1/2}(F|\alpha_r).
\]
Indeed the index is \(r+1\); the second map is the first followed by the unitary \(W_r\). These are first defined on actual square-integrable wavepackets. The trace adjoint of \(I_1\) sends cusp forms to cusp forms and constants to constants: in the cusp case the zero constant term persists under the finite trace at each cusp, and constants map to constants by the index. Hence \(I_1\) preserves the continuous subspace, as does \(I_r=W_rI_1\). They intertwine the Laplacian, so act a.e. on the continuous fibers at \(t>0\). The finite double-coset trace gives there
\[
 I_1^* I_r=\Gamma_r=\frac{\sqrt r}{r+1}T_r .
\]
Here \(T_r\) is the normalized self-adjoint unramified Hecke operator: our trace of the raw lift is \(\sqrt r T_r\), not \(T_r\). On the *actual base continuous fiber* its norm is at most \(2\), since in the induced unitary Eisenstein basis the eigenvalue is
\(\psi_1(r)r^{it}+\psi_2(r)r^{-it}\). This applies to all inducing characters at the base, including characters ramified at proper prime powers of \(be\); \(r\) is outside the base. For primary references see [Kaneko, §2.4, (2.18)–(2.19)](https://www.cambridge.org/core/journals/forum-of-mathematics-sigma/article/motohashis-formula-for-the-fourth-moment-of-individual-dirichlet-l-functions-and-applications/5DCDC7B095189BEA1CA5D67F30993508) for the continuous spectral basis and Hecke actions, and [Young, *Explicit calculations with Eisenstein series*](https://arxiv.org/abs/1710.03624) for the general-level cusp/primitive-character change of basis.

The joint map \((I_1,I_r)\) on fibers has Gram
\[
 G_r=\begin{pmatrix}1&\Gamma_r\\\Gamma_r&1\end{pmatrix}.
\]
It is injective, since \(2\sqrt r/(r+1)<1\). It spans the actual new-level continuous fiber: at almost every \(t>0\) the dimension is the number of cusps, and [the standard cusp enumeration, Pascadi (3.5)](https://arxiv.org/html/2404.04239#S3.E5) gives
\[
 \#\operatorname{Cusps}(L')=\sum_{w\mid L'}\varphi((w,L'/w)).
\]
This exactly doubles at an external exponent-one prime \(r\). No continuous piece is omitted: the doubling counts the entire cusps frame, not merely the unramified-at-\(be\) basis vectors. Iterating, external Hecke operators commute with degeneracies at other primes and with one another (the prime double cosets have disjoint local support). In the \(D\mid m\) bit-indexed frame \(I_D=\prod_{r\mid m}(r+1)^{-1/2}|\alpha_D\) on copies of the actual base Plancherel fiber, the blocks of \(G\) are the tensor product over \(r\mid m\) of the two-coordinate \(G_r\) above (with commuting operator entries on the same base fiber). This is an inverse Gram only for the **new degeneracies**; it does not change the original Plancherel metric on the base or assign an \(L^2\) norm to an individual generalized Eisenstein eigenfunction.

The exact level-\(r\) involution swaps the two \(r\)-coordinates. At level \(L'r\) write
\[
 W_r=r^{-1/2}\begin{pmatrix}a r&B\\ L'r C&d_1 r\end{pmatrix},
 \qquad a d_1 r-B C L'=1.
\]
Then \(W_r\alpha_r^{-1}\) and \(\alpha_rW_r\) belong to \(\Gamma_0(L')\), proving the swap directly. The other exact divisor \(b\) acts unitarily on the base as its own base \(W_b\): conjugating a level-\(L\) representative of \(W_b\) by \(\alpha_D,\ D\mid m\), multiplies its upper-right integral entry by \(D\) and leaves its lower-left integral entry divisible by \(L_0\) after dividing it by \(D\). Thus the conjugate is a representative at level \(L_0\); the same raw base \(W_b\) acts on every bit. This includes \(b=1\) and composite \(b\). Exact-divisor composition gives \(W_{bm}=W_b\prod_{r\mid m}W_r\), modulo the level in trivial character. All operators used here are fiberwise unitaries where asserted; any translations in the chosen exact-divisor cusp scaling only give unit index phases already present in the original weights.

If a Fourier index is a unit at all \(r\mid m\), its evaluation on a raw \(D\)-lift vanishes unless \(D=1\). For \(D=1\) its value is the base evaluation times \(\prod_{r\mid m}(r+1)^{-1/2}\). On inserting \(W_{bm}\) in the second coefficient, the bit there is instead \(D=m\), with the same normalization and base \(W_b\). Orthogonalizing by \(I G^{-1/2}\) on each fiber, the mixed kernel is therefore the \(0\)-to-\(1\) (all-zero to all-one) block of \(G^{-1}\) with a common base \(W_b\), times \(\prod_r(r+1)^{-1}\). Because the blocks commute, each inverse cross factor is \(-\Gamma_r(1-\Gamma_r^2)^{-1}\), of operator norm \(O(r^{-1/2})\). Thus for any two base Fourier vectors \(U(t),V(t)\) the raised mixed kernel is bounded by
\[
 O(m^{-3/2})\|U(t)\|_{\mathrm{Pl},L_0}\,\|V(t)\|_{\mathrm{Pl},L_0}.
\]
This is a joint bound for the complete mixed kernel; it is false to replace it by two uncoupled diagonal lifts at the larger level. The actual base \(W_b\) is merely a unitary insertion in this bound. Constants in the residual spectrum have zero nonzero Fourier evaluations. The point \(t=0\) has zero Plancherel measure.

## 3. Apply the bound to the original signed pooled coefficients

On fixed sign dyads \(J\asymp |n|,\ T\asymp |k|\), set \(Z=4\pi\sqrt{A J T}/(N\sqrt{bm})\). Use the same real separation as 06072385 on the unchanged \(d\)-bump and \(\widehat W_h(nP_*/d)\), putting \(d/N=Z\sqrt{(|n|/J)(|k|/T)}/x\). This puts the Bessel transform of an \(x\asymp Z\) test outside the fiber kernel, with bounded smooth signed coefficients \(a(n)\) and bounded multipliers of \(\beta_m(k)\), and rapidly summable mode tails. No unpooled \(q\), digit-dependent cutoff, or shift of the actual right-unit conditions is introduced. On the continuous spectrum, ordinary real Bessel bounds in [Pascadi Lemma D and Proposition E](https://arxiv.org/html/2404.04239#S3.SS4) allow dyadic \(t\)-summing at subpower cost: \(Z\ll_\varepsilon A^\varepsilon\), the bounded-\(t\) small-\(Z\) logarithm is at most \(O(\log A)\), and (3.21) gives \(O(|t|^{-5/2}+Z|t|^{-3})\) for high \(|t|\), sufficient against the \(O(|t|^2)\) dyadic sieve cost. There is **no exceptional \(Z^{-2\theta}\)** for these real fibers.

Apply [Pascadi Lemma H](https://arxiv.org/html/2404.04239#S3.SS4) separately to the two base Fourier vectors, at level \(L_0=be\) with the true continuous Plancherel measure. The Fourier convention in the continuous part there is \(n^{it}\varphi_{\mathfrak c,\infty}(n;1/2+it)\), equivalently the normalized nonzero Fourier evaluation up to the common spectral conventions. The infinity scaling and Whittaker normalization are level independent; they are the same in the unramified raise and lower identities. Negative signs can be handled by the reflection of the Fourier evaluation, a unitary on the full fiber at trivial character. Since \(k\mapsto Ak\) is injective, the second sequence has the unchanged \(\ell^2\) bound \(\|\beta_m\|_2\), even though its ordinary aperture is \(A T\). We may use the conservative \(\mu(\infty)\le1\) in both sieve factors. Including the \(O(\sqrt J)\) first coefficient norm, and summing dyadic \(t\) with the Bessel test, this gives
\[
 O_\varepsilon(A^\varepsilon)\,
 m^{-3/2}\sqrt J\,\sqrt{1+J}\,\sqrt{1+AT}\,\|\beta_m\|_2
\]
for the separately normalized continuous integral. There is no use of a shorter fixed-\(A\) sieve or of unproved ramified-eigenvalue bounds. As in 862998a8, \(\sum_m\|\beta_m\|_2^2\ll_\varepsilon A^\varepsilon S^4K^4\) and at most \(O(S^4)\) actual \(m\)'s occur, so \(\sum_m\|\beta_m\|_2\ll_\varepsilon A^\varepsilon S^4K^2\). The finite ordered right roles cost only a constant.

Multiply by the true \(Q P_*\sqrt{bm}\), then sum all \(e\mid A\) by divisor cost. With \(J\ll_\varepsilon A^\varepsilon F\) and \(T\ll_\varepsilon A^\varepsilon bKS^2\), the bound divided by \(C^2(SK)^2/b^2\) is at most
\[
 O_\varepsilon(A^\varepsilon)\,
 \frac{QP\,\sqrt b\,S^2\,S^{-6}\,S^4K^2\,F\,\sqrt{A bKS^2}}
 {C^2(SK)^2/b^2}.
\]
For \(z=\log_A N,\ \sigma=\log_A S,\ q_*=\log_A(PS),\ \beta=\log_A b,\ h_K=\log_A K\), using \(h_K\le z+\sigma+q_*-1\) and \(F=N/P\), the exponent is at most
\[
 -\tfrac32\sigma-\tfrac12 z+\tfrac12q_*+2\beta
       \le -0.302760 .
\]
This uniform bound is smaller than the sufficient \(-.0054\) requirement. It is a spectral estimate strictly for the continuous piece here, including base-ramified Eisenstein packets. It leaves the true distinct-right nonzero-\(n\) cuspidal layers with zero or one missing right prime open.

[Finite Gram, Atkin matrix, cusp dimension, and exact exponent checker](check_first_box_ell_sampled_continuous.py).
