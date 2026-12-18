# #478 exact s-old cusp contribution of the second s-root branch, both s-unit indices

Keep the exact [second s-root subtraction](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-root.md), its first both-completed u source, and the [natural second support](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-natural-support.md): \(K\ll_* S^3,\ V\ll_* IGS^2\), bounded original \(X\), all real shifted detector modes, literal \(k\ne0,\ (A,k)=1\), all exact r options, and every actual Möbius modulus label \(a\mid k\). In the \(s\nmid\xi\) character expansion retain those \(\psi\) with \(\chi=\psi^2\) nonprincipal, thus conductor exactly \(s\), and take **only** \(s\nmid\nu\). No condition \((\nu,k)=1\) is needed. This note estimates only the discrete holomorphic and Maaß subspace old at s from one lower power of s in *that exact mixed-cusp trace*. There is no continuity-spectrum, primitive s-new, or s-divisible \(\nu\) claim.

## 1. Actual cusp gauges and unnormalized lift measure

Put \(p=s,\ R_0=r t_2 I,\ M=t_1a,\ Q_0=pR_0,\ Q=pQ_0\). These are exact divisors at levels \(N_-=Q_0M,\ N=QM\), respectively; \((p,M)=1\) by the actual true primes and \(a\mid k\). Write \(Q A_Q+M B_Q=1\). Take the fundamental determinant-normalized exact-divisor gauges
\[
 W=\frac1{\sqrt Q}\begin{pmatrix}Q&-B_Q\\ QM&QA_Q\end{pmatrix},
 \quad
 W_0=\frac1{\sqrt{Q_0}}
   \begin{pmatrix}Q_0&-B_Q\\ Q_0M&Q_0 p A_Q\end{pmatrix},
 \quad
 a_p=\begin{pmatrix}\sqrt p&0\\0&1/\sqrt p\end{pmatrix}.
\]
Both gauges give the normalized width-one period at the actual cusp \(1/M\) for their respective levels; these are Atkin–Lehner normalizers at their exact divisors, and conjugate the primitive multiplier of modulus p because it lies wholly in those divisors. The upper gauge W is the exact gauge of the parent. There is the literal equality \(W=W_0 a_p\). Direct determinant-cleared multiplication also gives \(a_p W=\gamma W_0\), where
\[
 \gamma=
 \begin{pmatrix}
    p^2 Q_0 A_Q+M B_Q &(p-1)B_Q\\
    Q_0M(p-1)A_Q & MB_Q+Q_0 A_Q
 \end{pmatrix}\in\Gamma_0(N_-).
\]
Its lower-right entry is \(1-(p-1)Q_0 A_Q\equiv1\bmod p\), so its actual nebentypus factor (or conjugate under the chosen trace convention) is one. Thus there is no extra translation or p-related additive phase at either lifted cusp.

Use the literal unnormalized Haar Petersson measure of [Drappeau §4.1.2, orthonormal basis convention](https://arxiv.org/pdf/1504.05549#page=10). The lower-level forms \(f\) are norm-one there, including all old directions away from p if present. The two lifts of each \(f\) at N, denoted \(e_0,e_1\), are
\[
                 e_0=p^{-1/2}f,\qquad e_1=p^{-1/2} f|a_p .
\]
The scale of the first is the actual covering index \([\Gamma_0(N_-):\Gamma_0(N)]=p\), since \(p\mid N_-\). After changing variable by \(a_p\), the second norm has the conjugate subgroup in \(\Gamma_0(N_-)\) with extra condition \(p\mid b\) on its upper right entry, also of index p. The determinant-normalized slash carries exactly the usual \(p^{k/2}\) in classical holomorphic weight k and no extra factor for weight-zero Maaß. It is unitary for the respective measure. Both norm computations give the same \(p^{-1/2}\) factor, not the \(p+1\) index of an unramified lower form.

## 2. Non-real Gram and the actual mixed coefficient

For completeness compute the lift overlap by the adjoint U operator at the lower level. Let \(\Gamma=\Gamma_0(N_-)\), \(\delta=a_p^{-1}\). The left coset reps in \(\Gamma\delta\Gamma\) can be taken as \(\delta n(j)\), \(j\bmod p\), because its intersection subgroup inside \(\Gamma\) has \(p\mid b\); the adjoint double coset \(\Gamma\delta^{-1}\Gamma\) has reps \(a_p\gamma_j\), \(\gamma_j=\begin{pmatrix}1&0\\N_-j&1\end{pmatrix}\), because the corresponding intersection is \(\Gamma_0(N)\). The multiplier extension in either double coset is legitimate: the matching intersections under the diagonal conjugation have the same lower-right entry. Give \(\delta\) multiplier one. All these representatives use unipotents with lower-right entry one, and inversion is the adjoint double coset with complex conjugate multiplier. Thus the true normalized \(\mathscr U_p=p^{-1/2}\sum_j |_k\delta n(j)\) has \(\mathscr U_p^*=p^{-1/2}\sum_j |_k a_p\gamma_j\) on this lower space, and the latter sum is exactly \(p^{-1/2}\operatorname{Tr}_{N/N_-}(f|a_p)\). This computation is in weight zero or any actual even weight, with the usual \(\det^{k/2}\) slash, including k=2.

The p-local central character of a lower cuspidal representation is primitive of conductor exponent one. At this exact lower level its local conductor is one, so its generic local representation is a principal series with one unramified and one exponent-one ramified inducing character. Indeed the principal conductor is the sum of the two exponents; a twisted Steinberg of conductor one has unramified central character, and a supercuspidal has exponent at least two. See the conductor formulas in [Saha §2.4](https://webspace.maths.qmul.ac.uk/abhishek.saha/research/sup-norm-level-hybrid.pdf#page=11) and the conductor-one ramified principal series discussion in [Martin §4](https://kimballmartin.github.io/papers/rootno-corr.pdf#page=14). Unequal inducing ramification rules out a complementary series, so the unique unramified inducing parameter, the normalized U eigenvalue \(\lambda=\lambda_f(p)\), has modulus one. The local lower new direction is one-dimensional; a lower spectral basis can be chosen eigen for this operator and its adjoint, commuting with the remaining spectral and outside-level Hecke labels. The same facts apply to the right Atkin–Lehner lower form in the conjugated character space. Orthogonality of other lower forms persists in the two-lift Gram, since this trace operator is scalar on each local direction and respects the orthogonal bases away from p.

With \(\langle f,g\rangle\) linear in its first argument the resulting two-lift Gram \(G_{ij}=\langle e_i,e_j\rangle_N\) is
\[
          G=\begin{pmatrix}
                 1&\lambda/\sqrt p\\
                 \bar\lambda/\sqrt p&1
              \end{pmatrix}.
\]
Indeed \(\langle f,f|a_p\rangle_N=\langle f,\sqrt p\,\mathscr U_p^* f\rangle_{N_-}\). Use the entire inverse Gram, not a product of normalized diagonals. For the original conjugate-first spectral product its \((0,1)\) entry is \(-\lambda/(\sqrt p(1-p^{-1}))\) in this convention: if the orthonormal rows are \(T(e_0,e_1)\), then \(TGT^*=1\) and \(T^*T=G^{-1}\).

For \(p\nmid A\xi,\nu\), write \(\mathcal R_a(n)\) for the original normalized Fourier coefficient at the indicated cusp, using \(\sqrt{|n|}\rho_a(n)\) for Maaß (and its holomorphic counterpart). The two actual columns on \((e_0,e_1)\) are
\[
     p^{-1/2}(\mathcal R_{\infty,f}(A\xi),0),\qquad
     p^{-1/2}(0,\mathcal R_{1/M,f}( \nu)),
\]
where the right lower coefficient is at \(W_0\) and uses the actual original sign of \(\nu\). Indeed \(f|a_p\) has no p-unit coefficients, so on the right the identities of §1 exactly exchange which lift vanishes. No additional coefficient rescaling applies on these unit indices. Consequently the exact discrete old block contributes the original arch weight, unchanged at the same \(t\) or k, times the lower mixed spectral coefficient product with multiplier
\[
                    -\lambda/(p^{3/2}(1-p^{-1})).
\]
The original trace is not reapplied at the lower geometry: this is an exact term-by-term identity of spectral measures, and the lower level is only used for positive bounds on the two coefficient columns. Both \(p^{-1/2}\) lift factors remain present. In particular after the exterior Gauss mass \(O(\sqrt s)\) there is the genuine scalar saving \(S^{-1}\).

## 3. Full natural two-unit aperture in these cusp spectra

At the actual lower level the even-character conductor is still s. Its two singular cusps have self-modulus \(N_-\), and all previous inverse-Hecke factors at A are still outside the level. The regular/exceptional Maaß comparison of [the original Maaß wedge](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-maass-wedge.md) is applicable on these lower coefficient norms with \(j=2\), including arbitrary other q-supported b-powers in ν and the \(b^{-1/4}\) versus \(b^\theta\) argument. The function multiplying the lower spectral product above has bounded unit factor from \(\lambda\) and can be charged at the absolute Hölder comparison. Correctly, the lower conductor character continues to charge \(\sqrt s\) in its length floor and \(s\) in its fixed-index exceptional radius; only the **exterior** character mass has been combined with the old lift factors. Put \(Q_-=(4+i)\sigma\), the lower level log bound. With the same \(\Delta,x\) as before and \(v=\log_A V,\ \kappa=\log_A K\), put
\[
 Y_-=\frac{Q_--\kappa}{2}
       +\frac{(Q_--2v)_+}{4}
       +\frac{(2Q_- -\sigma-1)_+}{4}.
\]
The resulting native exponent is at most
\[
 \frac{7\sigma-1}{2}-\sigma-\frac{\Delta}{2}-x+\frac{\theta}{2}
 +\frac{(2v+\sigma/2-Q_-)_+}{4}
 +2\theta(x+\Delta/2-Y_-)_+ .
\]
The monotonic proof in the parent applies unchanged to \(\kappa,v,x\). At the actual worst \(\kappa=3\sigma,v=g+(2+i)\sigma,x=0\) one has \(\Delta=0\) and the exceptional deficit is absent even with the elementary lower radius \(Y_-\ge (Q_--\kappa)/2\). The exact maxima are \(-5579920/(128\cdot10^6)\) at \(I=1\) and \(-854960/(128\cdot10^6)\) at \(I=r\). The holomorphic comparison at the same lower level has both true \(K,V\) floors bounded, uses Deligne on the outside-level factor, and already saves \((7\sigma-1)/2-\sigma<-.1308\) at its worst corner without any extra small-X selection. The original tests at both signs retain the same arch, including the absent opposite-sign holomorphic spectrum. Thus the entire natural \(\nu\) two-unit aperture is paid here, all actual a and both r roots included. The higher conductor at s and continuous spectrum are untouched.

[Exact cusp matrix identities, inverse-Gram size, and native corners](check_478_uncut_common_two_address_whole_e_same_cusp_joint_u_second_s_old_units.py).
