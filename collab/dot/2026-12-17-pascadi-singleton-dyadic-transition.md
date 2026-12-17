# A transition bound for singleton bilinear Kloosterman fractions

This is a localized modification of the proof, not a quotation of the printed corollary. Reference: Alexandru Pascadi, [Sums of Kloosterman fractions and applications, arXiv:2611.34917v1](https://arxiv.org/html/2611.34917v1), §§3–4. In all references to the paper, its numerator length is \(A_{\rm num}=1/2\) with the singleton \(a=1\), \(\nu_1=1\). Below \(L\) is the amplifier length of that paper, not an aperture or scale from the first-box project.

## Claim

Write \(e(t)=e^{2\pi i t}\), and use \(\bar m\) for the inverse of \(m\bmod n\) inside the phase. Let the two positive dyadic lengths \(M,N\) both be comparable to \(X\ge 2\), with fixed comparison constants, and let \(0<|\vartheta|\le K MN\) for a fixed \(K\). For arbitrary complex coefficients on the two dyadic blocks,
\[
 \left|\sum_{\substack{m\sim M,\ n\sim N\\ (m,n)=1}}
     \alpha_m\beta_n e(\vartheta\bar m/n)\right|
 \ll_{K,\epsilon} X^{1+\epsilon}\|\alpha\|_2\|\beta\|_2
       \left(X^{-1/12}+|\vartheta|^{1/32}X^{-1/8}\right).
\]
Constants also depend on the fixed comparison of \(M,N\) with \(X\). At \(|\vartheta|\asymp X^2\) this has saving \(X^{-1/16+\epsilon}\) relative to \(X\|\alpha\|_2\|\beta\|_2\). It is a genuine dyadic assertion. It does not delete the extra term in [printed Corollary 4.9](https://arxiv.org/html/2611.34917v1#Thmcorollary4.9) uniformly over arbitrary prefixes \(m,n\le X\).

## Auxiliary separation inside the existing argument

First assume \(M\ge N\) and \(\beta_n\) vanishes off \((n,\vartheta)=1\), as in §3. Carry out Proposition 3.2 of the paper unchanged, including the initial Cauchy–Schwarz and its diagonal terms; keep the treatment of the highly squareful part in Proposition 3.8. In Proposition 3.3, define \(d=(u_1\ell_1-g_2u_2\ell_2)/m\ne 0\), \(n_1=gu_1\) and \(n_2=gg_2u_2\). On each dyadic block \(g\sim G\), \(|d|\sim D\) one has \(GD\ll NL/M\). The exact reciprocity identity (3.13) includes the real phase factor
\[
 e\left(-\frac{\vartheta d}{gg_2u_1u_2\ell_2}\right)
 =e\left(-\frac{\vartheta d g}{n_1 n_2\ell_2}\right).
\]
In (3.15)–(3.16) the paper replaces this factor by 1 and estimates the difference. Instead insert its absolutely convergent, separated Taylor series. Precisely, put
\[
 \tau=-4\vartheta DG/(N^2 L),\qquad
 X_1=\frac{d}{2D},\quad X_2=\frac g{2G},\quad
 X_3=\frac{N}{n_1},\quad X_4=\frac N{n_2},\quad X_5=\frac L{\ell_2}.
\]
All \(X_i\) have absolute value at most 1, and \(|\tau|\ll K\). Thus the factor is
\[
 \sum_{j\ge0}\frac{(2\pi i\tau)^j}{j!}
        X_1^j X_2^j X_3^j X_4^j X_5^j .
\]
For degree \(j\) replace \(\beta_n\) by \((N/n)^j\beta_n\) in the corresponding \(\mathscr S_3\) on this block. The same change works in the conjugate coefficient because \((N/n)^j\) is real. The remaining factor is
\(b_j(\ell_1,\ell_2,d,g)=(d/(2D))^j(g/(2G))^j(L/\ell_2)^j\).
It is constant in the integrations of the separation in Proposition 3.4, so in (3.19) simply replace \(\gamma\) by \(b_j\gamma\). These modifications are made inside the switched sum, not in the initial bilinear expression or on the other branches.

Here is the support check for the use of Propositions 3.4–3.8. The scalar tail in the Fourier separation of \(\Phi\) in (3.20) is uniform in \(j\), using \(|b_j|\le 1\). The Cauchy–Schwarz operations separating the \(gg_2\)-congruence in Proposition 3.5 keep \(b_j\) inside the \((\ell_1,\ell_2,d,g)\) sum. After expansion its only occurrence is as a factor of \(\gamma\) or \(\overline\gamma\) in the two slots in (3.24)–(3.27). Before taking absolute values in those slots, the support of (3.19) is used: \(d_0\delta g\) has a divisor \(e\in\mathcal E\), and \(|d_0\delta g/e|<L\). This is what forces coprimality with the four amplifier primes in the switched diagonal and Poisson work. That support is unmodified. At the triangle inequality following that coprimality argument, \(\gamma\) is used only through its modulus bound; \(|b_j\gamma|\le|\gamma|\). The later Poisson in \(u_1\), diagonal estimate, and spectral sum consequently have unchanged ranges, congruences, and majorants. In particular the smooth spectral test in Proposition 4.6 is not differentiated against \(b_j\): it has already been removed by the triangle inequality. This is not a claim about arbitrary alternative support for \(\gamma\).

Sum the modes at the \(|\mathscr S_2|\) stage, before the original outside Cauchy–Schwarz bound is converted to one on \(|\mathscr S_1|\), with scalar cost \(\exp(O(K))\). This affects constants, not powers or the weights on the other branches. Thus in (3.38) the contribution \(\frac{M}{L^2}\frac{|\vartheta|L^2 A_{\rm num}^2}{M}\) coming from (3.16) is absent. No other term in (3.38) or Proposition 3.8 is removed.

## Back to the bilinear bound

The proof of Proposition 4.6 for \(|\vartheta|A_{\rm num}\le MN\) applies equally under \(|\vartheta|A_{\rm num}\le K MN\), with constants depending on \(K\). Indeed, in the proof the only bound using that comparison is \(M_1H/(RS^2C^2)\ll (MN)^\varepsilon|\vartheta|A_{\rm num}GD/(N^2L)\), which is still \(O_K((MN)^\varepsilon)\) since \(GD\ll NL/M\). The explicit \(\vartheta\)-dependence of the fixed spectral index and the concentration bounds is retained. The amplifier condition in (3.2) needs only polynomial height for \(\vartheta\), and all divisor estimates in §§3–4 still have polynomial-height arguments. Consequently the computation in the proof of Theorem 4.7 gives, for \(M\ge N\), (4.11) with replacement (4.12) and no additive \(|\vartheta|A_{\rm num}^2\). In singleton form, writing \(B\) for the bilinear sum, this is
\[
\frac{|B|^2}{\|\alpha\|_2^2\|\beta\|_2^2}
\ll_{K,\epsilon}(MN)^{\epsilon}
\left[
 \frac{M^2}{L}+\frac{M^{3/2}}{\sqrt L}
 +\frac{MN}{L^{3/2}}
 +N^{3/2}L^2\left(1+\frac{|\vartheta|M^3}{N^3L^8}
                   +\frac{M^6}{N^4L^{14}}\right)^{1/8}
\right].
\]
Use this intermediate \(L\)-dependent bound even when the shortened lengths below are no longer comparable.

For the original dyadic lengths comparable to \(X\), take \(L=\min(X^{1/6},X^{1/4}|\vartheta|^{-1/16})\) (rounding by a fixed factor is harmless). For large \(X\) this satisfies (3.2), since it is \(\gg_K X^{1/8}\) and \(\log(2|\vartheta|M)=O_K(\log X)\). Genuine bounded \(X\) is absorbed by the implied constant. To remove \((n,\vartheta)=1\), split \(n\) by \(s=(n,\vartheta)\). Replace \(n=sn'\), \(\vartheta'=\vartheta/s\) with \((n',\vartheta')=1\); \((m,s)=1\) is an additional restriction on \(\alpha_m\). This changes lengths by \(N\mapsto N/s\) and \(\vartheta\mapsto\vartheta/s\); the ratio \(|\vartheta|/(MN)\) stays unchanged, and \(M\ge N/s\). Use the same \(L\), still permissible in (3.2). The displayed upper bound is nondecreasing in both \(N\) and \(|\vartheta|\) with \(M,L\) fixed: for its last term move \(N^{3/2}\) inside the eighth root to obtain the sum of nonnegative increasing \(N\)-powers \(N^{12}\), \(N^9\) and \(N^8\). The divisor split costs \(X^\epsilon\) after redefining \(\epsilon\). If \(M<N\), additive reciprocity swaps \(m,n\); expand the real factor \(e(\vartheta/(mn))\) into its separated Taylor series as in the paper's proof of Theorem 4.7. Its coefficient sum is at most \(\exp(2\pi K)\) and the normalizations \(M/m,N/n\) do not increase either norm.

After dividing the square root by \(X\) and by the original norms, the last term contributes at most a constant times
\[
  L X^{-1/4}
  +|\vartheta|^{1/16}L^{1/2}X^{-1/4}
  +L^{1/8}X^{-1/8}.
\]
Each summand is \(\ll L^{-1/2}\), respectively by \(L\le X^{1/6}\), \(L\le X^{1/4}|\vartheta|^{-1/16}\), and \(L^5\le X\). The first three terms in the squared bound contribute \(\ll L^{-1/2}\) as well. Now \(L^{-1/2}=\max(X^{-1/12},|\vartheta|^{1/32}X^{-1/8})\). This proves the claim.

## First-box interface

For example, the individual phase \(e_{ur}(Aga\,\overline{dp})\) has inverse-fraction orientation with \(m=dp,\ n=ur\). The frozen multiplier can be at transition \(|Aga|\asymp (NS)^2\); this fact alone does not apply the theorem to the desired sum. At fixed \(d,u\), both coefficients are supported on only \(O(S)\) of the \(O(NS)\) scale, so the gain \(X^{-1/16}\) is much smaller than the support-factor loss \(N\). Freeing \(d,u\) would require \emph{independent} \(\ell^2\) coefficients in the two larger product labels \(m,n\), not an arbitrary joint test weight, and a common multiplier. The actual four-prime chart generally retains the coupled numerator \(aq-bp\) and a true left support; they are not removed by the Taylor separation above. There is no first-box, D8, or frozen Goldbach bound asserted here.

[Exact phase identities and rational transition audit](check_pascadi_singleton_dyadic_transition.py).
