# #478 clean ordinary switched H: exact address-Fourier means and their strict bound

Work on the actual clean \(a=d=d_0=1\), signed \(\epsilon=\operatorname{sgn}\xi=\operatorname{sgn}\nu\), ordinary \(B\asymp1\) dyads of the [six-center comparison](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-six-center-unit-characters.md), with \(K/S^3,V/(GS^2),M/M_{\rm nat}\gg_* A^{-.001}\). The expected true signed mixed term is not bounded here. We prove that after an exact address Fourier expansion of the remaining two affine and two unit centers, every term with at least one local \(1/(q-1)\) Fourier mean, \(q=p,t_2\), is strictly paid in the original normalization. These are not further physical right-prime spectral projections. The all-active branch retains two genuinely moving relative prime periods.

## 1. Exact x Fourier comb and y inversion

Use \(Q=rp,\ T=t_1t_2,\ P'=pt_2,\ R'=rt_1,\ N=QT,\ c=jP'\), with distinct true primes in their actual roles and \((j,N)=1\). The latter is the original \((j,R')=1\) together with the shared-\(j\) scope already separated in the six-center note; its extension to the artificial means is not needed. Keep \((\lambda,j)=1\), \((k,P')=1\), \(k\ne0\), and reconstruct \(0\le n_0<j\), \(\lambda n_0\equiv A\bmod j\). Put
\[
   L=\lambda k+\epsilon j,\qquad z_0=\lambda+\epsilon j\bar k\pmod{P'}.
\]
Thus \(z_0\ne0\bmod q\) is precisely \(q\nmid L\). We use the complete multiplicative kernel \(\mathcal M_q(w)\) in the six-center note, including all artificial \(V(w)=0\) or \(W_k(w)=0\) rows. If these were subtracted first in a presentation of the generic core, restore them at their own strictly bounded, uncompleted linear costs in §4 of the six-center note. The local rank-one errors \(\mathcal R_q\) are already paid there; they are not included as Fourier means here.

For \(b\bmod q\), summing the unit-centered distribution explicitly gives
\[
  \sum_{w\bmod q}\mathcal M_q(w)e_q(bw)=
  \begin{cases}
  0,&b=0,\\[1mm]
  1_{q\nmid L}e_q(b n_0\bar j)
       \big[e_q(-b A\overline{j z_0})+1/(q-1)\big],&b\ne0.
  \end{cases}                                                   \tag{1}
\]
Indeed, for \(z_0\ne0\) the distribution is a unit mass at
\((n_0-A/z_0)/j\) minus the uniform distribution on all \(w\ne n_0/j\). If \(z_0=0\) its whole distribution vanishes. These are unnormalized counting Fourier sums; in particular **no** extra factor \(q\) or \(1/q\) accompanies \(1/(q-1)\). The affine center at \(r\) (resp. \(t_1\)) has its unnormalized Fourier coefficient equal to the active root phase at nonzero frequency, and zero at frequency zero. This uses the actual \(1/r,1/t_1\) means, not unit replacements there.

At fixed \(y\), write the \(x\) center of period \(Q\) as its exact finite Fourier series. Summing over all \(x\in\mathbb Z\) against the literal \(\widehat\omega_H(\epsilon(x-y)/Q)\) cancels \(1/Q\) from that finite series: for each signed integer \(h\) it supplies the finite Fourier coefficient at \(-\epsilon h\bmod Q\), times \(\omega_H(h)e_Q(\epsilon h y)\). This is the same comb and literal h support as in the [four-center comparison](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-four-center-and-marked-m.md), now with (1) on the \(p\) slot. In particular \(0<|h|<\min(r,p)\) and the finite coefficient is zero unless \((h,Q)=1\).

Apply the finite Fourier series in \(y\bmod T\) and the full integer y comb *on the original real m test*. With exactly the sign for \(a\) in the four-center note this gives finite y powers \(-a\bmod T\) and samples the actual positive first index
\[
                        D=m_s=\epsilon T h+Q a .
\]
There is no independent hard y or \(\mu\) cutoff. The Jacobian is \(Q=N/T\), exactly as in the four-center comparison. In integrals normalized by \(dm_s/M\), the factor is \(Q/M\) (not \(Q\) as a second exterior count). If \((a,T)>1\) the y Fourier coefficient vanishes, by the affine \(t_1\) center or (1) at \(t_2\); hence \(a\ne0\). The real arch is still compact at \(D\asymp M>0\), and \(|a|\ll_* D_a\), where \(D_a=1+H+M/S^2\ll_* S A^{.001}\). Indeed \(|a|\le (D+T|h|)/Q\), and the genuine near-top lower K allows \(M/S^2\) to exceed S by up to \(A^{.001}\). Complete \(y\) before separating real modes and before any effective Fourier tails.

The \(x,y\) root phases contain \(e_N(-D n_0\bar j)\), and the original m integral contributes \(e(Dn_0/(jN))\). Their product is exactly
\[
             e_j(A D\overline{\lambda N})
           = e_j(\epsilon A h\overline{\lambda Q})\,
             e_j(Aa\overline{\lambda T}).                       \tag{2}
\]
For instance \(1-j\bar j_N\equiv0\bmod N\) and \((1-j\bar j_N)/N\equiv\bar N_j\bmod j\); then \(n_0\equiv A\bar\lambda\bmod j\). This proves (2) even if \((A,j)>1\) or \((j,k)>1\). The two factors in brackets in the reconstructed row are therefore
\[
  \begin{split}
   &1_{p\nmid L}\big[e_p(\epsilon A h\overline{r j z_0})+1/(p-1)\big],\\
   &1_{t_2\nmid L}\big[e_{t_2}(A a\overline{t_1 j z_0})+1/(t_2-1)\big].
  \end{split}                                                   \tag{3}
\]
All inverses in the active terms are applied only on the indicated unit support. The original right twist was already used to define \(z_0\), exactly once. The identity (2) also shows that no canonical \(n_0\) dependence remains in the real arch: its only real occurrence was that explicit phase. Other appearances of \(n_0\) in the six-center expression were in the affine or multiplicative distributions transformed above.

For later clarity, on the stricter diagnostic chart \((j,k)=1,\ (L,N)=1\), the product of (2) with the **two active phases** of (3) is
\[
   e_{jP'}(A D k\overline{R'L})
   =e_{R'L}(-A D k\overline{jP'})\,e(A D k/(N j L)).
\]
The equality holds with the signed \(L\) convention \(e_c(x)=e(x/c)\). The first factor splits as
\[
             e_{rL}(-\epsilon A k h\overline{p j})\,
             e_{t_1L}(-A k a\overline{t_2 j}).
\]
It is **not** a product at common modulus \(L\). Splitting further off \(L\) leaves genuine \(r,t_1\) factors, so the positive common-\(j\) argument below only applies when that norm is taken on a true passive slot of (3).

## 2. The real weights and normalization

Use \(J\asymp\sqrt{AMV}/S^3\), \(Y_0=S^4/M\asymp_*Y_*\), \(U_h=S^2/H\), \(\Lambda\asymp_* J S^2/V\), and the actual signed k aperture \(K_k\). The native counting comparator in the six-center normalization is
\[
                            J\Lambda Y_0 U_h H K_k.             \tag{4}
\]
Here \(H\) is the size of the **uncompleted** \(\widehat{\omega}_H\); on the completed side it is the length of the h list with bounded weight, not a second exterior \(H\). In normalized real integrals on the uncompleted side use \(dm_s/M,\ dn/V\); the external \(MV\) and the original \(1/Q\) have the same status on both sides. After completion pull out \(Y_0/S^2\), since \(Q/M=(Y_0/S^2)(Q/S^2)\), with the smooth bounded last ratio left in the real weight. The four prime measures, \(\min(1,X)Z\), exterior k factors and second Bessel factor used in the [full auxiliary normalization](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-aux-and-physical.md) are unchanged. Thus comparison to (4) is comparison of whole physical amplitudes, counting the one real Fourier Jacobian once.

For completeness the required real-mode separation is only in the six bounded real coordinates \(r/S,p/S,t_1/S,t_2/S,h/H,a/D_a\), at each \(j,\lambda,k,\kappa,\epsilon\) and each original exterior real mode. The arch after sampling is the original real \(n,\xi\) integral and scale weights at \(m_s=D\), with \(e(\lambda n/(jP'))\), both original Bessel tests, and the true smooth B dyad. Its prime-ratio and \(h,a\) dependence is smooth on a fixed compact box; a normalized positive \(m_s/M\) smooth cutoff covers the region \(D\le0\) by zero. The first Weber factor has its original argument \(4\pi\sqrt{|\xi|D/(QN)}\), and the second its original bounded argument \(4\pi\sqrt{A D n}/(j P'\sqrt{R'})\). Divide out only the same bounded-dyad normalized envelope as in the native count, including the original propagated small-argument factor, not an additional stationarity saving. Fixed normalized derivatives of either kernel on these compact dyads are bounded with at most polynomial dependence on \(\kappa\); the original rapid \(\kappa\) weights cover that dependence. Any original hard h-unit condition stays as part of the x list, independent of \(\lambda\), rather than being differentiated in prime ratios.

In the normalized coordinates the derivatives of \(D/M\) are \(O_*(1+S^3/M)\ll_*A^{.001}\), using \(S^2D_a/M\ll_*1+S^3/M\) since \(K\ll_*S^3,\ M\gg_*A^{-.001}M_{\rm nat}\), \(M_{\rm nat}=S^6/K\). All other normalized scale derivatives are bounded here; derivatives of the real n phase cost at most \(A^\eta\) on \(|\lambda|\le \Lambda A^\eta\). The complement is negligible **in each of the four completed terms independently** by arbitrary fixed repetitions of integration by parts in the original smooth n variable; the factors in (2)–(3) have no real n dependence, and all integer counts have polynomial caps. With a smooth periodic extension of a fixed box, applying \((1-\Delta_{\mathbb R^6})^4\) proves summable Fourier coefficients, bounded individually by
\[
   O_*\big(A^{.008+8\eta}(1+|\mathbf v|^2)^{-4}\big).
\]
Here the possible exterior-mode and \(\kappa\) polynomial weights are charged to their original rapid profiles. Coefficients may depend on \(j,\lambda,k\); take their displayed uniform absolute bounds **outside the \(\lambda\)-norms**. Inside each mode the x- and y-list coefficients are products of fixed-role prime weights and signed h- or a-weights independent of \(\lambda\). Distinctness of all prime roles is realized exactly, if needed, by assigning colors independently to primes and averaging separated role lists, multiplying by the constant \(4^4\); tuples with a repeated prime never survive the four different colors. All estimates are uniform in the fixed colored lists and require no prime cancellation. No hard post-Poisson restriction on the address axes is imposed in this factorization.

## 3. Strict estimate for the three Fourier mean terms

Take the x choice \(1/(p-1)\) in (3). For fixed \(j,k\) and separated real mode the passive packet, with possibly colored bounded coefficients, is
\[
 F(\lambda)=
 \sum_{\substack{r,p,h\\(rp,j)=1,\ (h,rp)=1}}
    \frac{b(r,p,h)}{p-1}\,1_{p\nmid L}\,
                          e_j(\epsilon A h\overline{\lambda rp}).
\]
Weights include any fixed gates such as \((k,p)=1\), and the true x h support. Put \(g=(A,j),\ j_0=j/g\). The phase factors through \(j_0\) with unit multiplier \(A/g\), whether or not \(g,j_0\) are coprime. The reducing map from actual \(\lambda\) to its inverse modulo \(j_0\) has multiplicity \(O(1+\Lambda A^\eta/j_0)\) on the actual signed aperture; it applies to the \(\lambda\) different integer lifts and only the originals are used before this positive upper bound.

For the unrestricted \(p\) unit mask expansion, two packed residues agree modulo \(j_0\) only if
\[
                   hQ'-h'Q=\ell j_0,\qquad
                   |\ell|\ll_*HS^2/j_0 .
\]
At fixed \(Q,h,\ell\), the true \((h,Q)=1\) gives \(Q'\) in one class modulo \(Q\), so there are \(O_*(1)\) integers \(Q'\asymp S^2\); \(h'\) is then fixed and the prime-role factorizations of \(Q'\) cost at most two. This includes \(\ell=0\), both signs, and \(j_0=1\). The counting square of the residue coefficients is consequently
\[
             O_*\!\left(H(1+HS^2/j_0)\right),
\]
since there are \(O_*(HS^2)\) source labels and each coefficient has size \(O_*(S^{-1})\). The normalized residual prime measures have not been reinserted inside this positive count. The square from one fixed p is bounded by \(O_*(H S^{-1}(1+HS^2/j_0))\) by the same proof with only \(O_*(HS)\) source labels.

Now remove only the \(p\mid L\) holes inside this passive norm. \(L\ne0\) since \((\lambda,j)=1\) and \(j\asymp J\gg |k|\). For each \(\lambda\) there are divisor-many deleted \(p\) since \(L\) has polynomial height. Cauchy over that actual deleted set followed by a sum over \(p\) bounds the deleted square by the sum of the individual fixed-p norms. Only **inside each positive fixed-p square** may its condition \(p\mid L\) be released. Summing these fixed-p bounds over the \(O_*(S)\) possible primes restores the unrestricted squared coefficient bound, up to a subpower. Complete Parseval on \(j_0\), with the legitimate \(\lambda\)-multiplicity, gives
\[
 \sum_\lambda |F(\lambda)|^2
              \ll_* (j_0+\Lambda A^\eta)H(1+HS^2/j_0).
\]
This is not the assertion that a moving unit mask commutes with a Fourier operator.

Take the opposite y packet trivially, with \(O_*(D_aS^2)\) labels \(t_1,t_2,a\), whether its bracket uses the active phase or \(1/(t_2-1)\). Cauchy over the actual signed \(\lambda\) aperture, multiplication by \(Y_0/S^2\), and division by the per-\(j,k\) count \(\Lambda Y_0 U_h H\) in (4) give, before charging the real-mode cost, at most
\[
      O_*\!\left(A^\eta\frac{D_a}{U_h\sqrt H}
          \sqrt{(1+j_0/\Lambda)(1+HS^2/j_0)}\right).
\]
For the alternative with an active x choice and a y mean, apply precisely the same counting proof to \(a/T\) with coefficient \(1/(t_2-1)\) and bound \(|a|\ll_*D_a,(a,T)=1\). The \(t_2\mid L\) holes are handled by its fixed-\(t_2\) norms; x has \(O_*(HS^2)\) trivial labels. The resulting ratio is bounded by
\[
      O_*\!\left(A^\eta\frac{\sqrt{D_a}}{U_h}
          \sqrt{(1+j_0/\Lambda)(1+D_aS^2/j_0)}\right).
\]
In both bounds first replace \(D_a\) by S at total cost \(O_*(A^{.001})\): the x bound pays a whole \(D_a/S\) in its opposite trivial count; the y bound pays its square root in the packet size and at most its square root in the wrap count. Then the front factor without \(A^\eta\) is at most \(O_*(S^{-1/2})\), because \(H\ll_* S,\ U_h=S^2/H\). These cases are disjoint by assigning the both-pass term to the x-mean proof, counting it only once.

Finally \(1+j_0/\Lambda\ll_* 1+G/g\), and \(1+S^3/j_0\ll_*g(1+S^3/J)\). At each actual \(g\mid A\) there are \(O_*(J/g)\) j labels in the dyad, including at the top endpoint \(g\asymp J\); \(\sqrt{g+G}/g\le \sqrt{1+G}\). Summing g at divisor cost yields the strict full-dyad ratio
\[
             O_*\!\left(A^{.009+9\eta}
                  \sqrt{G/S}\sqrt{1+S^3/J}\right).
\]
For \(\eta=.000100\), the stated ranges and \(J\gg_* A^{.4387725}\) give worst exponent at most
\(.009900+\tfrac12(.028250-.147645)+\tfrac12(3\cdot.147655-.4387725)=-.04770125\).
The original comparator (4), with the previous physical scalar, has zero-power floor, so this is a strict genuine gain for these three signed components. No conclusion for the two-active term, for arbitrary Fourier masks on the earlier parent, or for other spectra/auxiliary leaves.

[Finite CRT/Fourier, true hole/collision and rational exponent checks](check_478_s_full_plain_I1_address_fourier_unit_means.js).
