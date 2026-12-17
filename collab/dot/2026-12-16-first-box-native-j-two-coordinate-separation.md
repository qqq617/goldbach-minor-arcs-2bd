# First box native J: two-coordinate separation of the actual left support

Companion to [right-coordinate circular separation](2026-12-16-first-box-native-j-left-separation.md) and [true left Fourier fourth](2026-12-16-first-box-native-j-true-left-fourth.md). This uses the same unaltered right coefficient table \(\mathcal B\), after the same positive native b-lift and exact double centering. It pays a second left-support deletion and gives a quantitative restriction estimate on the actual surviving table. It does not assert that the right table is concentrated in the rectangles in that estimate.

## 1. Separate true \(\ell\)-rows in the u coordinate

In the same native scales keep the actual \(u,d,\ell,r\) primes and \(u-d=\ell g>0\). A fixed left row is
\[
                  x_u=-A\bar\ell\bmod u .
\]
For each true \(u\) take the full allowed \(\ell\)-interval (before any further \(g,r\)-dependent restrictions). Mark \((u,\ell)\) if there is another distinct \(\ell'\) in that interval with \(\|x_u-x'_u\|_u\le L_u\), where \(L_u=\lfloor A^{.0516}\rfloor\) and \(\|\ \|_u\) is circular distance. This larger allowed interval is only used to define the deletion, not to enlarge the signed form. If \(j\in[-L_u,L_u]\) is the circular signed representative, unique since \(2L_u<u\), the exact lock is
\[
          u\mid A(\ell-\ell')-j\ell\ell' .
\]
Its integer is nonzero: distinct \(\ell,\ell'\) give \(|A(\ell-\ell')|/(\ell\ell')\gg A/P_\ell^2>L_u\). In particular the count includes either sign of \(j\); at \(j=0\) a congruence could not make distinct primes in the interval equal modulo \(u\).

For fixed \(\ell,\ell',j\) there are divisor-many \(u\) since the locked integer has polynomial height. Thus there are \(O_*(P_\ell^2(1+L_u))\) marked row labels in total. Each has at most \(O_*(F V_b)\) true \((g,r)\) samples, with \(d\) inferred. This bound allows arbitrary restrictions and bounded weights on actual tuples, exactly as in the right-coordinate deletion. The marked tuple count is
\[
 O_*(P_\ell^2(1+L_u)F V_b)
      =O_*\left(C_0 N \frac{P_\ell(1+L_u)}{N}\right).
\]
Using the same whole-CRT sample injection and Parseval gives this count times \(O_*(C_0)\) as an upper bound for the squared Fourier norm of the marked part. The whole and arbitrary-common-frequency-mask Cauchy bounds against the unchanged \(\mathcal B\), relative to the original W target, are
\[
             \ll_* H\sqrt{\frac{R}{B S}}
                         \sqrt{\frac{P_\ell(1+L_u)}{N}} .             \tag{1}
\]
In the notation \(n,r_0,\ell_0=\log_A P_\ell,b,a,q\) of the earlier notes the exponent is \((n+r_0+\ell_0+b-a+.0516)/2+q-1\). On the original 64 correlated rational corners it is at most \(-.0003025\), also bounded by \(-.0002525\) using the independent old worst baseline and this deletion factor.

Remove first the u-marked tuples, then the r-marked tuples not already removed, where the latter are defined from the **original** actual table using the previous deletion. Both Cauchy estimates apply to subsets of their respective marked sets, so no signed monotonicity or new complete-period claim is needed. Equivalently subtract their union by an exact disjoint decomposition. Denote the survivor vector by \(E_{\rm two}\). Both marked pieces and \(E_{\rm two}\) are centered before any frequency gate since each underlying \(x\) is a unit. Either retain the **old** literal \(|E|\le\sqrt N A^{.0042}\) condition and replace \(E\) there by \(E_{\rm two}\) with the two deletion estimates, or pay both cuts first and rerun the same fourth estimate with \(E_{\rm two}\) to use \(|E_{\rm two}|\le\sqrt N A^{.0042}\). The previous high moment explicitly admits these tuple restrictions independent of \(t\). No gauge or rank claim is made on the entrywise-truncated matrix.

## 2. Joint rectangle restriction with nonmatching row supports

Fix \(u,r\). In the additive character coordinates \(t=r\lambda+u\gamma\bmod ur\) write
\[
 E_{{\rm two},ur}(r\lambda+u\gamma)=
      \sum_{\ell\ {\rm surviving}} e_u(\lambda x_u(\ell))\,T_\ell(\gamma),
 \qquad
 T_\ell(\gamma)=\sum_{g\ {\rm surviving\ in\ row}\ \ell}
                          w_{\ell,g}\,e_r(\gamma x_r(\ell,g)).
\]
The distinct row positions \(x_u(\ell)\) have pairwise separation \(>L_u\). Within each row, \(x_r(\ell,g)\) are separated by \(>L_r=\lfloor A^{.0315}\rfloor\); the prior r-cut in fact gives this across different rows as well, but the latter is not needed here. In particular the lists of surviving \(x_r\) in distinct rows can be completely different.

For intervals \(I\bmod u,\ J\bmod r\) of \(M,K\) consecutive residues in these coordinates, first apply the one-dimensional Dirichlet-kernel row bound of the prior note to the u-sum at **each fixed \(\gamma\)**. It is uniform in the complex coefficients \(T_\ell(\gamma)\):
\[
 \sum_{\lambda\in I}|E_{{\rm two},ur}(r\lambda+u\gamma)|^2
  \ll \left(M+\frac{u}{L_u}\log(2u)\right)
                            \sum_\ell |T_\ell(\gamma)|^2.
\]
Sum this over \(\gamma\in J\). Only now apply the same bound in the r-coordinate inside **each fixed row \(\ell\)**, using only that row's true \(x_r\). This gives
\[
 \sum_{\lambda\in I,\,\gamma\in J}|E_{{\rm two},ur}(r\lambda+u\gamma)|^2
 \ll \left(M+\frac{u}{L_u}\log(2u)\right)
      \left(K+\frac{r}{L_r}\log(2r)\right)
                                      \sum_{\ell,g}|w_{\ell,g}|^2 .   \tag{2}
\]
No completion with a joint \(\ell,\gamma\)-dependent interval is made. As usual the common intervals may depend on \((u,r)\); residues are ordered in the displayed character coordinates, not via arbitrary CRT-unit dilates.

For example, for a signed pairing restricted (on both sides) to any subset of one such rectangle per \((u,r)\), Cauchy with the old whole \(\mathcal B\)-norm saves at least the square root of
\[
 \sup_{u,r}
 \left(\frac{M}{u}+\frac{\log(2u)}{L_u}\right)
 \left(\frac{K}{r}+\frac{\log(2r)}{L_r}\right)
\]
relative to the old first capacity, because \(\sum_{\ell,g}|w|^2\ll_*N\). The same statement for unions uses the sum of the products per \((u,r)\). This is a **conditional support test** for one actual common physical character aperture. No result here establishes such an aperture for the unrestricted dense signed right term.

[Exact separation and correlated corner audit](check_first_box_native_j_two_coordinate_separation.py).