# #478 exact second-Poisson Maaß wedge, retaining original first alias and X

Keep the original clean positive \(N_i\) dyads, two signed aliases and detector shifts from the exact [second s-full](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-small-alias.md), [second s-root](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-root.md), and [natural support](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-natural-support.md). Thus \(k\ne0,\ (A,k)=1,\ C\ll_*K\asymp|\xi|\ll_*S^3\), and \(V\asymp|\nu|\ll_* IGS^2\). We do not require \((\nu,k)=1\). All true local arms and their actual signed level options are kept separately. The estimate below concerns only the Maaß part of this exact second trace; the two finite tables become all-spectrum when combined with the published [holomorphic/continuous wedge](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-hc-wedge.md), on the same real dyads. No high-test, first-axis, or positive h-square cutoff is moved into the source.

Use \(\kappa=\log_A K,\ v=\log_A V,\ x=-\log_A\min(1,X)\), \(i=0,1\) for \(I=1,r\), and \(\epsilon=0,1\) in the literal s-full modulus comparison. Let \(\chi_0=1\) only for s-root \(s\nmid\xi\) and zero otherwise. Define
\[
 Q_*=(4+i+\epsilon)\sigma\quad\hbox{in s-full},\qquad
 Q_*=(5+i)\sigma\quad\hbox{in s-root},
 \qquad
 \Delta=(5+i)\sigma+g-\kappa-v.
\]
Here \(A^{Q_*}\) is the lower envelope of the actual spectral level, not a new replacement level. Put \(D_\chi=((7+\chi_0)\sigma-1)/2\), \(\theta=7/64\). The natural support gives \(Z\asymp A^{-x-\Delta/2}\), possibly subpower above 1 at the seam.

## 1. Fourth moment and exceptional factor on actual augmented levels

Apply the exact supported-part proof of [the higher moments](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-higher-moments.md) with \(j=2\), including \(|\nu|=b m\) putting every q-prime power in b, correct signed right Fourier seed at b, original inverse-Hecke divisor \(a_0\mid(A,\xi)\), actual right transformed Hecke character and fixed index \(b A/a_0\). Since \(A\) is a unit at the actual augmented q, \((q,b A/a_0)\le b\) including valuations above q. The fixed square costs \(O_*(b)\) under the actual fixed-index factor; the right weighted square after Hecke multiplication has true length \(O(V^2/b)\), with second moment coefficient norm \(O_*(V/b)\) prior to its \(1/2\)-power in the full fourth-root bound. Explicitly that squared norm is \(O_*((V/b)^2)\), obtained by writing the true joined index \(l=(m_1/d)(m_2/d)\), \(d\mid(m_1,m_2)\), and summing its divisor fibres as in the parent. The Hölder reciprocal powers are \(1/4,1/4,1/2\). The exterior b saving is \(b^{1/4}b^{-1/2}=b^{-1/4}\), with at most \(b^{o(1)}\) cost and subpower count of b as proved there. The length floor of this middle moment is at most its value at \(b=1\): \(1+A^{\chi_0\sigma/2+2v-Q_*}\). The right q-unit signs give the same relation at seed \(b\) or \(-b\); no seed supported on q is declared unramified. Both actual column lengths and the factor \(A^{\theta/2}\) use exactly the parent measure, no new pointwise eigenvalue.

For exceptional Maaß the exact three same-cusp radii at the actual q are, with the parent permitted small slack,
\[
 \max(1,q^2/(q_0 A b^2)),\qquad
 \max(1,q b/V^2),\qquad
 \max(1,q/K).
\]
The middle and last are genuine same-cusp positive tests with no geometry when the radius is active at the actual shortened lengths. The fixed-index one uses \((q,bA/a_0)\le b\) as above. For the even-multiplier case both cusps are singular and \(q_0\mid s\); the same true weight-zero positive test and the fixed-index allowance with \(q_0\) were proved in the higher-moment source. At \(b=1\) the product radius after Hölder has exponent at least
\[
           Y=\frac{Q_*-\kappa}2+
             \frac{(Q_*-2v)_+}4+
             \frac{(2Q_*-\chi_0\sigma-1)_+}4.
\]
Here \(Q_*-\kappa>0\) throughout. Increasing b can decrease the first log-radius by at most \(2\log_A b\), but not the other two. Thus it costs at most \(b^\theta\) on escaping the residual \(Z^{-2|t|}\) weight, strictly absorbed by \(b^{-1/4}\). This estimate applies whether that residual is active or not, since the positive part is 1-Lipschitz. The gain from the true original \(\min(1,X)\) has been kept and not used again to remove the residual. The existing Bessel transform and signed measure bounds apply on the actual normalized \(Z\ll_*1\) chart: same/opposite real kernel, exceptional \(Z^{-2|t|}\), continuous-height zero treated in its own earlier proof. Small fixed slack in radii or smooth truncations can be chosen below the final strict margins.

Thus a sufficient native upper exponent for regular **and** exceptional Maaß is
\[
 \boxed{\quad E=D_\chi-\Delta/2-x+\theta/2+
       \frac{(2v+\chi_0\sigma/2-Q_*)_+}{4}
       +2\theta\,(x+\Delta/2-Y)_+.\quad}
\]
The last term is dropped for the regular spectrum but never presumed zero for arbitrary dyads. All original prime averages, detector terms with their actual reciprocal modulus and signed level Möbius choices are as before; there is no k-average here.

## 2. Monotonicity and verified physical rectangles

At fixed \((\sigma,g,Q_*)\), E is increasing in \(\kappa\): the residual \(x+\Delta/2-Y\) is independent of \(\kappa\), while the main term has slope \(1/2\). It is increasing in v: the regular part has slope at least \(1/2\), and the residual inside the positive part has slope either zero or \(-1/2\), so \(E\) has slope at least \(1/2-\theta>0\). It is decreasing in x since the residual has slope one inside its positive part and \(2\theta<1\). Thus it suffices to check the listed upper \(\kappa,v\) and lower x. To make the \((\sigma,g)\) corner check rigorous, at those edges first replace \((Q_*-2v)_+\) by zero and \((2Q_*-\chi_0\sigma-1)_+\) by its raw affine lower bound inside Y. The checker proves no exceptional deficit even with that smaller radius at every corner, so by affinity the true last term is zero at these edges throughout the box. The remaining expression is a maximum of two affine functions and is checked exactly. The separate holomorphic and continuous wedges hold with ample margin at the same corners and are monotone in the same directions; hence the listed rectangles are actual *all-spectrum* ranges.

At \(K\le A^{.310000}\) take every bounded \(X\) (so \(x\ge0\)). The written exponents use normalized denominator \(128\cdot10^6\).

| Exact second arm | \(I\) | upper \(v\) | numerator of worst Maaß exponent |
|---|---:|---:|---:|
| s-full plain level | 1 | .303000 | -116800 |
| s-full extra s power | 1 | .311000 | -96960 |
| s-root principal | 1 | .311000 | -96960 |
| s-root \(s\nmid\xi\) | 1 | .164000 | -55040 |
| s-full plain level | \(r\) | .414000 | -82720 |
| s-full extra s power | \(r\) | .451000 | -71360 |
| s-root principal | \(r\) | .451000 | -71360 |
| s-root \(s\nmid\xi\) | \(r\) | .311000 | -96960 |

The following separately chosen physical rectangles pay the **whole natural V aperture** of each indicated term. Their v at upper edge is the actual \(g+(2+i)\sigma\), with arbitrarily small tail slack. No such whole-natural rectangle is claimed for \(I=r,\ s\nmid\xi\) in the s-root arm.

| Exact second arm | \(I\) | upper \(\kappa\) | lower \(x\) | worst numerator |
|---|---:|---:|---:|---:|
| s-full plain level | 1 | .325000 | .028000 | -176320 |
| s-full extra s power | 1 | .325000 | .013000 | -64320 |
| s-root principal | 1 | .325000 | .013000 | -64320 |
| s-root \(s\nmid\xi\) | 1 | .310000 | .080000 | -150400 |
| s-full plain level | \(r\) | .325000 | .065000 | -187360 |
| s-full extra s power | \(r\) | .325000 | .029000 | -304320 |
| s-root principal | \(r\) | .325000 | .029000 | -304320 |

Outside the displayed rectangles the sufficient inequality may be tested separately, but no assertion is made on the generic top level, ordinary long first-alias spectrum, or separate clean-source exclusions.

[Exact affine corner verification](check_478_uncut_common_two_address_whole_e_same_cusp_joint_u_second_maass_wedge.py).
