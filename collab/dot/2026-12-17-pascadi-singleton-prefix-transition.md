# Singleton Kloosterman fractions: a prefix transition bound

Companion to [the balanced dyadic result](2026-12-17-pascadi-singleton-dyadic-transition.md), using [Pascadi, arXiv:2611.34917v1](https://arxiv.org/html/2611.34917v1), with the same singleton \(a=1\), numerator length \(A_{\rm num}=1/2\). This is not the printed Corollary 4.9. It modifies the estimate of one spectral-size factor as well as the handling of the two archimedean phases. Let \(e(t)=e^{2\pi i t}\).

## Statements

For \(X\ge 2\), \(0<|\vartheta|\le K X^2\) with fixed \(K\), and arbitrary complex coefficients supported on the positive integer prefix \(m,n\le X\),
\[
 \left|\sum_{\substack{m,n\le X\\(m,n)=1}}\alpha_m\beta_n e(\vartheta\bar m/n)\right|
 \ll_{K,\epsilon} X^{1-1/40+\epsilon}\|\alpha\|_2\|\beta\|_2.
\]
Separately, on one dyadic block with \(M\ge N\), \(M,N\asymp X\), \(0\le\eta<2/9\) fixed, and \(0<|\vartheta|\le K X^{2+\eta}\), the bound is
\(X^{1-1/16+9\eta/32+\epsilon}\|\alpha\|_2\|\beta\|_2\)
with constants depending on the retained fixed comparisons. This latter statement keeps the specified orientation \(M\ge N\); for \(M<N\) the proof below instead gives the cost \(25\eta/32\) and a strict saving only for \(\eta<2/25\). No factorization of a first-box weight is asserted.

## 1. Logarithmic separation

For real \(\tau\) use a fixed smooth bump \(\rho(s)\) equal to 1 on a compact interval \(I\) and put \(f(s)=\rho(s)e(\tau e^s)\). With \(J=1+|\tau|\), one has \(\|f\|_2\ll 1\), \(\|f'\|_2\ll J\), and
\[
 \int_{\mathbb R} |\widehat f(v)|\,dv
 \le \left(\int_{\mathbb R}\frac{dv}{1+|v/J|^2}\right)^{1/2}
      \left(\int_{\mathbb R}(1+|v/J|^2)|\widehat f(v)|^2\,dv\right)^{1/2}
 \ll \sqrt J .
\]
Thus \(e(\tau z)=\int \widehat f(v) z^{2\pi i v}\,dv\) for \(z>0\) with \(\log z\in I\). If \(z\) is a separated positive product with each factor between fixed positive constants, the Fourier factors are separated and of modulus 1.

Set \(R_0=1+|\vartheta|/(MN)\) for the current dyadic block, before reductions. For the real factor of (3.13), first split the sign of \(d\), and use the absolute values of the five factored ratios in the balanced note, \(|d|/(2D),g/(2G),N/n_1,N/n_2,L/\ell_2\). They lie between \(1/2\) and 1 on their actual dyadic blocks. The parameter is \(\tau=-4\vartheta DG\,\operatorname{sgn}(d)/(N^2L)=O(R_0)\). At a Fourier parameter \(v\), the \(\beta_{n_1}\overline\beta_{n_2}\) factors are \(\beta^{(+)}_{n_1}\overline{\beta^{(-)}_{n_2}}\) with
\(\beta^{(\pm)}_n=\beta_n(N/n)^{\pm 2\pi i v}\). Both have the same \(\ell^2\) norm and the same magnitude pointwise. The other three factors go into \(\gamma_{\ell_1,\ell_2,d,g}\) in (3.19); they preserve its magnitude and the support \(e\mid dg\) with \(e\in\mathcal E\). The bounds from Proposition 3.4 through the switched Cauchy–Schwarz and spectral stage use the \(\beta\)'s only through their pointwise absolute values after those coefficients are put outside the inner modulus (see (3.22) and the beginning of Proposition 3.5). Hence this two-sequence notation costs nothing extra. Neither these factors nor the factor in \(\gamma\) are differentiated in the spectral smooth weights. All mode bounds are uniform in \(v\). The archimedean separation therefore costs \(R_0^{1/2}\) for the estimate of \(|\mathscr S_2|\) at (3.38), and only \(R_0^{1/4}\) for the final bilinear sum. It replaces, rather than supplements, the error (3.16).

For \(M<N\), the external reciprocity
\[
 e(\vartheta\bar m/n)=e(-\vartheta\bar n/m)e(\vartheta/(mn))
\]
costs another \(R_0^{1/2}\) directly on the bilinear sum, by the same log separation using \((M/m)(N/n)\). This step freezes a single \(v\) before the theorem is used, and the coefficients on each side remain independent.

## 2. Keeping the actual Bessel-size factor

In the proof of Proposition 4.6 use its notation \(R,S,H,C,M_1,X_0,G,D,D_0,G_0,G_1,G_2\). The variable named \(X\) within Corollary 4.5 below is an internal exceptional-spectrum parameter, written \(X_{\rm sp}\) here. Write \(\lambda\) for the upper eigenvalue-gap exponent (unconditionally \(0\le\lambda\le 7/64\)), and \(J_{\rm gcd}\) for the dyadic \(K\) of Proposition 4.6. Introduce
\[
 T=\frac{M_1H}{RS^2 C^2},\quad
 p=\frac{D_0J_{\rm gcd}M_1}{R^2S^2},\quad
 P_0=\frac{|\vartheta|}{(GD)^3 L^5},\quad
 Y_0=\frac{N^2}{(GD)^6L^8}.
\]
The substitution preceding (4.7) gives
\(T\ll(MN)^\epsilon|\vartheta|GD/(N^2L)\) for the singleton. It no longer needs to imply \(T=O((MN)^\epsilon)\). The first parenthesis in Corollary 4.5 is \(\ll(1+\sqrt p)^{1/2}+\sqrt T\); its second parenthesis is \(\ll(MN)^{O(\epsilon)}\) because \(H/(RS)\ll(MN)^\epsilon\), unchanged. Apply the proof of Proposition 4.6 to the two summands separately. All choices of \(X_{\rm sp}\) and the concentration \(W\), in particular \(X_{\rm sp}W\le\|w\|_1\), are independent of deleting or retaining \(T\). They use divisor counts of integers of polynomial height, which persists in the applications here.

* The first summand gives the original last factor \((1+P_0)^{1/4-\lambda}(1+P_0+Y_0)^\lambda\) of Proposition 4.6. It is enough for the purpose here to bound it by \((1+P_0+Y_0)^{1/4}\), as in (4.12).
* In the extra summand first bound \(\sqrt T\) by the bound displayed above, independent of \(H\). Now follow the same replacement \(X_{\rm sp}\to X_0\) and the same monotone enlargement of \(H\) to its dyadic top in the factor \(S\sqrt{RH}(1+y/H)^\lambda\). For the extra summand only, drop the denominator \(\max(1,p)\) in the exceptional factor. The output from this factor is at most
\[
 O\!\left(J_{\rm gcd}^\lambda D_0^{4\lambda}(G^2/G_0)^\lambda(1+Y_0)^\lambda\right).
\]
The coefficient here is bounded by
\(J_{\rm gcd}^{1/4}D_0^{3/4+\lambda}(G^2/G_0)^\lambda\), exactly the coefficient paid in the original proof by (4.8)–(4.9) and the nonpositive powers at its last line. This uses \(D_0,J_{\rm gcd}\gg1\) and \(\lambda\le 1/4\). Do not replace the denominator \(\max(1,p)\) by one containing \(T\); its \(p\) comes from the actual \((q,k)\) eigenvalue-gap input. The extra last factor of Proposition 4.6 is consequently
\[
 \big(|\vartheta|GD/(N^2L)\big)^{1/2}(1+Y_0)^\lambda,
\]
up to the same \((MN)^{O(\epsilon)}\) loss and with all its other prefactors unchanged.

After inserting the latter bound in (3.38), the \(GD\)-dependence, apart from constants independent of \(GD\), is
\((GD)^{5/4}(1+Y_0)^{\lambda/2}\).
This increases with \(GD\), because \(5/4-3\lambda>0\). At \(GD\asymp NL/M\) it gives an extra squared bound
\[
 N^{3/2}L^2 R_0^{1/4}(1+M^6/(N^4L^{14}))^{\lambda/2}
\]
before the \(R_0^{1/2}\) internal arch cost and the ordinary coefficient norms. Taking square roots, the additional bilinear bound before the internal arch cost is
\[
 N^{3/4} L R_0^{1/8}(1+M^6/(N^4 L^{14}))^{\lambda/4}.
 \tag{1}
\]
For this derivation \(M\ge N\) and \((n,\vartheta)=1\) were as in the source. The gcd split \(s=(n,\vartheta)\) preserves \(R_0\) exactly and reduces \(N,\lvert\vartheta\rvert\). All terms of the original squared (4.11) plus (4.12) are nondecreasing in these parameters, and \(N^{3/4}(1+M^6/(N^4 L^{14}))^{\lambda/4}\) is nondecreasing in \(N\) since \(3/4-\lambda>0\). Thus the same estimates hold after the divisor-level sum in \(s\) at fixed \(L\). On each nonempty high-product dyadic branch below, even if \(N/s\) is small, the unchanged larger length \(M\) is a fixed power of \(X\), so all heights are polynomial in the reduced \(MN\) and the amplifier condition (3.2) still follows from \(L\gg X^c\) for a fixed \(c>0\).

## 3. Prefix optimization

Divide the prefix into dyadic blocks \(M,N\le X\) using zero extension at the endpoints. Let \(\delta=1/20\). For \(MN<X^{2-\delta}\) the trivial Cauchy–Schwarz bound is \(X^{1-\delta/2}\) times the norms. Otherwise \(R_0\ll_K X^\delta\). Use a common \(L=\min(X^{1/6},X^{1/4}|\vartheta|^{-1/16})\) and maximize the ordinary (4.11) with replacement (4.12) at \(M,N\le X\). Without the real phase costs it is \(O_K(X^{1-1/16+\epsilon})\) times the norms as in the balanced note.

For (1), if \(|\vartheta|/(MN)\le 1\), then \(R_0\le 2\); the extra term is bounded by the ordinary last term, since \(\lambda/4\le 1/16\). Otherwise \(|\vartheta|\ge X^{2-\delta}\), whence \(L\le X^{1/8+\delta/16}\), \(L\gg_K X^{1/8}\). Maximize (1) at \(M,N\le X\) by monotonicity while keeping \(R_0^{1/8}\) outside. Dividing by \(X\), its exponent is at most
\[
 -\frac18 +\frac{3\delta}{16}+\frac{7}{1024}
 < -\frac1{16}.
\]
The first term uses \(N^{3/4}L/X\), the \(\delta\) factors come from \(L\) and \(R_0^{1/8}\), and the \(7/1024\) comes from the factor \(1+X^2/L^{14}\ll_K X^{1/4}\) to power at most \(7/256\). The internal arch factor and the possible external swap together cost \(R_0^{3/4}\). The high-product blocks thus save \(X^{-1/16+3\delta/4}=X^{-1/40}\), just as the low-product blocks save \(X^{-\delta/2}\). The number of dyadic blocks is logarithmic squared; it is absorbed in \(X^\epsilon\).

## 4. Ordered balanced super-transition

For \(M\ge N\), \(M,N\asymp X\), \(|\vartheta|\le K X^{2+\eta}\), use the same \(L\), now \(L\gg_K X^{1/8-\eta/16}\). The ordinary normalized bound is \(X^{-1/16+\eta/32+\epsilon}\); the only arch factor is \(R_0^{1/4}\ll_K X^{\eta/4}\). For \(|\vartheta|/(MN)>1\) use \(L\ll X^{1/8}\) in the numerator of (1), and \(L\gg_K X^{1/8-\eta/16}\) in its last parenthesis. Including \(R_0^{1/8+1/4}\) gives a normalized exponent at most
\[
 -\frac18+\left(\frac14+\frac{7\eta}{8}\right)\frac{7}{256}+\frac{3\eta}{8},
\]
which is strictly less than \(-1/16+9\eta/32\) throughout \(0\le\eta\le2/9\). When \(|\vartheta|/(MN)\le1\) the extra is absorbed as before. If \(M<N\), swap using the extra \(R_0^{1/2}\), changing \(9\eta/32\) to \(25\eta/32\). The condition \(\eta<2/9\) in the ordered assertion is a strict-saving condition. No Selberg or GRH hypothesis is added to this singleton result.

[Exact exponent and coefficient checks](check_pascadi_singleton_prefix_transition.py).
