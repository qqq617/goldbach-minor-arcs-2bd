# #478 uncut same-cusp return: strict tiny right Hankel dyads

This annex concerns only the exact nonzero-\(\xi\) spectral term of the [uncut original-D-unit primitive divisor-one holomorphic return](478-relative-rotated-uncut-same-cusp-return.md), with the original two tight positive regenerated dyads and actual \(k,h\) measures. Its selectors are the real **new** right Hankel scale \(z=gL/(dM)\asymp z_0>0\), and the genuine pre-join \(g,d\) labels of that uncut identity. They do not define a restriction on the original finite-C geometry. The exact uncut zero/diagonal cancellation and its independent absolute estimate are unchanged; no diagonal is being assumed small on an arbitrary moved mask.

Assume a whole smooth \(z_0\)-dyad with \(z_0\le A^{-.000300}\). For all even weights the sector
\[
              \frac{\sqrt{gd}}{z_0}\ \ge A^{.004800}
\]
is strict. Separately, for weights \(\kappa\ge4\), and for the weight-two test after subtracting its literal linear Hankel term inside this uncancelled positive-\(z\) spectral integral, the larger sector
\[
              \frac{\sqrt{gd}}{z_0^2}\ \ge A^{.004800}
\]
is strict. At \(gd=1\) the thresholds are respectively \(z_0\le A^{-.004800}\) and \(z_0\le A^{-.002400}\). The linear weight-two contribution is not paid by the second assertion. Its subtracted term is the exact \(\tfrac12 x\) of the right \(J_1(x)\), not a truncation in the initial regenerated Petersson Bessel.

## 1. Small right Hankel symbol in the original uncut test

For \(x=m/W\), the true joint right weight is
\[
 {\cal B}_\kappa(x,z)=
 \int \Psi_0(x,y)J_{\kappa-1}\!\left(4\pi\sqrt{z\,c_0 y}\right)dy,
 \qquad c_0=V_DM/(Q^2T).
\]
Here \(c_0\ll_* A^{.000250}\), and the actual \(\Psi_0\) is in the fixed positive compact \(y\) support, with the true joint \((|k|/K_0,x)\) normalized derivative rate \(A^{.000500}\), uniformly up to the original harmonic cutoff. These are the same real modes in the [uncut large-product comparison](478-relative-rotated-uncut-large-d.md), §3a, not derivatives of the k-unit or signed h detector. On the stated dyad the Bessel argument is \(O_*(A^{-.000025})\), hence at most 1 for sufficiently large \(A\).

By the integer-order Bessel series, for every fixed \(j\) the \(j\)-th normalized \(z/z_0\) derivative of \(J_{\nu}(4\pi\sqrt{zc_0y})\) has a bound
\[
  O_j\!\left(\frac{(1+\nu)^j\,2^{-\nu}}{\nu!}\,(z_0c_0)^{1/2}\right)
\]
for \(\nu=\kappa-1\ge1\), using the equivalent \(j\)-th log derivative on a fixed compact scaled dyad. Indeed term \(\ell\) in the series gains only a factor \(O_j((1+\nu+2\ell)^j)\), while its extra power is at most \(4^{-\ell}\) and its factorial is \(\ell!(\nu+\ell)!\). At \(\nu\ge3\), use instead \((z_0 c_0)^{3/2}\), since the remaining power of the actual small argument is at most 1. At \(\nu=1\) the same cubic bound applies to \(J_1(x)-x/2\) by starting the series at \(\ell=1\). The exact separately retained linear term of the integrated weight is
\[
 2\pi\sqrt{z c_0}\int \Psi_0(x,y)\sqrt y\,dy .
\]
It has the same original signed inputs and a separable \(z\) factor on the selected dyad, but no cancellation is asserted for its coefficient.

Smooth Fourier separation in \((|k|/K_0,x,z/z_0)\) costs \(A^{.000500}\) by scaled Cauchy–Plancherel with derivative radii \((A^{.000500},A^{.000500},1)\). This is multiplied by the displayed Bessel amplitude, not by a second z-derivative loss. The factorial bound is summable against the two conservative \(\kappa\) large-sieve factors and the original harmonic factor \(O(\kappa-1)\); hence the \(.001000\) harmonic tax for a uniform long-right bound is not needed here. The weight-two cubic has only one fixed harmonic. No large-\(z\) Hankel cutoff tax is used on these small dyads.

## 2. Counting, endpoints and comparison

Use exactly the inverse good-Hecke separation and the positive k-period norm of the parent large-product note. At its actual good divisor \(b\), \(L=bv\) with \((b,Q T)=1\), so the true right period \(Q\) is a permutation, with squared mass at most \(O_*(H)\); retain the \(T\)-unit restriction in the positive norm. The right length is at most \(X/b\), \(X=dMz_0/g\). Taking \(b=1\) as an upper bound only after this separation, the right combined norm divided by d is at most
\[
 \sqrt{\frac{H M}{Q}}
 \left(\frac{Q}{M d^2}
       +\frac{z_0}{gd}
       +\frac{z_0 Q}{gd N}
       +\frac{z_0^2 M}{g^2 N}\right)^{1/2}.
\]
The first term is the genuine partial-period endpoint, present even if \(X<Q\); if \(X/b<1\) the relevant dyad can simply be empty. The other factors are the actual same-level length correction, not borrowed from the large \(z\) upper cutoff. This derivation retains both signed k dyads in separate sums, true k units, and the h profile: the separated k coefficient at fixed \(g,d,b\) has exactly \(e_{R'}(-\epsilon k m\overline{P'})\), distinct signed k in its one dyad, and Parseval gives squared mass \(O_*(WG)\) with \(W\gg_*R'\). No additional k count or level factor follows.

The original scalar product with the unpooled \(\sqrt W\sqrt{HM/Q}\), before the explicit real, harmonic, and right-aperture terms, contributes at most \(.0167925+.0004875\) in exponent by the exact original exterior normalization in the parent §3. The k period saves at least \(.013600\); \(W/N\ll A^{.000775}/G\) introduces no left sieve loss. The factors \(Q/M,M/N\ll_* A^{-.147620}\) bound the first and fourth aperture terms even when the middle terms are shorter; their exponent including the remaining fixed costs is at most \(.004555-.073810\). The third term is bounded by the second since \(Q/N\ll1\). The middle terms therefore contribute at most the following relative bounds, respectively:
\[
 A^{.004305+o(1)}\,\frac{z_0}{\sqrt{gd}},\qquad
 A^{.004555+o(1)}\,\frac{z_0^2}{\sqrt{gd}} .
\]
In the first expression \(.004305=.0167925+.0004875-.013600+.000500+.000125\); in the second replace \(.000125\) by \(.000375\). The stated selectors give raw margins \(-.000495\) and \(-.000245\), so one may bound both by \(O(A^{-.000100})\) with aggregate freely small powers below \(.000100\). Divisor-level summation is over the genuine \(gd\mid A\) and good \(b\) labels only. The actual compact C problem, the ordinary uncut \(z\) shell, and the smaller \(gd\) sector outside the displayed inequalities are not estimated here.

[Exact rational budget and right normalization check](check_478_relative_rotated_uncut_tiny_z.js).