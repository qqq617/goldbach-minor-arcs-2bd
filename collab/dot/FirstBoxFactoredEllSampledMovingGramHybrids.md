# Clean complementary hybrids after genuine Hecke-divisor pooling

Use the \(a_0=1\) smooth-Fricke sampled comparison and the actual fixed-index Cauchy comparison for the one-missing-prime **leading Maaß** term. Inside its same-cusp geometric square this pays (i) the entire **clean globally quadratic** active-level character component at all genuine complementary conductors and cofactors, and (ii) separately the clean all-active component with \(W/S_0\le A^{-.004}\) on complete dyads. Here \(W\) and \(S_0\) are the complementary conductor and cofactor scales defined below. The bounds are on signed geometric components of a positive square; they are **not** a reconstruction of spectral summands. The generic nonquadratic short-cofactor part outside this ratio, the nonunit strata, and the full-new cusp are not obtained.

## 1. Re-pool the actual Hecke divisor in the physical coefficient

The primitive missing-one base is \(B\mathcal L\), \(\mathcal L=t s_1s_2\), \(B\mid b\). The absent right prime r still ranges over its original true prime supports. At fixed residual \(b/B\)-old labels \(u,v\), the true \(u\mid n,\ v\mid k\) lift constraints use \((A,b)=1\). The genuine leading term has \(\lambda_f(r)\rho_f(Ak/v)=\rho_f(rAk/v)\) and normalized r-multiplier \(r/(r+1)^2\) after extracting \(QP_*\sqrt{b\mathcal L}\). The base-remaining old matrix scalar enters fixed-index Cauchy only and is bounded by \(O_\varepsilon(A^\varepsilon)\) after its original factor \(\sqrt{uv}/(b/B)\le1\); it does not change the right column.

Join the two primitive Fourier coefficients and write \(D_A=(D_*,A)\), \(D_X=D_*/D_A\) in each true \(D_*\mid(n/u,A r k/v)\). Then \(D_X\mid k/v\), \(D_A D_X\mid n/u\), \((D_X,A/D_A)=1\), and the exact joined index is
\[
     (A/D_A)\ r\,(n/(uD_A D_X))(k/(vD_X)).
\]
Since \(n\ll_\varepsilon A^\varepsilon F<r\), r is absent in the true join divisors. Now fix the inverse Hecke divisor \(v_0\mid A/D_A\) and allocate \(v_n=(v_0,n/(uD_A D_X))\), \(v_k=v_0/v_n\). This gives the true new n and k indices \(n',k'\) with
\[
 n=uD_A v_nD_X n',\quad k=v v_k D_X k',\quad
 (n',v_k)=1,\qquad y=r n' k',
 \qquad A'=\frac{A}{D_A v_0}.
\]
All \(D_A,v_0,v_n,v_k,u,v\) are fixed-divisor labels of \(A,b\) and cost only a subpower. In particular \(A'\) is independent of \(D_X\). Retain \((D_*,B\mathcal L)=1\), the exact allocation, and other genuine division constraints; the \((n',v_k)=1\) condition is a fixed A-supported Möbius sum. In each Möbius arm it is an additional integer scaling of n with the original support. Such fixed scalings cost divisor multiplicity and only decrease relevant n or right apertures. This argument does not claim to commute a separately imposed exact A-content selector through the pooling; here it is the original complete leading coefficient.

Select a smooth dyad \(D_X\asymp D\), \(D\ll_\varepsilon A^\varepsilon F\), before the spectral square in the single linear comparison. The original arch at fixed \(J,T\) is the 295833ff real separation; n and k rescale on compact positive dyads by \(D_X/D\) as above. A common smooth separation in this ratio, n', k' and r/S transfers the current \(D_X\) factor to a bounded coefficient of the \(D_X\) witness. Each mode carries its own Bessel transform independent of \(D_X\) and has rapidly summable envelopes. For these modes the new n-side is a smooth cap at length \(J_* \ll J/D\) after the fixed divisions (bounded below on nonempty support); the right \(R=r k'\) has aperture \(Y\ll S T/D\). Derivatives in actual normalized n', k' variables cost at most fixed powers of the extracted modes. We use these polynomial costs only inside their rapidly converging tails.

For the **physical** right coefficient in each dyad put \(\tilde q=qD_X\). Then
\[
             \tilde q\, (v v_k k')= B_m,\qquad
                           \tilde q\asymp QD\ll_\varepsilon A^\varepsilon SF .
\]
The original q bounds and weights, the actual \(r,\mathbf r\) and their k caps, and all original \(D_X\)-eligibility remain attached to the witness. We recover \(D_X\mid\tilde q\) divisor-wise and q is then fixed. The factor \(\tilde q\) is a unit at all four right primes, since q is an actual right unit, and \(D_X\le |n|\ll_\varepsilon A^\varepsilon F<\min r_i\). No artificial primality of q or new independence between q and \(D_X\) is used.

Here is the precise extension of 862998a8 needed after this pooling. Take two \(\tilde q,\tilde q'\) records at the same \(k'\) and ordered m. Write \(\tilde q=g a,\ \tilde q'=g a'\) with \((a,a')=1,\ a,a'\asymp U\). The true four signed digit pairs still satisfy
\[
                 a' u_i-a u_i'=r_i j_i,\qquad
                 \sum_i j_i=0,
\]
and after recovering both digit records and \(a,a'\), \(g\) divides the original nonzero \(B_m\); the possible \(D_X,D_X'\) choices are only divisor multiplicity after that. For \(U\ll K\) all rank-one common directions and rank-two counts of 862998a8 are unchanged. For \(U\gg K\), each of the first three nonzero local carrier slots costs \(O_\varepsilon(A^\varepsilon S D_K)\), \(D_K=1+K^2/S\); the exact sum determines the last nonzero \(j_4\). Put \(w_4=(a,j_4)\le C U K/S\). Counting \((r_4,u_4)\) by \(w_4\mid u_4\) and its one class modulo \(a/w_4\) gives
\[
          (1+K/w_4)(1+S w_4/U)\ll K(1+S/U),
\]
also at \(U>S\). This time the \((a,a')\) and last-slot factor is bounded by \(K(U^2+SU)\), not \(KSU\) blindly. Since \(U\ll_\varepsilon A^\varepsilon SF\), the large-U energy is
\[
           O_\varepsilon(A^\varepsilon S^5 K D_K^3 F^2).
\]
Relative to \(S^4 K^4\) it is strict, worst \(F^2K^3/S^2\) when \(K\ge\sqrt S\), with exponent \(5z+3\sigma+q_*-3\le-.086695\) at the upper envelope. All arithmetic witness caps have only been bounded in this nonnegative square. Thus the physical pooled \(k'\)-square stays \(O_\varepsilon(A^\varepsilon S^4K^4)\) uniformly in this D dyad. Packing \(R=r k'\) costs only divisor multiplicity (r recovered as a divisor of the output), also when the right coefficients vary with the true \(t,s_1,s_2\). Denote the original unpooled-in-D energy scale on each level by
\[
               E_{\mathcal L}=\sum_{r,k}|\beta_{r\mathcal L}(k)|^2 ,
 \qquad\qquad \sum_{\mathcal L}E_{\mathcal L}\ll_\varepsilon A^\varepsilon S^4K^4 .
\]
The new physical pooled square need not be pointwise bounded by \(E_{\mathcal L}\), but its **summed** bound has exactly the same \(O_\varepsilon(A^\varepsilon S^4K^4)\) scale by the proof above.

## 2. The actual positive spectral square and geometric hybrid

Use fixed-index spectral Cauchy after this preparation. The original real Maaß transforms outside a fixed small-power spectral height are negligible by their smooth Bessel decay and ordinary sieve; use pinned 005c to positively cover the rest. On the fixed-index side \(A'\mid A,\ (A',B\mathcal L)=1\); the ordinary fixed factor is bounded and Pascadi (3.28) absorbs any original \(Z_0^{-2\theta_f}\) in the square on that side, exactly as in 295833ff. This remains true after pooling because the original compositional arch \(Z_0\), prior to Hecke index transport, did not change. With frozen modes and unimportant universal constants, the other side is the positive square of \(\sum_{n',R}f(n'/J_*)\,g_\mathcal L(R)\rho_f(n'R)\), possibly a finite-Möbius cap arm. Adding the continuous spectrum used by the 005c test is a nonnegative comparison. Neither the source holomorphic spectrum nor an arbitrary spectral projector is being estimated here.

The signed geometric sum of this 005c square is at the actual \(c=B\mathcal L l\asymp J_*Y/Z\). Small Z with \(Bl\) meeting one of the level primes is a trivial arbitrary-power tail as in 65cb9c22: \(Z\lesssim J_*Y/S^4\ll_\varepsilon A^\varepsilon FK/S\), so \(\Phi_Z\) decays to any prescribed power. Beyond this tail keep the exact **clean unit** part \((yy',c)=1\). Meaningful sign twins from other gcd strata are not discarded as errors. When a geometric multiplicative character is nonprincipal at all three level primes, its genuine inducing modulus is \(M=\mathcal L w\); the nonvanishing Gauss case has \(c=Ms\), \(s\) squarefree and \((s,M)=1\), with Gauss coefficient
\[
       \frac{\tau_M(\chi)^2}{M\varphi(M)}
             \frac{\mu(s)^2\chi^2(s)}{s\varphi(s)}
\]
as in a75f114a. In the clean-unit part remove neither \((n',s)=1\) nor \((R,s)=1\): the former is expanded by Möbius in the smooth n-sum and the latter is a right coefficient filter. The remaining M-unit gates are intrinsic to the extended primitive \(\chi\). At a fixed s and \(\xi\), the n-character sum is \(O_\varepsilon(A^\varepsilon\sqrt{J_*})\) by Dirichlet GRH on the actual short smooth translates in Mellin (nonprincipal since all level primes are active); the sum \(\sum_{d\mid s}d^{-1/2}\) from the exact Möbius expansion is subpower. No claim of GRH on an additive twist is used.

On compatible smooth \(w\asymp W,s\asymp S_0\) dyads, \( \mathcal L W S_0\asymp J_*Y/Z\). Use the same single log-product Fourier separation as a75f114a. With \(Z_*=\max(1,Z)\), the log Fourier weight is bounded by
\[
  O_{D_1,\varepsilon}\bigl(A^\varepsilon H_Z Z_*^{-1}
                           (1+|\xi|/Z_*)^{-D_1}\bigr),\qquad
  H_Z=\min(1,Z^{D_2}),
\]
where \(D_2\) is arbitrarily large. At large Z stationary phase uses precisely the 005c \(x^{-1/2}e^{\pm ix}\) geometric profile and curvature \(\asymp Z\) in the log coordinate; the tail uses integration by parts, as in a75f114a. The c-cutoff is a bounded smooth s-weight for each log mode. Gauss absolute values, original scalar \(\mu^2(s)\chi^2(s)\), and both right unit filters are used at fixed actual s before estimating in \(\chi\) or \(\xi\).

The hybrid input in this geometry is elementary. For the primitive family of moduli \(\mathcal L w\) with \(w\asymp W\), reduced additive fractions have spacing \(\gg1/(\mathcal L W^2)\), because \(\mathcal L\) is common. The Gauss expansion plus character orthogonality majorizes the primitive character square by the additive large sieve at these reduced fractions. If the character \(\chi_{\mathcal L}\) is fixed, one can instead absorb its values into the right coefficients and sieve only the primitive \(\chi_w\) with spacing \(\gg1/W^2\). In either case, for Mellin modes in an interval of length \(H\ge1\), Fourier smoothing of the log variable (Gallagher) gives a factor
\[
                \Delta^{-1} H+Y'
\]
for an integer coefficient column of aperture \(Y'\). To see this, convolve the point measure at \(\log R\) with an interval of width \(\asymp1/H\); its Fourier transform has size \(\gg1/H\) on the test interval after translating the Mellin center. Each resulting real window contains R in an ordinary interval of length \(O(Y'/H)\), so the additive sieve there costs \(\Delta^{-1}+Y'/H\). Integrating the windows and undoing the Fourier smoothing supplies the asserted bound. This proof permits an arbitrary \(s\)-dependent fixed filter (here \(s\) is held fixed), but not a moving w-coefficient. The actual \(g_\mathcal L(R)1_{(R,s)=1}\) is fixed in w, even though it may vary arbitrarily with the original t. Weighted use of the displayed Fourier envelope replaces this factor by \(H_Z(\Delta^{-1}+Y'/Z_*)\). Omitting some primitive characters in a positive hybrid square causes no issue.

For the physical pooled column this gives, after the two n-sums and Gauss factors and after summing actual \(s\asymp S_0\),
\[
    O_\varepsilon(A^\varepsilon) H_Z J_*
        \frac{\Delta^{-1}+Y/Z_*}{\mathcal L W S_0}\,
                   \|g_\mathcal L\|_2^2
\]
for the signed geometric component. For globally quadratic \(\chi^2=1\) in the all-level-active sector, the \(\chi_\mathcal L\) twist is the **one** product of the three nonprincipal quadratic local characters, independent of w. Use \(\Delta^{-1}=W^2\) (enlarge the real primitive \(\chi_w\)-subset in the nonnegative hybrid step). Thus the relative factor is \(W/(\mathcal L S_0)+Z/(J_*Z_*)\), \(O(1/J_*)\) uniformly. For arbitrary all-active primitive inducing \(\chi\), use \(\Delta^{-1}=\mathcal L W^2\), giving \(W/S_0+Z/(J_*Z_*)\). More explicitly, on the retained dyads \(H_ZW/S_0\ll_* J_*Y/\mathcal L\ll_* bFK\) because \(S_0\gg1\) and \(H_Z/Z\ll1\); this is \(o(S)\) with a fixed power. It supplies both the asserted quadratic small first term and, when \(Z<1\), the bound with the displayed small-\(Z\) envelope retained on that term. These bounds include \(w=1\), \(s=1\) on nonempty dyads and all the true B-divisibility gates; restrictions reduce a positive hybrid norm at fixed s and may not be imported to the opposite cusp.

## 3. The synthetic smooth Fricke correction is a different column

The \(a_0=1\) artificially subtracted coefficient is \(M_m\tau_m^\pm(k)\), not physically qD-pooled. It is dealt with by its exact long smooth k-shape. At fixed missing r, sign and true \(\mathcal L\), write the normalized multiplier as \(\omega_r=M_m/\mathcal Z_m\), \(\mathcal Z_m\asymp T_0=bKS^2\) the actual normalization on k-units. Then
\(
 \sum_r|\omega_r|^2\ll T_0^{-1} E_\mathcal L
\)
by the true \(M_m\) bound; \(\omega_r\) is independent of w at this level. A nonempty original k dyad for this correction has \(T\asymp T_0\). Its regular cap in k', after genuine k-division and fixed log arch modes, is smooth at length \(T_0/(v v_k D_X)\), with the smooth factor \(w_\pm(v v_k D_X k'/T_0)\). At a fixed \(D_X\), the n cap is smooth at its own inherited divided scale; both can keep the actual divisor-dependent mode multipliers (a fixed real phase or a smooth log power), which just translate GRH Mellin integrals. No primitive character is applied to an unsmoothed additive twist.

At the three retained level primes the k'-unit gate is intrinsic to \(\chi\), and \(D_X,v,v_k\) are actual right units. At the absent r retain exactly \(1_{r\nmid k'}=1-1_{r\mid k'}\). In the first term, fix s and remove inadmissible r not s-units; the smooth k'-sum with \((k',s)=1\) (Möbius, as for n) costs \(O_\varepsilon(A^\varepsilon\sqrt{T_0/D_X})\) by Dirichlet GRH under the same primitive \(\chi_M\). This factor is independent of the varying r in the right hybrid, and the remaining twist acts on the **short r column** of aperture S with coefficients \(\omega_r\). If r shares the inducing conductor, \(\chi_M(r)=0\) handles that genuine vanishing; there is no assertion that the absent r must be unramified for every auxiliary χ. The original smooth arch r and \(k'\) modes can be separated independently as in §1.

For the \(r\mid k'\) term use \(k'=r j\) literally; the right index \(R=r k'\) is now \(r^2 j\). Separate the actual real smooth factor involving \(r/S\) and \(j/(T_0/(v v_k D_X S))\) before χ summation, with summable modes and no change of masks. The short j sum with the true s-unit condition costs \(O_\varepsilon(A^\varepsilon\sqrt{T_0/(D_X S)})\) on nonempty support. The remaining r-character is \(\chi_M(r^2)\), not \(\chi_M(r)\) or an arbitrarily assumed unit phase, and the Mellin mode is the corresponding r² mode. Thus hybrid uses aperture **\(S^2\)**, but with the extra \(S^{-1}\) in its squared j-size. Coefficients at r² have the same \(\ell^2\)-norm because r ranges over actual distinct labels. Any r dividing s was already removed by the true R-unit gate. All existing \(D_X\) filters only restrict the right r coefficients or constrain a fixed scale and do not affect the smooth n' and j progression used in GRH.

For each actual \(D_X\), the n' GRH bound contributes \(O_\varepsilon(A^\varepsilon\sqrt{J/D_X})\) using the original J and the actual divisions (ignoring further fixed divisor improvements). Combined with k'/j cancellation and the \(\omega\)-norm, the factor is \(\sqrt J/D_X\) on the right r hybrid after taking its square root; for j there is also \(S^{-1/2}\). Use Minkowski **before** squaring over the actual character and Mellin modes and sum \(\sum_{D_X\asymp D}1/D_X\ll1\) within the genuine dyad. This pays the synthetic arm without accusing it of preserving a physical q-pooling square. It gives respective relative bounds, with overall \(J E_\mathcal L\) as normalization,
\[
 O_\varepsilon(A^\varepsilon)H_Z\left(
       \frac{\Delta^{-1}+S/Z_*}{\mathcal L W S_0}
      +\frac{\Delta^{-1}+S^2/Z_*}{S\mathcal L W S_0}\right).
\]
In the globally quadratic case this is \(O_\varepsilon(A^\varepsilon S^{-2})\); in the general clean active case it is \(O_\varepsilon(A^\varepsilon(W/S_0+S^{-2}))\). All \(s\)-unit filters are held fixed while applying each w sieve. The mixed physical/synthetic contribution is bounded by Cauchy in the same *absolute* character/log-mode quadratic majorant, so it costs no more than the sum of these already-bounded squares. This bounds the absolute size of the linearly extracted signed geometric component; it does not turn the character projection into a positive spectral projector.

## 4. Actual use in the leading Cauchy bound

The finite same-sign Kuznetsov test replaces the Maaß comparison by a nonnegative square with its stated signed geometric expansion (plus the prescribed negligible truncation terms). After this exact linear decomposition one can bound the square by a sum of the absolute sizes of its components and then use \(\sqrt{X+Y}\le\sqrt X+\sqrt Y\) for **nonnegative majorants**. A bound below is applied only in that sense. It is not a square root of a sign-changing projection and does not bound the entire clear or active spectral norm.

For the globally quadratic clean component, the physical squared factor is \(O_\varepsilon(A^\varepsilon)\|g_\mathcal L\|_2^2\), **no** \(J_*(1+J_*Y/S^3)\) is inserted. The synthetic bound above is smaller than the same order because \(J\ll F\ll S^2\). The fixed-index factor, all dyads and summable modes contribute subpower. The proof in §1 groups the Hecke divisors before taking this square and costs only actual divisor multiplicity, not an extra \(\sqrt D\) from applying a separate inequality to every integer \(D_X\). Cauchy over the \(O(S^3)\) true \(\mathcal L\)-products costs \(S^{7/2}K^2\) after the verified coefficient squares. The true scalar at each base is \(QP\sqrt b\,S^{3/2}/S\) after extracting the bounded r-mode. Hence the resulting Cauchy cost relative to the actual \(C^2(SK)^2\) is
\[
        O_\varepsilon(A^\varepsilon)\frac{PS}{N^2\sqrt b}
                    \le A^{-.0174+\varepsilon}.
\]

Independently, for the entire clean all-three-active projected component **restricted to full smooth dyads \(W/S_0\le A^{-.004}\)** (quadratic or not), the actual physical component bound is \(1+J_* W/S_0\) times its packed square and the synthetic contribution is \(J(W/S_0+S^{-2})\) times the original packed square. We may bound \(J_*\) by the original \(J\ll_\varepsilon A^\varepsilon F\). The corresponding leading Cauchy cost is at most
\[
 O_\varepsilon(A^\varepsilon)\frac{PS}{N^2\sqrt b}
                       (1+F A^{-.004})^{1/2}
        \le A^{-.0055825+\varepsilon}.
\]
The latter corner is \(q_*+\frac12f-2z-\beta/2-.002\), with worst \(q_*+.5f-2z=-.0035825\). Full smooth mode dyads are assigned to a sector before sums, and their logarithmic number and all admissible fixed-divisor labels cost a subpower. The quadratic statement and this wider-family corridor overlap but are **alternative** bounds; to remove both use the disjoint full quadratic part and the nonquadratic subpart of the ratio corridor, since its majorant holds for any restriction on the characters.

The unknown nonquadratic component with \(W/S_0>A^{-.004}\), the nonunit reduced geometric strata, and the full-new and holomorphic questions are not estimated by these claims. No arithmetic selector from the other sampled forms or old D8 norms is declared to commute with this clean projection.

[Finite divisor-pool, common modulus, and power checker](check_first_box_ell_sampled_moving_gram_hybrids.py).
