# #478 unmarked third packet: stronger product CRT and an extended original digit slice

Use the same original balanced finite-root chart as the [mixed exterior-block comparison](2026-12-17-478-native-holo-uncut-common-two-address-third-unmarked-induced-nonaligned-mixed-ce.md): original weight two, unit physical b, formal physical \(d_{\rm phys}=E=1\), original Hecke divisor one, and trivial terminal/no auxiliary. Use the original four distinct true primes, actual inverse/forward tags \(\delta b<A^{.002000}\), signed nonzero h and shifted neutral \(\ell\), corrected full-period nonzero \(\nu\), and unchanged neutral-unmarked \(\Theta^\sharp\) gates. Here \(d\) is the internal Möbius divisor of the earlier address gcd, not physical d, and \(\mathfrak d=\log_A d\).

With natural V and full effective \(T_*=eT/d\), the complete sufficient right square (including all its relative matrices and all spectra) is now strictly bounded on
\[
 H=\log_A H_\flat\le .038000,\qquad
 0\le \mathfrak d\le .044000,\qquad
 2H+\mathfrak d\le .076800. \tag{1}
\]
This is an improvement within the actual unmarked \(\ell\nu\ne0\) chart, for all \(c_E\), not a hard \(\nu\) cutoff or a transfer to another comparison. In the original finite-root discrepancy the separate splice in §3 consequently extends the complete all-d h-slice for \(\delta g_0>1\) to \(H\le .024500\). For \(\delta g_0=1\) its full original bound remains \(H\le .009500\).

## 1. One additional exact product modulus

Keep exactly the same signed reciprocal seeds, labels and normalized base group as [the nonaligned proof](2026-12-17-478-native-holo-uncut-common-two-address-third-unmarked-induced-nonaligned.md) and the mixed extension. At each fixed exterior block and Hecke joins \(a_1,j\), use \(K=c_EK_*\) with \(K_*=|k_0|/(j,k_0)\), \(\theta=|\Theta^\sharp|/(Ba_1j)\) and \(P_*\asymp VT/(Ba_1j^2)\). One actual Gauss label \(\alpha\) fixes the source A class modulo K; another \(\alpha'\) fixes the target A' class. Both signs are kept, with denominators \(D=K\theta,D'=K\theta'>0\) and the true signed \(\theta'\equiv \kappa_h h'\pmod{rs}\) for the fixed target sign and exterior labels. The unit gates give \((K\theta\theta',rs)=1\), whether or not A is a K-unit. The same level \(N'=L c_E^2 c_Ru d_{k_0}i\) is used for the relative \(\gamma=(a,b;c_\gamma,d_\gamma)\). In particular \(rs\mid c_\gamma\), \((\theta,N')=1\), and \(K\ll G/c_R\).

Put \(\Delta=(aA+bD)D'-(c_\gamma A+d_\gamma D)A'\). For nontranslations with \(\Delta\ne0\), the true signs and elevation charts give exactly the earlier nonzero cap and residue
\[
 |\Delta|\ll_* B_{\rm ht}^{3}K^2T/(Ba_1V),\qquad
 \Delta\equiv-c_\gamma AA'\pmod K.
\]
The bound holds also when the real Möbius denominator is not stable, via \(E_1E_2-DD'=c_\gamma\Delta\) and the two actual elevations. Thus at each fixed \(c_\gamma\ne0\) there are \(O_*(B_{\rm ht}^3(1+KT/(Ba_1V)))\) choices. At each such nonzero \(\Delta\), the divisor labels
\[
  g=(A,D)=g_K g_\theta,\quad
  g'=(A',D')=g_K' g_\theta',\quad gg'\mid |\Delta|
\]
are selected before subsequent product counting; \(g_K,g_K'\mid c_E\) and \(g_\theta\mid\theta,\ g_\theta'\mid\theta'\). In particular even a proper \(g_K'\) is a genuine divisor choice, not a freely ranged extra mask. This proof never uses these choices on the aligned \(\Delta=0\) part.

Set \(q=\theta/g_\theta,\ q'=\theta'/g_\theta'\), \(D_0=D/g=(K/g_K)q\), \(D_0'=D'/g'=(K/g_K')q'\), \(A_0=A/g\), \((A_*,Q_*)=\gamma^{-1}(A'/g',D'_0)\), \(\Delta_0=\Delta/(gg')\), and \(D_1=c_\gamma A_0+d_\gamma D_0\). The *signed* integer identity is unchanged:
\[
                    D_1Q_*=D_0D'_0+c_\gamma\Delta_0. \tag{2}
\]
In the first product congruence use the complete fixed factor of \(D_0D'_0\), not \(D_0\) alone:
\[
 M_0=D_0(K/g_K'),\qquad
 D_1Q_*\equiv c_\gamma\Delta_0\pmod{M_0}.
\]
For each fixed original candidate \(h'\) the other congruence is exactly
\[
 D_1Q_*\equiv M_0\,\kappa_h h'\,\overline{g_\theta'}\pmod{rs}.
\]
The last residue is a unit at each original digit prime. Here \((M_0,rs)=1\) and \(g_\theta'\) is an rs-unit, independent of whether \(g_K'\) contains an exterior prime power. Thus there is one class modulo \(D_0(K/g_K')rs\). The signed product is nonzero. The two original elevation bounds give \(|D_1Q_*|\ll B_{\rm ht}^2 D_0 K\theta/g'\); hence there are at most
\[
 O\left(1+\frac{B_{\rm ht}^2\theta}{g_\theta'rs}\right)
 \le O\left(1+\frac{B_{\rm ht}^2\theta}{rs}\right)
\]
signed integer products. The \(+1\) is retained. In particular when \(c_E=1\) the exact new modulus is \(K^2q\,rs\), with no unit assumption on the signed product at any prime besides the original rs gate. No α′ or \(g'_K\) multiplier is added: α′ was fixed, \(g'_K\) came from the actual divisor pair, and its shortening of the period is already canceled by its shortening of the target primitive denominator.

As before, each nonzero product gives divisor-many signed \((D_1,Q_*)\). Recover \(A_0\) in its exact class modulo \(K/g_K\) from \(D_1\equiv c_\gamma A_0\pmod{D_0}\), at multiplicity at most \((c_\gamma,q)\) per true complete block. Then \(d_\gamma,D'_0,A_*\), and the target fraction up to its actual period are fixed using (2) and \(A_0Q_*-D_0A_*=\Delta_0\). The original packed Θ fixes \(\ell'\) if that true target exists; no uniform density of \(\ell'\) or h′ is assumed. Keep \(c_\gamma=N'n\) first, followed by its actual permitted Δ and then the bounded divisor choices; \((c_\gamma,q)=(n,q)\le(n,\theta)\), so summing over \(0<|n|\ll P_*/N'\) costs \(O_*(P_*/N')\), with the sum empty below the integer endpoint. This gives the new nonaligned pair envelope per source θ
\[
 \ll_* B_{\rm ht}^{6} H_\flat
       \left(1+\frac{\theta}{rs}\right)
       \left(1+\frac{KT}{Ba_1 V}\right)\frac{P_*}{N'}.
\]
All preserved powers of \(B_{\rm ht}\), formal seed normalization, hyperbolic area, vector permutation and high-height decay are exactly the old ones. In particular the signed pair is opened at the same sufficient positive right square, not at an individual projected \(\nu\) range.

The normalized nonaligned square floor is therefore now
\[
 \frac{VH_\flat}{L c_Ru c_E^2}
 +\frac{VTH_\flat}{B L S^2 c_Ru c_E^2}
 +\frac{H_\flat G T}{B L c_R^2u c_E^2}
 +\frac{H_\flat G T^2}{B^2 L S^2 c_R^2u c_E^2}. \tag{3}
\]
Here the same factor \(V_j/P_*\asymp1/\theta\) from the amplitudes is used; \(K\ll G/c_R\), \(rs\asymp S^2\), and the favorable \(a_1,j\) denominators can be omitted. The second and fourth old terms each had one extra \(G/c_R\). For \(c_E=1\) simply set \(c_E^2=1\) in (3). With mixed \(c_E\) the same two Gauss factors and actual α pairs cost \(c_E^{3/2}\) in the linear exterior sum as in the parent; no \(g_K'\) or conductor changes are made. Translation Parseval and the aligned estimate are unchanged and keep their original exterior \(c_E\) cost. The three terms bound the same whole sufficient right square.

## 2. Exact ledger keeping the internal d scale

Write \(\sigma=\log_A S,\ g=\log_A G,\ v=\log_A V,\ \chi_0=\log_A(\delta b),\ \beta_V=v-g-2\sigma,\ \xi=\log_A(T/B),\ z=z_R+z_E\); the logs \(z_R,z_E,z_u,z_w\) retain their actual ranges as in the mixed parent. Let \(T_{\max}=.443100\). Before putting bounds on \(\xi\), keep the original scalar \(-\mathfrak d\) in the relative exponent. Substituting \(u_B=\log_A B\le T_{\max}+\mathfrak d-\log_A e-\xi\) cancels the d in the fixed-index positive part; the exceptional term only improves as \(\log_A e\) increases. Thus set \(\log_A e=0\) for an upper bound, but retain \(0\le\xi\le T_{\max}+\mathfrak d\) and the scalar \(-\mathfrak d\), instead of using the older uniform \(+\mathfrak d/4\) reduced debt even where \(\xi\) is small.

This is an inequality on each actual source tuple, not a substitution in an arch function. Indeed \(\log_A T=u_B+\xi\) and the original \(T_*\) bound gives \(u_B+\xi\le T_{\max}+\mathfrak d-\log_A e\). In the parent spectral ledger the fixed-index term before this bound is \(\tfrac18(1-\chi_0-\mathfrak d-\log_A e+u_B-8\sigma-z)_+\) in native units. It is bounded by the same positive part with \(T_{\max}-\xi-2\log_A e\) replacing \(-\mathfrak d-\log_A e+u_B\). The actual exceptional compensation from the unchanged mixed-arch \(Z\) is \(\tfrac7{128}(1-\chi_0-2\log_A e-\beta_V-\xi-5\sigma-z)_+\). Each is nonincreasing in \(\log_A e\ge0\), while enlarging \(0\le\xi\le T_{\max}+\mathfrak d-\log_A e\) to \(0\le\xi\le T_{\max}+\mathfrak d\) only enlarges the test domain. The genuine original \(Z\) and its all-height estimates are used first at fixed actual \(d,e,T,B\); no claim about changing the spectral measure while setting \(e=1\) is needed.

Explicitly the common native exponent after pairing with the other original trivial energy is at most
\[
\begin{split}
 C_0={}&.001492-\tfrac12\mathfrak d+\tfrac18 z_u+\tfrac14 z_w
  +\tfrac14(5\sigma-1+\chi_0+\beta_V+
                  \min(\xi,H+(\xi-2\sigma)_+))\\
 &+\tfrac18(1-\chi_0+T_{\max}-\xi-8\sigma-z)_+
  +\tfrac7{128}(1-\chi_0-\beta_V-\xi-5\sigma-z)_+.
\end{split}
\]
Translation adds \(z_E/4\); alignment adds \(z_E/4+\tfrac18 P_{\mathrm{al}}\), where
\[
 P_{\mathrm{al}}=\max\{0,\ 2(v+H-4\sigma-z_u)+\xi-z_R-g,\ 
                 2(v+H+\xi-6\sigma-g-z_u)\}.
\]
Nonalignment adds \(3z_E/8+\tfrac14 P_{\mathrm{na}}\), where (3) gives
\[
 P_{\mathrm{na}}=\max\{0,\ v+H-4\sigma-z_R-z_u-2z_E,\
  v+H+\xi-6\sigma-z_R-z_u-2z_E,\
  H+g+\xi-4\sigma-2z_R-z_u-2z_E,\
  H+g+2\xi-6\sigma-2z_R-z_u-2z_E\}.
\]
These are native exponents, not their corresponding relative squares. In particular the \(\xi\)-slope two remains and is genuinely evaluated at the possible endpoint \(T_{\max}+\mathfrak d\).

Use \(\xi=0,H,2\sigma,T_{\max}+\mathfrak d\); on the intervals between them the only min expression is affine because \(H<2\sigma<T_{\max}\). Each of these four vertex substitutions gives a convex, piecewise affine exponent in the remaining variables. At fixed other variables, the (H,d) polygon of (1) therefore has corners
\((0,0),(.038,0),(0,.044),(.0164,.044),(.038,.0008)\).
Check \(v=0,g+2\sigma\), \(\chi_0=0,.002\), \((z_R,z_E)=(0,0),(g,0),(0,g)\), \(z_u=0,z_R\), \(z_w=z_R-z_u\) (monotone), and \(g=f_g-.001,f_g\), where \(f_g\) has the original six independent corners. Affine dependence of these substituted endpoints leaves just their original 64 choices. Exact maxima for translation, alignment, nonalignment on (1) are
\[
                    (-2541824,-2541824,-40064)/(256\cdot10^6).
\]
This is uniform even after all fixed smooth modes and literal Bessel height tails of the parent proof. The new arithmetic count did not increase the polynomial height degree or alter the c-dependent arch.

## 3. Original \(\delta g_0>1\) splice, on the same source

Do the complete [old projective/axis/constant corrections and exact short-digit partition](2026-12-17-478-native-holo-uncut-common-two-address-short-digit-complete-slice.md) before extracting the actual original frequency h selector. No old proof is restricted by a new spectral mask.

For \(H\le .024500\) take the same pre-neutral split \(\mathfrak d\ge H+.003100\) or \(\mathfrak d<H+.003100\). The first is the entire already bounded [original large-internal-d term](2026-12-17-478-native-holo-uncut-common-two-address-pre-neutral-large-internal-d.md), not a sum sliced after neutral completion. On the small side \(\mathfrak d<.027600\) and \(2H+\mathfrak d<3H+.003100\le .076600\); thus it is in (1). More specifically its exact \((H,\mathfrak d)\) polygon has vertices \((0,0),(.0245,0),(0,.0031),(.0245,.0276)\), giving the three maxima \((-3339260,-3339260,-52864)/(256\cdot10^6)\).

In this small-d source exhaust all phases as follows:

- At \(\ell=0,\ \delta g_0>1\), the [lifted neutral-zero proof](2026-12-17-478-native-holo-uncut-common-two-address-neutral-lift.md) uses the exact factor \(|\beta-1/(rs)|\gg1\) and gains by integration by parts on the W scale over the **whole** actual \(0<|h|\ll S\) aperture. Nothing in that proof needs short h: its other derivatives exclude the explicitly integrated linear W phase. The new h cap remains strictly below S.
- With shifted \(\ell\ne0\), the [corrected full-period true \(\nu=0\)](2026-12-17-478-native-holo-uncut-common-two-address-third-full-period.md) proof uses the full original h bound \(H_\flat\ll S\), the literal shifted neutral window and the exact passing class; no previous low-effective-\(\nu\) truncation is used.
- With \(\ell\nu\ne0\), all true neutral marks are [already paid at natural V and full effective height and full h](2026-12-17-478-native-holo-uncut-common-two-address-third-induced-neutral-marks.md), including their [same-source \(w=1\) boundary](2026-12-17-478-native-holo-uncut-common-two-address-third-induced-neutral-marks-w1-patch.md). These estimates keep the true h in the original Θ support; their bound is uniform for the smaller h apertures without differentiating a new h selector in the neutral variables. The remaining exact unmarked term is (1) above.

The original h=0 discrepancy cancels as before and the whole projective/overlap corrections precede the h slice. This exhausts the true signed h-slice with \(\delta g_0>1\) under the original balanced scope. For \(\delta g_0=1\), the actual \(\ell=0\) term is only known for the existing \(H\le .009500\) in the [old table](2026-12-17-478-native-holo-uncut-common-two-address-short-digit-complete-slice.md); the new CRT does not alter that term. The actual unmarked source outside (1) and generic larger h are not estimated.

[Signed product and exact rational corner checker](check_478_uncut_common_two_address_third_unmarked_strong_crt.py).
