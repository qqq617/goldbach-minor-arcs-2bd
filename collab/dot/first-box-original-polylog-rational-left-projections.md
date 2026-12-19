# Original Box 56: fixed-polylog rational left Fourier projections

**Scope.** An independent extension of the original linear Fourier projections on the actual \(YT/XZ\) comparison (and, separately, on the \(ZT\) column in the old \(XY/ ZT\) shape). For each actual left product use the same genuine compact cap and the same previously proved Fourier radius, now about **all reduced numerators** at each denominator \(d\le L^{K_0}\), \(L=\log(2A)\), with \(K_0\) fixed. The full groups, not individual numerator arcs, can be removed from the original complete centered comparison. The complementary jointly high, high-denominator comparison remains open. We use the written analytic inputs stated below, including the written \(\#573(1)\) for the two \(YT/XZ\) smooth arms, not a formal verification of those inputs.

## 1. Shifted Fourier projectors and their model

Let \(v\sim B\) be the actual selected left product. Use the actual cyclic length \(P_B\asymp B\) and positive compact physical reconstruction of the original low-Fourier proof. Use \(\widehat f(\xi)=P_B^{-1}\sum_v f(v)e(-\xi v/P_B)\), \(e(x)=\exp(2\pi i x)\), with periodic \(\xi\). Let \(J_B\) be the genuine additive index cutoff: \(A^{.485000}\) for \(YT\), \(A^{.381000}\) for \(XZ\), and \(A^{.511000}\) for the separate \(ZT\) case. For \(a\bmod d\) reduced, use a bounded smooth frequency multiplier centered at \(aP_B/d\bmod P_B\), equal to one on \(|\xi-aP_B/d|\le J_B/2\), and zero for distances \(>J_B\) on the circle. Use the same multiplier profile for every \(a,d\). Distinct rational centers have separation \(\ge P_B L^{-2K_0}\) on this circle, much larger than \(J_B\). Include \(d=1,a=0\), enclosing the entire tiny-frequency block as in the original estimate.

Write \(f=f_{\rm true}\), with exact original independent real prime profiles after the already accounted linear boundary approximation. Let \(W_B\) be the smooth part of the original complete factor-by-factor Haar centering: in log variables expand each true prime measure as its smooth density plus exact residual, and sum the terms with at least one smooth factor, then push forward with the actual \(1/v\) Jacobian and sample. Its seminorms have fixed log-power envelopes on the actual support. This is the *same* smooth \(W_B\) for every rational center and includes the original prime/profile weights, not simply a replacement by the product of asymptotic main terms.

All genuine primes in \(v\) exceed \(L^{K_0}\), so \((v,d)=1\) on the original sequence. On these units the exact finite Fourier expansion is
\[
 e_d(-a v)=\sum_{\chi\bmod d} g_\chi(a)\chi(v),\qquad
 g_\chi(a)=\frac{1}{\varphi(d)}\sum_{u\bmod d}^{*}
                         e_d(-a u)\overline{\chi(u)} .
\]
Every \(|g_\chi(a)|\le1\); the principal coefficient is \(\mu(d)/\varphi(d)\). With \(\xi=aP_B/d+\delta\) in the chosen lift, the shifted test is therefore the bounded sum of the genuine twisted product tests at the original real \(\delta\). The principal twist sees exactly the original coefficient \(f\); its remainder \(f-W_B\) is estimated by the original joint low-Fourier argument, which also holds on a single unit-spaced shifted grid in \(\delta\). For nonprincipal \(\chi\), it suffices to bound the normalized projected \(\ell^2\) norm by any power of \(L^{-1}\), with no smooth model. Section 2 supplies that bound. The logarithmic number of characters and rational centers is harmless at arbitrary log precision.

For an arc at \(a/d\), the model for the physical coefficient is \( (\mu(d)/\varphi(d)) W_B(v)e_d(a v)\) with the displayed Fourier convention. At \(|\xi-aP_B/d|\ge J_B/2\) its sampled Fourier transform has arbitrary power decay by ordinary smooth Poisson with the actual fractional shift and the fixed compact support inside the physical cycle. Thus inserting the arc multiplier on the model changes it only by a power-small normalized \(\ell^2\) error. The original reconstruction cap may multiply both sequences; it changes neither their estimates nor the smooth shape. Summing **all** reduced numerators at fixed \(d\), if \(\mathcal P_d\) denotes that whole multiplier, gives the exact representation
\[
     \mathcal P_d f(v)
       =\frac{\mu(d)}{\varphi(d)} W_B(v)c_d(v)+E_d(v),
       \qquad \|E_d\|_{2,\mathrm{normalized}}\ll_{K,K_0}L^{-K}.
                                                               \tag{1}
\]
The equality defines the residual with the actual compact reconstruction. It is not a global model of the prime coefficient or a claim that each individual chirped model can be removed in a bilinear crossing.

## 2. Twisted low-height energy

For a chosen nonprincipal character use its primitive inducing character \(\chi_*\) modulo \(q_\chi\mid d\); they agree on all genuine prime labels. In the *norm calculation* replace each true twisted prime factor by its von Mangoldt version with \(\chi_*\). Proper prime powers, and the original missing primes dividing \(A\) or \(d\), have the same normalized physical \(\ell^2\) cost \(O(P_{\min}^{-1/4}L^{C})\) as in the untwisted proof: a changed factor has \(O(\sqrt{P_i}L^C)\) labels and an actual product of at most three prime powers has at most a fixed log-power multiplicity. No nonunit prime at \(d\) occurs in the genuine sequence. Thus this replacement is made before bounding the projected norm, not used as a false uniform error for every height.

In the Mellin explicit formula for each twisted factor shift to real part \(-3/2\), as in the true untwisted argument. For a nonprincipal primitive \(\chi_*\) there is no pole main. There can be a trivial zero at \(0\) (even) or \(-1\) (odd); keep this term separately. Its normalized contribution is
\[
             O_D\!\left(P_i^{-1}L^{C_D}(1+|\tau|)^{-D}\right).
\]
This follows by the Mellin transform at the fixed trivial-zero height and remains sufficient if either contribution is absent. The vertical-line remainder is \(O(P_i^{-5/2}L^{C_D})\): the functional equation and the absolutely convergent logarithmic derivative to the right bound the logarithmic derivative on that line by \(O(\log(q_\chi(2+|s|)))\). No imprimitive Euler zeros are introduced because the analytic expression uses the primitive character. In the normalized squared product integral, any use of the trivial term is \(O(P_{\min}^{-2}L^{C_D})\), **not** multiplied by \(J\), by its rapidly decaying height envelope and the other log-bounded true or auxiliary factor transforms.

For the nontrivial zeros use the same signed height \(\tau\) and the same \(\chi_*\) in each independent genuine factor. If \(P_i\) are the factor scales, \(\prod P_i=B\), the common zero shape is \((1+|\gamma-2\pi\tau|)^{-D}\). The weighted geometric-mean inequality with \(\log P_i/\log B\), followed by the one local zero-count bound, gives the very same single-density energy as in the original unconditional joint proof:
\[
 \int_{|\tau|\le C J}\Big|\,B^{-1}\prod_i\widehat\mu_{i,\chi_*}(\tau)\,\Big|^2d\tau
 \ \ll_D L^{C_D}
 \left(\sum_{|\gamma_{\chi_*}|\le C'J} B^{2\beta_{\chi_*}-2}
       +J^{2-D}+J P_{\min}^{-5}+P_{\min}^{-2}\right) .            \tag{2}
\]
Here \(\mu_{i,\chi_*}\) on the left denotes the twisted von Mangoldt input; the genuine prime insertion was separately paid. This uses one zero density, not a product of densities. Local unit-height counts and total zero counts may carry powers of \(\log(q_\chi(2+|\tau|))\); these are uniformly absorbed. The exact \(n/A,1-n/A\) endcaps remain those of the parent original linear comparison. No angular derivative changes the conservative \(P_{\min}\ge A^{.139380-o(1)}\).

Take \(A^{.020000}\le J\le J_B\), using \(J=A^{.020000}\) for the whole smaller shifted block, including a fractional nearest index. Both \(J P_{\min}^{-5}\) and \(P_{\min}^{-2}\) are power-small through all three endpoints. For \(\beta\in(1/2,.880000]\), apply [Chen–Gupta–Li, Theorem 1.2] at the fixed modulus \(q_\chi\); it is \(C'J\)-smooth since \(q_\chi\le L^{K_0}\). The count is \((q_\chi C'J)^{(30/13)(1-\beta)+o(1)}\). The \(o(1)\) can be fixed safely here, since \(1-\beta\ge .12\) and the lowest actual scale of each selected product gives
\[
     2\log_A B-(30/13)\log_A J_B\ \ge\
                      .00056923\ldots-o(1).
\]
Below \(1/2\) the total zero count is enough. For \(\beta\ge.880000\) use instead [Montgomery (5)] with its separate \((\log(q_\chi C'J))^{13}\) factor and exponent \(2(1-\beta)/\beta\) with primitive family conductor bound \(Q=q_\chi\) and height \(T=C'J\), hence effective product \(Q^2T=q_\chi^2 C'J\). The family bound includes the fixed \(\chi_*\). Uniformly on these heights the coefficient at \(1-\beta\) is now smaller than \(30/13\) by a fixed constant. No uncontrolled power error remains arbitrarily close to one. The standard [Vinogradov–Korobov zero-free region] for \(q_\chi\le L^{K_0}\) yields \(1-\beta\gg L^{-7/10}\) in the indicated heights apart from a possible exceptional real zero. For that single zero use [Siegel's 1935 lower bound] \(L(1,\chi_*)\gg_\epsilon q_\chi^{-\epsilon}\) for the primitive real character. In the exceptional range \(1-\beta\ll1/\log(2q_\chi)\), splitting the derivative Dirichlet series at \(q_\chi\) and summing the tail by parts using the primitive complete-period bound \(O(q_\chi)\) gives \(\sup_{s\in[\beta,1]}|L'(s,\chi_*)|\ll\log^2(2q_\chi)\). The mean-value theorem and a smaller Siegel exponent therefore give \(1-\beta\gg_{\epsilon}q_\chi^{-\epsilon}\), with \(\epsilon\) fixed so that \(K_0\epsilon<1/2\). Thus the near-one sum in (2), binned at width \(1/\log B\), decays faster than every logarithmic power. Constants here can be ineffective; no uniform conclusion for growing-power denominators is asserted. Smaller heights incur no separate endpoint problem because the enclosing height bound covers their zeros.

Finally the smooth log test at shifted index \(\delta\) has effective Mellin cutoff \(O(J)\), exactly as in the unshifted proof, including the one block \(|\delta|\le A^{.020000}\). Normalized log-to-physical Plancherel and Bessel apply to the frequencies \(\delta=\xi-aP_B/d\) because their pairwise differences are integers and hence the shifted grid is orthogonal on the same cycle. Smooth density aliases are down by arbitrary power as before. Integrating the original separated compact modes keeps only fixed log losses. This proves the claimed nonprincipal error norm, and the same shifted-grid argument applies to the ordinary principal residual. This scope uses the written theorem only for the stated fixed polylogarithmic moduli and a fixed real-part range away from one.

## 3. Paying the exact whole groups with the original center

Use the actual identity
\[
        c_d(v)=\sum_{\substack{f\mid d\\f\mid v}} f\,\mu(d/f).
                                                               \tag{3}
\]
Thus the whole model in (1) is a finite **divisor** combination of original-type smooth columns at \(v=f x\), with \(f\le L^{K_0}\). This step is after summing every reduced numerator and before moving any masks through the original centered operator. It handles \(d\mid c\), \(d\nmid c\), and \(d\)'s sharing arbitrary factors with \(A\) jointly without invoking an independent residue mean for a single chirp.

In the actual \(D_c(vb)\) comparison, \((c,A)=1\). If \((f,c)>1\), every hit and its full \(\varphi(c)\) center vanish identically on \(v=f x\). Otherwise the exact unit test is \((xb,c)=1\), the hit is \(xb\equiv A\bar f\pmod c\), and the numerator \(A\bar f\) is unit at the whole \(c\), irrespective of any \((A,f)\). The full unit center is unchanged; its zero Poisson term is exactly the smooth hit mean \(1/c\). The \(YT/XZ\) one-smooth estimates rerun at true width \(B/f\) and nonzero aperture at most \(Hf\). The written \(\#573(1)\) volume, samples and strict exponents are unchanged up to fixed log powers: the other column still consists of its actual independent factor products, and in its shorter sample factor multiplication by \(A\bar f\) preserves injectivity modulo each admissible \(c\). If both columns have such models, retain \((fe,c)=1\), use widths \(N/f,M/e\), numerator \(A\overline{fe}\), and the same two-dimensional completion. Both exact finite zero axes still cancel against the full unit center; all digit exponents change by at most fixed log powers. These reruns do not depend on the unit-\(A\) physical frequencies of the artificial models. In the separate \(XY/ ZT\) case only the selected \(ZT\) column is used, and its elementary \(M/c\) smooth progression gap survives \(f\le L^{K_0}\).

All terms involving \(E_d\) are paid by the log-critical Schur/physical marginal bounds of the actual cited parent, with its genuine nonzero endpoint cap kept. Projection over the disjoint arcs and subsequent compact reconstruction preserve a log-bounded physical \(\ell^2\) norm for either opposite input. Thus in the two-column case, writing \(f=f_L+f_H,\ g=g_L+g_H\), where \(L\) denotes the sum of the stated projectors, use the literal identity
\[
  T(f,g)-T(f_H,g_H)=T(f_L,g)+T(f,g_L)-T(f_L,g_L).
\]
The first two model crossings use the genuine opposite coefficient, and the last uses the actual both-smooth rerun; any residual error is paid before losing the original support. For the one-column \(ZT\) version only its corresponding first crossing is needed. A different positive Gram or previously projected signed high-rational covariance is not being estimated here. Resonance between two individual shifted smooth waves is not declared zero: the full numerator sum (3) is essential to this proof.

[Original \(YT/XZ\) smooth and Schur comparison]: first-box-original-YT-XZ-two-high-comparison.md
[Original unconditional joint low-Fourier comparison]: first-box-original-m-unconditional-joint-zero-density.md
[Chen–Gupta–Li, Theorem 1.2]: https://arxiv.org/html/2507.08296v2
[Montgomery (5)]: https://www.mathnet.ru/eng/mat564
[Vinogradov–Korobov zero-free region]: https://arxiv.org/html/2507.08296v2
[Siegel's 1935 lower bound]: https://www.impan.pl/pl/wydawnictwa/czasopisma-i-serie-wydawnicze/acta-arithmetica/all/pl/wydawnictwa/czasopisma-i-serie-wydawnicze/acta-arithmetica/all/1/1/93175/uber-die-classenzahl-quadratischer-zahlkorper

[Finite checker](check-first-box-original-polylog-rational-left-projections.py) verifies 3,660 Ramanujan folds, 165,000 exact full-hit/center simultaneous dilations and the three exact containing spectral cutoffs. It does not certify the analytic density or moment inputs.
