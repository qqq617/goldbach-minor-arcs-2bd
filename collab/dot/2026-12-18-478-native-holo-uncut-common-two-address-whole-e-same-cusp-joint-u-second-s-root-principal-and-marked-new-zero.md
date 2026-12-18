# #478 exact second s-root principal comparison and the marked discrete s-new zero

Keep the exact [second s-root trace](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-root.md) and [natural signed second alias support](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-natural-support.md), with \(C\ll_*K\asymp|\xi|\ll_*S^3,\ V\asymp|\nu|\ll_*IGS^2\), the initial clean gates, same detector shifts and original \(k\ne0,\ (A,k)=1,\ X\) dyads, all true r options and all actual \(a\mid k\). Write \(s=p\). Below "principal" means the Hermitian spectral trace with trivial character in the exact s-root expansion, either from \(s\mid\xi\) or from the genuine \(\psi^2=1\) terms with \(s\nmid\xi\). The second statement concerns only the nonprincipal conductor-s **discrete s-new** spectrum with \(s\mid\nu\). It does not replace the still separate nonprincipal continuous analysis.

## 1. Two disjoint routes to the same principal s saving

When \(s\mid\xi\), the exact Gauss expansion contains only \(\psi=1\) with scalar one. The earlier generic left norm can be sharpened on this exact residue. Recall the original complete h-column (after the original nonzero-h projection)
\[
    \mathcal I_C(\xi)=
       \sum_{h\ne0}\widehat{\mathcal W}(hS/C)\,S_C(\xi,h),
           \qquad C=rs.
\]
On one C-period with \(s\mid\xi\), CRT gives \(S_s(0,h\bar r)=c_s(h)\) at s, with no h approximation. Put \(w_h=\widehat{\mathcal W}(hS/C)\) and \(B_u=\sum_{h\equiv u\bmod r,\ h\ne0} w_h c_s(h)\). Precisely, the remaining r column is
\[
     \sum_{x\bmod r}^{*} e_r(\xi\bar s x)
         \sum_{u\bmod r}B_u e_r(u\bar s\bar x).
\]
The \(\xi\bmod r\) classes biject on the s-divisible C-classes, so Parseval in \(\xi\) and the multiplicative bijection \(x\mapsto\bar s\bar x\) give
\[
      \sum_{\substack{\xi\bmod C\\s\mid\xi}}|\mathcal I_C(\xi)|^2
           \ \le\ r^2\sum_{u\bmod r}|B_u|^2 .
\]
For \(s\nmid h\) one has \(c_s(h)=-1\); any fixed signed progression mod r has \(O_*(1)\) total \(|w_h|\) because \(C/S\asymp r\). For \(s\mid h\), write \(h=sm,\ m\ne0\); \(c_s(h)=s-1\) and \(\sum_{m\ne0}|\widehat{\mathcal W}(mS/r)|\ll_*1\) on the full positive and negative Schwartz support. In particular that part of the progression vector has \(\ell^2\) norm \(O_*(s)\), since its \(\ell^1\) norm does. The literal h=0 stays excluded in both parts, rather than being inserted as a new ramified ramanujan term. Thus the period square norm is \(O_*(S^4)\).

The genuine shorter or longer signed \(\xi\) window has at most \(O(1+K/C)\) copies of each complete period residue. Its squared norm is therefore \(O_*((1+K/C)S^4)\) without a fractional period count. On the current aperture \(C\ll_*K\) this is \(O_*(S^2K)\), saving \(\sqrt s\) in its norm compared with the parent. This also covers the shorter-than-period seam with the permitted subpower loss. A fixed inverse-Hecke divisor \(a_0\mid(A,\xi)\) merely injects a restricted original sequence into its shorter column; there is no mask moved to an independently transformed h sum.

If \(s\nmid\xi\) but \(\psi^2=1\), do not apply that Parseval restriction. There are at most two such \(\psi\) modulo the odd prime s, namely principal and quadratic. The literal coefficients from the Gauss expansion have total absolute size \(O(s^{-1/2})\), using \(\tau_s(1,u)=-1\) at s-unit u and the primitive quadratic \(\sqrt s\)-bound, divided by \(\varphi(s)\). Any remaining \(\bar\psi\) factors just multiply the actual coefficient sequences. These two disjoint principal families thus have the same \(S^{-1/2}\) advantage relative to the principal unweighted comparison, in one case from the sampled left norm and in the other from the total exterior character mass.

## 2. Exact principal bands at the true level and all spectra

Use the same \(j=2\) spectral bounds as in the [Maaß wedge](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-maass-wedge.md), with actual lower log-level bound here \(Q_*=(5+i)\sigma\) (no old-level comparison) and \(q_0=1\) in the true principal trace. Put \(\kappa=\log_A K,\ v=\log_A V,\ x=-\log_A\min(1,X)\), \(\Delta=(5+i)\sigma+g-\kappa-v\). The normalized regular exponent is at most
\[
          \frac{6\sigma-1}{2}-\Delta/2-x+\theta/2
              +\frac{(2v-Q_*)_+}4 .
\]
Use the original exceptional residual \(2\theta(x+\Delta/2-Y)_+\) with \(Y=(Q_*-\kappa)/2+(Q_*-2v)_+/4+(2Q_*-1)_+/4\). The right supported-part \(b\)-exponents \(b^{-1/4}\) and at most \(b^\theta\) are as in the parent; the true lower coefficient lengths have not been enlarged. If \(s\mid\nu\) then actual \(b\gg S\), so even ignoring the additional right length shortening, those factors supply the extra \(-9\sigma/64\) on both regular and exceptional estimates. In the s-unit case simply omit the b saving. The monotone corner reductions of the parent apply. On every listed edge the residual deficit is zero already with the affine lower bound \(Y\ge (Q_*-\kappa)/2+(2Q_*-1)/4\); the exact checker verifies this before any max-of-affine corner step. The H/continuous spectra on this principal comparison use direct length norms and their genuine unramified fixed eigenvalues, with corresponding upper exponent at most \((6\sigma-1)/2-\Delta/2-x\) without any additional Z gain. This is strict on the entire natural support, in either sign for the continuous trace. These continuous statements use the original direct principal spectrum, not an Eisenstein old/new decomposition.

The resulting principal **all-spectrum** bounds, with actual \(K\ll_*S^3\) (no newly selected first-frequency cutoff), are:
    
| exact principal comparison | I | original x condition | right aperture | worst Maaß exponent |
|---|---:|---:|---:|---:|
| any allowed \(\nu\) | 1 | \(x\ge0\) | whole natural | \(-.0023475\) |
| any allowed \(\nu\) | \(r\) | \(x\ge .013000\) | whole natural | \(-.0012225\) |
| any allowed \(\nu\) | \(r\) | \(x\ge0\) | \(v\le .458000\) | \(-.0009125\) |
| \(s\mid\nu\ne0\) | \(r\) | \(x\ge0\) | whole natural | \(-.008986484375\) |

For the marked \(I=1\) row the already stronger strict \(-.023111484375\) margin also follows using \(b\gg S\). The union of these rows does not assert the unmarked principal Maaß \(I=r,\ v>.458\) at near-transition X.

## 3. Nonprincipal, discrete exact s-new and marked ν: zero at the right cusp

Now take the nonprincipal \(\psi^2\) with primitive conductor \(s\), and the original \(s\nmid\xi\) branch. The full s-old subspace for this character is the span of the two lifts from \(N_-=N/s\), including all lower old directions elsewhere. By the literal matrices \(W=W_0a_s,\ a_sW=\gamma W_0\) of [the s-old unit proof](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-old-units.md) with \(\gamma\) multiplier one, the unitary Atkin–Lehner W maps that old space to the corresponding old space for the conjugated character, interchanging the lift labels. It therefore maps the orthogonal complement (exact \(s^2\)-new at s) to the orthogonal complement. This proves that the original right-cusp form \(f|W\) has the same exact local conductor exponent 2 at s, not merely an index at most 2. Old directions away from s do not affect this assertion.

Such a conductor-two generic local representation with primitive central character exponent one has standard local L-factor one. For a principal series, the conductor exponents must sum to 2, and \((2,0)\) or \((0,2)\) would give central conductor 2, so both chars are ramified of conductor one. For a special representation it is a Steinberg twist by a nontrivial ramified local character, with trivial standard local L-factor; for a supercuspidal the factor is one as well. These are the ordinary local conductor and L-factor formulas, e.g. the classification and newvector L-factor conventions of [Saha §§2.1–2.4](https://webspace.maths.qmul.ac.uk/abhishek.saha/research/sup-norm-level-hybrid.pdf#page=6). Consequently the actual normalized \(U_s\) eigenvalue of \(f|W\) is zero. The normalized signed Fourier coefficient relation of the [s-old marked calculation](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-old-marked-nu.md) then gives \(\mathcal R_{f|W}(s n)=0\) for every nonzero signed n, also with other ramified prime factors. This removes the entire **discrete** nonprincipal s-new \(s\mid\nu\) sector exactly, with no estimate on unit ν or on the distinct nonprincipal continuous s-new sector. Together with the independent s-old result it accounts for the nonprincipal discrete s-marked ν contribution; no new spectral conditions are imposed on the original incoming raw source.

[Exact period and exponent check](check_478_uncut_common_two_address_whole_e_same_cusp_joint_u_second_s_root_principal_and_marked_new_zero.py).
