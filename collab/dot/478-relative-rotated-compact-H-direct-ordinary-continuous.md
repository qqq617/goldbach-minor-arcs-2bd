# #478: the full second continuous term in the direct compact bounded-\(\rho\) geometry

**Scope.** This is the continuous contribution of the actual *second* plus Kuznetsov in the direct linear compact-H comparison, with clean \(g=d_{\rm internal}=1\), full nonzero \(\xi\) restoration, original-D-unit source, full original \(h,\lambda\) profile, true long \(L=\lambda Q-\epsilon hT<0,\ |L|\asymp\ell\), and natural \(m'\asymp M'=R'^2P'/W\). It includes every \(m'\) nonunit. The good input \(A\) is prime to \(N=rp t_1t_2\). Use \(Q=rp,T=t_1t_2,R'=rt_1,P'=pt_2,N=QT=R'P'\), all four true primes distinct of scale \(S\), and the same explicit physical caps as the direct comparison:
\[
.147645\le\log_A S\le .147655,\quad
A^{.027200}\le G\le A^{.040000},\quad W\asymp_* (N/G)A^w,\ |w|\le .001000,
\quad \ell\asymp_*S^3 A^e,\ |e|\le .001000,\quad V_D\ll_*S^3 A^{.000275}.
\]
Here \(\ll_*\) allows arbitrarily small divisor powers where stated. On any fixed actual smooth outgoing \(C\asymp C_1\) dyad with \(0<\rho=\sqrt{A\ell/W}/C_1\le C_0\) for fixed \(C_0\), its second continuous contribution is \(O(A^{-.399000})\) relative to the native comparator, for sufficiently small fixed soft powers. This is separate from the second discrete old or all-new parts, and neither restarts nor bounds an earlier spectral projection.

## 1. Same-test continuous measure and good-unit right index

The unchanged source is the full incoming \(R'\)-Voronoi and full re-Petersson in [the one-sided short-j comparison, §1, lines 35–39](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/ae532a59b17395cf08522b3e984fb2f10e396129/collab/dot/478-relative-rotated-compact-H-one-sided-short-j.md#L35-L39). The raw modulus is \(R'C\), \((C,P')=1\), geodesic modulus \(R'C\sqrt{P'}\), cusp pair \(W_{P'}\infty,\infty\), both indices \(m',-AL>0\). There is no diagonal at these distinct level-\(N\) cusps. The original even harmonic conversion is the same single \((\kappa'-1)/(4\pi)\) as in that formula. Including the literal true outgoing \(C\)-dyad in the test, the second exact transform is [Pascadi Prop. E (3.24), (3.27)](https://arxiv.org/html/2404.04239#S3.SS3). Its continuous coefficients are \(n^{it}\varphi_{\mathfrak c\mathfrak a}(n;1/2+it)\) with the common \(dt/\pi\) harmonic factor. Equivalently use \(dt/(4\pi)\) against the matching normalized weight-zero Fourier coefficients (a fixed numerical factor); there is no extra level index, \(n\)-power or real \(t\)-exponential.

In this particular right column \(A|L|\) is an \(N\)-unit: \(L\equiv-\epsilon hT\pmod Q\) with \(0<|h|<\min(r,p)\), and \(L\equiv\lambda Q\pmod T\) with the original \((\lambda,T)=1\). The term \(h=0\) was already absent in the actual source. In particular no artificial opening of the \(\lambda\)-unit gate is needed. The two-column test may remain joint in \(m',L,k\): we use its uniform real transform envelope and then the absolute integer counts, with no new separation or division by the short k count.

## 2. Exact squarefree fixed-\(t\) lift packet

Use [Young, *Explicit calculations with Eisenstein series*, (8.4), (9.4), (10.6)–(10.9)](https://arxiv.org/pdf/1710.03624#page=32). The only primitive inducing pair at squarefree \(N\) with trivial central character is the level-one trivial pair: in a primitive pair of inverse characters both conductors are equal and their product divides \(N\). For \(d\mid N\) write \(E_d(z,t)=E(dz,1/2+it)\), and use \(d\triangle F=dF/(d,F)^2\) on squarefree lifts. The exact \(W_F\) in this mixed cusp acts by \(E_d|W_F=E_{d\triangle F}\), with no extra width. Divide Young's fixed-\(t\) formal Gram by \(4\pi\) so as to use \(dt/(4\pi)\); since \(I_N=[\Gamma_0(1):\Gamma_0(N)]=\prod_{s\mid N}(s+1)\), the resulting matrix is
\[
 I_N \bigotimes_{s\mid N}
               \begin{pmatrix}1&\alpha_s\\\alpha_s&1\end{pmatrix},
       \qquad \alpha_s=\frac{\sqrt{s}(s^{it}+s^{-it})}{s+1}.
\]
This follows from Young's (10.7), (10.8), and common \(W_d\)-invariance, which turns the two lift indices \(d,e\) into \(d\triangle e,1\). Its \(d,1\) inverse Gram entry is
\[
 I_N^{-1}\left(\prod_{s\mid N}(1-\alpha_s^2)^{-1}\right)
                           \prod_{s\mid d}(-\alpha_s).
\]
The entire real \(t\) axis is already the one written in the cusp trace. It is not supplemented by a second inducing pair running over \(-t\). This is the inverse Gram at fixed \(t\), not two independently normalized norms.

For the harmonic Fourier coefficients \(n^{it}\varphi\) the level-one entry is \(\tau_{it}(|n|)/\zeta(1+2it)\), where \(\tau_{it}(n)=\sum_{ab=n}(a/b)^{it}\). Indeed the Ramanujan Dirichlet series in Pascadi (3.16) gives \(\varphi_{\infty\infty}(n;s)=\sigma_{1-2s}(|n|)/\zeta(2s)\). The \(\sqrt d\) dilation at lift \(d\) and the unit phase conventions follow either from Young's expansion below (10.8) or by inserting \(y\mapsto d y\) in the level-one \(\sqrt y K_{it}(2\pi |n|y)\) expansion. In particular the coefficient is
\(\sqrt d\,\mathbf1_{d\mid n}\tau_{it}(|n|/d)/\zeta(1+2it)\), up to the fixed global harmonic conversion, with no remaining \(\Gamma\) or \(\cosh\) growth. Equivalently, the standard Fourier Whittaker normalization yields the factor \(|\Gamma(1/2+it)|^{-2}/\cosh \pi t=1/\pi\). The right cusp is infinity and \(A|L|\) is an \(N\)-unit, so its lift index is exactly one. The left cusp is \(W_{P'}\infty\); for original lift \(d\), the actual left Fourier support is \(j=d\triangle P'\mid m'\) with the factor \(\sqrt j\), without any left unit assumption.

For real t, \((1-\alpha_s^2)^{-1}\) is bounded uniformly for each true \(s\ge2\), and there are only four. Further \(\alpha_s=O(s^{-1/2})\) uniformly. At \(\rho\le C_0\), the actual outgoing \(J_{\kappa'-1}(\rho X)\), fixed-\(X\) cutoff and every needed normalized X derivative are \(O(\min(1,\rho))\), with arbitrary \(\kappa'\) decay (true \(\kappa'\) even), and the remaining compact old transform remains uniformly bounded with the same harmonic decay after integrating by parts in its original \(C_{\rm old}\) first. In the exact joint substitution \(C/C_1=4\pi \sqrt{(m'/M')(|L|/\ell)}/X\), no other factor depends on X. By [Pascadi Lemma D](https://arxiv.org/html/2404.04239#S3.SS3), the same-sign real transform is \(O_{C_0}((1+|t|)^{-5/2})\) for \(|t|\ge1\), and at small real t is \(O_{C_0}(\min(1,\rho)(1+|\log\rho|))=O_{C_0}(1)\) (the literal \(t=0\) quotient is removable). Thus the \(t\) integral of the absolute product is bounded uniformly; use a standard classical bound \(|\zeta(1+2it)|^{-1}\ll_\varepsilon (1+|t|)^\varepsilon\) away from zero, and its vanishing at zero. Each divisor coefficient of \(A|L|\) or \(m'/j\) is \(O_\varepsilon(A^\varepsilon)\) over the polynomial-height input. No inverse-Hecke expansion is needed for this actual Eisenstein column.

## 3. Full signed exterior and explicit exponent

At fixed tuple and \(d\), the true positive \(m'\asymp M'\) range has \(O(M'/j)\) multiples of \(j\), with no extraneous \(+1\): if the upper bound is below \(j\) the count is zero; otherwise the positive-multiple counting bound follows from the floor. Thus the summed left factor from its actual Fourier lift is \(O_*(M'/\sqrt j)\). The left reciprocal phase is bounded by one, and the true signed k list has \(O_*(G)\) atoms including any fixed role weights; no positive Parseval replaces the same test. The original signed h list has \(O_*(H)\) terms, and each h has \(O(1+\ell/Q)\) possible λ in the true long \(L\) dyad. Keeping the original T-unit gate only shortens this absolute sum.

The inverse Gram sum exhibits the extra mixed-cusp factor:
\[
  \sum_{d\mid N}\frac{\prod_{s\mid d} s^{-1/2}}{\sqrt{d\triangle P'}}
   =\prod_{s\mid N,\ s\nmid P'}(1+s^{-1})
      \prod_{s\mid P'}(2s^{-1/2})
   \ll (P')^{-1/2}.
\]
The harmless local \(O(1)\) in \(\alpha_s\) changes only the constant. Consequently per true prime tuple the full post-test continuous mass is
\[
  \ll_* \frac{M' G\,H(1+\ell/Q)}{N\sqrt{P'}}.
\]
Unlike the two positive separate spectral norms, this pays the *same* mixed inverse Gram. The four prime counts and \(N_*/N\) physical measure are exactly those in [the same outgoing short-j formula](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/ae532a59b17395cf08522b3e984fb2f10e396129/collab/dot/478-relative-rotated-compact-H-one-sided-short-j.md#L35-L39). As in the direct comparison they leave the scalar \(W/(R'\sqrt{P'}\,\Xi G)\), with \(\Xi^2=AW/(TV_D)\); multiply it once by this per-tuple continuous mass. Since \(W M'=R'^2P'\), the normalized bound is precisely
\[
 \frac{W}{R'\sqrt{P'}\Xi G}\frac{M' G H(1+\ell/Q)}{N\sqrt{P'}}
 =\frac{H(1+\ell/Q)}{P'\,\Xi}.
\]
Here no Fourier period scalar nor additional k factor appears. Under \(H\ll_*S\), the numerator divided by \(P'\) is \(O_*(A^{.001000})\), while
\[
 \Xi \gg_* A^{(1-\sigma-g-.001275)/2}\gg_* A^{.405535}.
\]
Even keeping the original \(+.003700\) common allocation and a separate \(+.001000\) for harmless extra fixed real/soft costs gives exponent \(-.399835<-.399000\). This is only the same-test continuous contribution; it gives no sign estimate on the discrete ordinary four-new spectrum.

[Finite checker](check_478_compact_H_direct_ordinary_continuous.js). It checks the squarefree inverse Gram factors, true lift supports, and arithmetic normalization, not the analytic trace formula.
