# Adaptive additive-conductor aperture at each genuine dual Gaussian scale

**Scope.** This is a separate refinement inside [the exact whole unfolded coprime projective dual] and [its low additive-conductor comparison]. It is not a bound for a mask on the original signed high table or for the surviving unit-\(v\) covariance. Each \(a=2^j\) below is the **actual paired Gaussian scale in #520**, not a new arithmetic choice or a modulus.

Write \(M=qq'\), \(\Delta=\kappa q'-\kappa'q\ne0\), \(X=M/(CV)\), \(Y=C\), \(z=\Delta/(XY)\), \(B_0=\min(X,Y)\), and \(z_*=\min(1,|z|)\). Keep the same \(CV\) normalization and real common modes. On the closed frame the following disjoint union is strictly small in that sufficient comparison:

* all of the exact complementary-divisor term at actual Gaussian scales \(a\ge A^{.046000}\), with no additive mask and all true \(\Delta\ne0\);
* at each smaller scale, the literal additive conductors
  \[
                 l\le B_0 z_*/(a A^{.003000}).
  \]
  If the cap is below 1 there is no such conductor. The complementary l and determinant ranges are not estimated.

## 1. Large real scales, before any additive selection

The partially transformed \(a\)-pair, with its actual dyadic weight, is \(2\pi a^{-11}\) times the sum of the two exact separable antisymmetric Gaussian pairs displayed in the structural calculation. Each of the normalized Gaussian functions and its \(t^2\)-companion is uniformly bounded on the full real line. Thus (3) of that calculation, **before** the additive \(l\) expansion, costs \(O(a^{-11}\tau(|\Delta|))\) per true pair, with the original \(CV\) scalar still present. The true determinant is nonzero and of polynomial size. Summing powers \(a\ge A^{.046000}\) gives \(O_*(A^{-.506000})\) per pair. This does not assert an absolute bound for an arbitrary l-mask of a large Gaussian scale.

As in the short-conductor comparison, the actual pair count is \(O_*(E^2)\), \(E=I^2H^2\), with true moving p'-digit tests opened only in their positive coefficient comparison. Dividing by the actual \(V\) lift count and the \(c\asymp C\) Parseval factor cancels \(CV\). The exterior factor at the sufficient scale is \(\le C\sqrt N\), with target \(\mathcal B=N^2 I^2 S_o\). The worst bare exponent of \(C\sqrt N E/\mathcal B\) is \(+.240445\). The scale tail is under the square root, so the worst relative exponent is \(-.012555\).

## 2. Adaptive small conductors at smaller scales

At one exact \(a\)-pair, write the additive Ramanujan coefficient after complementary switching as in (1) of the short-conductor proof. For each separable pair the common real integral in those two Riemann sums cancels at the same \(l,z\); their steps are \(l/(Xb),l/(Yb)\), where \(b=a\) or \(a^{-1}\). The actual derivative bound of the normalized half-line Gaussian test is \(O_N(z_*^{-N})\). Hence the l-coefficient, including its scale amplitude, is
\[
       O_N\left(\frac{a^{-11}}l
                \left(\frac{a l}{B_0 z_*}\right)^N\right)
\]
on this cutoff, uniformly even when \(z\) is small. For independent support of the signed pair use the literal Ramanujan harmonic bound
\(\sum_{l\le L}|c_l(\Delta)|/l\le\tau(|\Delta|)(1+\log L)\). Then this exact contribution is \(O_{N,*}(a^{-11} A^{-.003000N})\) per pair. The sum over the remaining scales converges. Taking the fixed order \(N=200\), the overall relative exponent is at most \(.240445-.300000=-.059555\).

This adaptive cutoff corresponds to the actual step of each Gaussian integral, not a fixed \(l\) cutoff transported across scales. For example at \(a=1\) and \(|z|\ge A^{-.012000}\), it includes \(l\le A^{.604000}\) for sufficiently large \(A\), because \(\log_A B_0\ge.619670-o(1)\). This annex is self-contained. To combine it with the independent .563000 cutoff, first separate the actual large-scale whole terms; on the remaining smaller scales the individual conductor envelopes allow a disjoint arithmetic union. No bound for an arbitrary l submask of the large-scale whole-divisor term is implied. These statements leave the signed generic high conductor untouched.

[the exact whole unfolded coprime projective dual]: first-box-original-projective-dual-antisymmetric-conductors.md
[its low additive-conductor comparison]: first-box-original-projective-dual-low-additive-conductor.md
[Corner checker](check-first-box-original-projective-dual-adaptive-gaussian-conductors.py).
