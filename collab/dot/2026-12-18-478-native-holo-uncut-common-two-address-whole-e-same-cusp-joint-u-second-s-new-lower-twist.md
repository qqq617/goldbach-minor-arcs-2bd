# #478 second s-root discrete s-new contribution whose compatible twist drops s-conductor

Use the literal nonprincipal conductor-s [second s-root trace](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-root.md), its [natural alias support](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-natural-support.md), and both actual unit indices \(s\nmid \xi\nu\). All original \(X\), detectors, \(k\ne0, (A,k)=1\), the three r options and exact \(a\mid k\) labels remain. After the actual \(\psi^2\) expansion and its fixed even-multiplier trace, write p=s and let \(\omega\) be the corresponding **automorphic** central character. Choose the compatible Dirichlet character \(\eta=\psi\) or \(\bar\psi\) so that \(\omega\eta^2=1\); in the geometric convention with multiplier \(\psi^2(\gamma)\) and conjugate-first spectral column, the automorphy is \(\bar\psi^2\), so \(\eta=\psi\). For the absolute comparison either convention gives unit characters on the same p-unit coefficient sequences.

Take only the actual \(p^2\)-new cusp representations \(\pi\) for which the specified twist \(\pi^\flat=\pi\otimes\eta\) has local conductor exponent \(e'\in\{0,1\}\) at p. This is a spectral restriction **within the fixed second trace**, not a cut on an incoming raw phase. No twist-minimal \(p^2\) spectrum, continuous spectrum, or old lower-p direction in the original trace is included.

## 1. Exact norm transfer despite old directions away from p

Let \(N=p^2H\) be the actual level of the nonprincipal s-root term, \(H=r t_2 I t_1a\), \(p\nmid H\), and \(N'=p^{e'}H\). At all \(\ell\ne p\) the twist is unramified and preserves the local conductor and newvector line. This gives a bijection on the corresponding representation labels at fixed \(\eta\), with inverse twist \(\bar\eta\); at infinity the archimedean \(t\) and holomorphic weight are unchanged. The p-local representations with \(e'=0\) are spherical; those with \(e'=1\) and trivial central character are unramified quadratic twists of Steinberg. The original p-new representation has primitive central conductor exponent one and exact representation conductor exponent two. Its standard local L-factor is 1, as in the [exact s-new marked zero](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-root-principal-and-marked-new-zero.md), so the original local Fourier sequence vanishes on p-multiples at infinity.

Here it is important not to transfer the norm-one status of a full original form blindly through a Dirichlet twist. Normalize primitive vectors \(F_0,G_0\) of \(\pi,\pi^\flat\) initially by their first normalized Fourier coefficient. The p-unit coefficients satisfy \(\mathcal R_{G_0}(n)=\eta(n)\mathcal R_{F_0}(n)\). This is the ordinary newvector twist relation on p-units: locally the twist multiplies the normalized Kirillov value at \(a(n)\) by the determinant character and preserves the newvector line at \(\ell\ne p\); its p-unit Fourier relation can equally be read from the additive twist operator \(\tau(\bar\eta)^{-1}\sum_{b\bmod p}\bar\eta(b)F_0(z+b/p)\), the p-depletion of the twisted primitive vector. See the normalized Whittaker factorization in [Assing–Corbett, Voronoï summation via switching cusps](https://arxiv.org/abs/1904.02025) and the local newvector/conductor formulas in [Saha §§2.1–2.4](https://webspace.maths.qmul.ac.uk/abhishek.saha/research/sup-norm-level-hybrid.pdf#page=6). For Maaß negative indices the finite twist has the same formula with its actual sign-character \(\eta(-1)\); this follows directly from the additive formula (or the reflection parity of the twisted vector). For holomorphic forms there are only positive coefficients.

At the actual old levels all further dilations are by \(d\) prime to p on both sides. For a dilated vector \(F_0|a_d\) the normalized coefficient is \(\sqrt d\,\mathcal R_{F_0}(n/d)\), with zero if nonintegral, in either convention. Thus the linear map
\[
                F_0|a_d \longmapsto \eta(d)\,G_0|a_d
\]
preserves the same p-unit coefficient identity for **every** old linear combination \(F\mapsto G\) in that representation. The target has the same other-prime old dimension; no p old directions are included on either side. Since p is prime to those dilation factors, the target coefficients at \(p^j n\) with \(p\nmid n\) are exactly \(\lambda_{\pi^\flat}(p^j)\mathcal R_G(n)\) on signed Maaß or holomorphic indices.

Write \(\operatorname{vol}N\) for the unnormalized hyperbolic area at the actual level. The norm relation for any such F and G follows by the usual Rankin unfolding with the trivial Eisenstein series at the width-one infinity cusp. In either Fourier normalization,
\[
 \frac{\|F\|_N^2}{\operatorname{vol}N}
   =J(1)\,\operatorname{Res}_{z=1}
                   \sum_{n\ne0}\frac{|\mathcal R_F(n)|^2}{|n|^z}.
 \tag{1}
\]
The constant \(J\) is the same for F and G at the same t/weight: with weight-zero Whittaker coordinates the substitution \(4\pi|n|y=u\) in the unfolded y integral leaves \(|n|^{-z}\) after using \(\mathcal R_F(n)=\sqrt{|n|}\rho_F(n)\); the holomorphic integral similarly has \(y^{k+z-2}e^{-4\pi n y}\) and the normalization \(n^{-(k-1)/2}\). The coefficient of the pole of the normalized infinity Eisenstein series is \(1/\operatorname{vol}N\). These are the standard unnormalized Rankin–Selberg conventions (see e.g. [Harcos–Michel §2.5](https://www.renyi.hu/~gharcos/rankinselberg.pdf#page=15)); no adjoint L-value is replaced by one in (1).

The original Dirichlet series in (1) has only p-unit n. The target has the same magnitudes there and exactly the additional p-factor
\[
             D_p(z)=\sum_{j\ge0}|\lambda_{\pi^\flat}(p^j)|^2 p^{-jz}.
\]
This series is regular at 1 and \(D_p(1)\ll1\) by the unramified Ramanujan bound \(\theta<1/2\) in the spherical case and the unitary Steinberg factor in the other. Thus for arbitrary old F the exact proportional norm factor is
\[
      \|G\|_{N'}^2=
          c_{\pi^\flat}\|F\|_{N}^{2},\qquad
      c_{\pi^\flat}=D_p(1)\frac{\operatorname{vol}N'}{\operatorname{vol}N}
                 \ll p^{-(2-e')}.
\]
The volume ratio is literally \(1/(p(p+1))\) for \(e'=0\) and \(1/p\) for \(e'=1\). By polarization the map divided by \(\sqrt{c_{\pi^\flat}}\) is unitary on the full away-p old representation space; this proves the Fourier-column comparison uniformly in arbitrary old directions instead of multiplying independent newform normalization bounds. The true p-unit restriction on both original indices is needed.

For the right original gauge \(W\), its unitary change of multiplier goes to the p-conjugated character and the outside-level eigenvalues are those of \(\pi\otimes\omega^{-1}\). Indeed the exact Atkin–Lehner Hecke correspondence interchanges the diagonal entries modulo the supported conductor, as verified in the second s-root chart; the resulting eigenvalues for unit ℓ are \(\overline{\omega}(\ell)\lambda_f(\ell)\), which identifies this twist by strong multiplicity one. Consequently twisting these right forms by \(\bar\eta\) lands in the **same** lower representation \(\pi^\flat\) as on the left. It again has the above norm ratio, and unitarily transports the right basis to a lower orthonormal basis (possibly different from the left one). This suffices for the positive coefficient estimates, with the correct outside-level A eigenvalue matching in modulus across both bases. We do not assert a pointwise equality of the original mixed Kloosterman kernel with a lower one, or any cancellation of local Atkin–Lehner epsilon factors. The original Bessel arch and actual real signed modes are left in place. Each column earns a \(\sqrt{c_{\pi^\flat}}\); together with the exterior Gauss mass \(O(\sqrt s)\) this gives the genuine scalar \(S^{-(3/2-e')}\).

## 2. Original second trace with lower trivial-character norms

At fixed \(\psi\), the character factors from the p-unit coefficient matches multiply the real two-column sequences by units and do not change their \(\ell^2\) norms. The lower level has trivial central character. Use Cauchy for holomorphic forms and the \(j=2\) supported-part Maaß proof of [the genuine second Maaß wedge](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-maass-wedge.md), at the coefficient level \(N'\), with both positive norms now at the actual infinity cusp. The weights are still the original \(Z\asymp A^{-x-\Delta/2}\), not evaluated at a lower geometric arch. Orthogonality of lower bases for each fixed \(\psi\) is already accounted for. The final finite \(\psi\) sum uses the original \(O(\sqrt s)\) and does not identify spaces across different \(\psi\).

With \(\kappa,v,x,\Delta\) as in the parent and \(Q'=(3+i+e')\sigma\), the fixed-index regular factor retains the true \((1/2-Q')_+/4\) since \(Q'\) can be below \(1/2\). In the actual lower q-supported \(\nu=bm\) split the fixed-index floor also has the previous factor \(b\); the resulting \(b^{-1/4}\) absorbs at most \(b^\theta\) for exceptional weights exactly as before. The right Hecke length is \(V^2/b\), both signed columns have the same true normalization, and \(Q'\ge\kappa\) on the aperture, up to harmless slack. A sufficient Maaß exponent is
\[
 \frac{7\sigma-1}{2}-(3/2-e')\sigma-\frac{\Delta}2-x+\frac{\theta}2
 +\frac{(1/2-Q')_+}{4}
 +\frac{(2v-Q')_+}{4}
 +2\theta(x+\Delta/2-Y')_+,
 \qquad
 Y'=\frac{Q'-\kappa}{2}+\frac{(Q'-2v)_+}{4}
                              +\frac{(2Q'-1)_+}{4}.
\]
Here the exceptional fixed square has the true lower radius \(\max(1,N'^2/(A b^2))\), right radius \(\max(1,N'b/V^2)\), left radius \(\max(1,N'/K)\). The usual fixed-index, length and small-same-cusp supports are at \(N'\) with trivial character, not at the old nonprincipal level. The monotonic argument in \(\kappa,v,x\) from the Maaß wedge stays valid. The regular/exceptional exponent is a max of affine terms at the displayed worst corners; the checker verifies that the exceptional deficit vanishes there (for the spherical \(I=1\) whole-natural edge, \(x=\Delta=0\) and simply \(Y'\ge0\)). Minor support slack can be taken below the strict final margins.

These give the following actual Maaß ranges on this selected p-new lower-twist subspace, all with \(K\ll_*S^3\). The holomorphic component is paid outright on the whole natural \(\nu\) for both \(e'\), at bounded X, because \(K,V\ll_*N'\) and its direct bound is at most \((7\sigma-1)/2-(3/2-e')\sigma<0\).

| lower local type \(e'\) | \(I\) | lower x | upper \(\nu\) exponent | maximum Maaß numerator (denominator \(128\cdot10^6\)) |
|---|---:|---:|---:|---:|
| spherical 0 | 1 | 0 | whole natural | -10842240 |
| spherical 0 | \(r\) | 0 | whole natural | -7942400 |
| special 1 | 1 | .013000 | whole natural | -156480 |
| special 1 | \(r\) | .050000 | whole natural | -167520 |
| special 1 | 1 | 0 | .310000 | -160960 |
| special 1 | \(r\) | 0 | .421000 | -127840 |

There is no conclusion here for surviving p-unit nonprincipal s-new types with the compatible twist still of conductor \(p^2\), or for the remaining unmarked mixed spectrum in the original s-full arm. In particular the lower-level Haar factor is not a power saving for a twist that does **not** lower the conductor.

[Exact lower-level volume and exponent checks](check_478_uncut_common_two_address_whole_e_same_cusp_joint_u_second_s_new_lower_twist.py).
