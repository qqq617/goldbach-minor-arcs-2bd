# #478 uncut common mixed cusp: whole deep new \(Z\le A^{-.115000}\)

Continue the [two-common-column orientation](2026-12-17-478-native-holo-uncut-two-common-columns.md) and its exact [mixed trace](2026-12-17-478-native-holo-uncut-common-complementary-characters.md), with original \(\kappa=2\), formal physical \(d=E=1\), unit b, trivial terminal, no auxiliary, original Hecke divisor 1, main left denominator \(p=rs\), actual moderate Hankel dyads, and the original near \(u+v^\sharp<.001000\). Keep both prior exact Hecke joins. At the final relative exact divisor \(D=sr'\) the level is \(L=rtD\) and the **actual** same-sign mixed moduli are \(c=rt f\sqrt D,\ (f,D)=1\). For each actual smooth x,k coefficient dyad of lengths \(X_1,X_2\), initial inverse Hecke divisor \(\delta\) and second forward Hecke divisor \(b\), set \(A_b=A/(\delta b)\). For an actual smooth f dyad at \(F_f\), put
\[
              Z=\frac{\sqrt{A_b X_1 X_2}}{rt F_f\sqrt D}.
\]
This is the **new** Bessel scale. We pay the whole sums of these geometric dyads with \(Z\le A^{-.115000}\). Fixed bounded factors in the normalized Bessel argument do not affect the estimate. No initial deep-X or high-X claim is transported, and there is no character, \(f_0\), x/k unit, or physical b submask in this proof.

## 1. Exact f-window transform and the primary mixed formula

In the common row the actual Kloosterman arguments are \(m=A_b x\), \(k>0\) (same sign), with standard mixed \(S_{\infty,1/(rt)}(m,k;c)=S_{rt f}(m\bar D,k)\) in the canonical cusp gauge. This is precisely [Pascadi Lemma B (3.12), Proposition E (3.24)–(3.27)](https://arxiv.org/html/2404.04239#S3) with \(q=L\), its r equal to D and its s equal to \(rt\). The normalized relative cusp \(W_D\) matches this exact-divisor representative (or a fixed right integral translation, whose benign unit Fourier phase is already in that representative). Both cusps have \(\mu(\mathfrak a)=1/L\) by §3.2 because \(D\perp rt\). The true mixed diagonal is absent. No step replaces either geodesic c by the raw modulus or a same-cusp convention.

Fix a genuine compact smooth \(w(f/F_f)\) from the geometric dyadic partition, \(u_1=x/X_1,\ v_1=k/X_2\) the real normalized positive coordinates, and \(y=4\pi\sqrt{A_b xk}/c\). Then
\[
   f/F_f=(4\pi Z/y)\sqrt{u_1v_1}.
\]
Inserting a fixed real cutoff \(\chi(y/Z)\) equal to one on the support of the original dyad, Mellin inversion of \(w\) on \(\Re=0\) gives the exact Bessel test
\(\varphi_{Z,\tau}(y)=J_1(y)\chi(y/Z)(y/(4\pi Z))^{i\tau}\),
with factors \(u_1^{-i\tau/2},v_1^{-i\tau/2}\) in the two actual coefficient sequences. These have modulus one; the Mellin coefficient decays faster than any prescribed polynomial in \(|\tau|\). Fixed original Fourier/Mellin real modes of the compact hats are treated before this step as in the common-column proof. This is not cutting the full pure holomorphic trace after applying positivity or claiming that the new transform stays in weight two. It is a new, smoothly weighted same-sign Kuznetsov comparison on precisely the original fixed useful dyad. All other f scales remain outside this theorem. Original absolute full f tails can first be cut at a sufficiently large fixed polynomial in A under complete Weil and small \(J_1\); thus \(|\log Z|\ll\log A\) throughout retained dyads. Equivalently the absolute geometric tail past that cap is arbitrarily small and not supplied by this spectral bound.

The same-sign spectral transforms are the holomorphic integral against \(J_{\kappa-1}\) and the Maaß/Eisenstein integral against
\(\pi(J_{2ir}-J_{-2ir})/(2i\sinh(\pi r))\), with \(dy/y\), in (3.18). For the actual small Z test the transform is
\[
 \begin{cases}
  \ll_B Z(1+|\tau|)^{O_B(1)}(1+|r|)^{-B}
          &\text{regular Maaß and continuous, with a harmless }1+|\log Z|,\\
  \ll Z^{1-2\theta_j}(1+|\log Z|)
          &r=i\theta_j,\quad 0<\theta_j\le\theta_0=7/64,\\
  \ll (C_1 Z)^\kappa/(\kappa-1)!
          &\text{holomorphic weights }\kappa\in2\mathbb Z_+ .
 \end{cases}
\]
Here \(C_1\) depends only on the normalized compact hats. Direct checks: \(\varphi_{Z,\tau}/Z\) has bounded scaled derivatives with polynomial \(\tau\)-loss. For real \(|r|\ge1\) in \(J_{\pm2ir}\) factor \((y/2)^{\pm2ir}/\Gamma(1\pm2ir)\); the remaining small-argument power series has bounded fixed scaled derivatives, and the \(\sinh\) normalization cancels the gamma exponential. Repeated integration in \(\log(y/Z)\) gives the stated real r decay. At real \(r=0\) use the analytic difference quotient in order, bounded by \(O(1+|\log y|)\); the true continuous term and its normalization \(n^{ir}\varphi_{\mathfrak c,\mathfrak a}(n;1/2+ir)\) stay in the trace with no singular pole at zero. At \(r=i\theta_j\), the same difference quotient, with \(x^{-2\theta_j}\) from the negative order, is uniform even as \(\theta_j\to0\). This is the weighted small-\(Z\) form of Lemma D (3.19)–(3.21). Holomorphic factorial decay follows from the actual positive integral order \(\kappa-1\) small-argument power series. All Mellin polynomial losses are summable against the true \(w\) and fixed real modes.

## 2. Third inverse-Hecke join and exceptional weighting

On the left Kuznetsov coefficient apply the **third** exact join
\[
 \rho(A_b x)=\sum_{d_3\mid(A_b,x)}
          \mu(d_3)\lambda(A_b/d_3)\rho(x/d_3).
\]
It is the inverse Hecke identity in the working canonical normalization: \(A_b\mid A\) and \(A\perp L\). The same formula holds for the normalized holomorphic and continuous coefficients. For the latter choose an outside-level Hecke basis of the continuous subspace; the unitary basis change leaves the trace and its cusp large sieve unchanged. The fixed outside-level multiplier costs at most \(A^{\theta_0+o(1)}\) **once** (Deligne or unitary principal series are even better in the other spectra). Neither \(\delta\) nor b required a second \(\lambda(A)\) loss in the geometry: they were exact signed forward/inverse joins of earlier stages. At fixed \(d_3\), the new left coefficient length is \(X_1/d_3\) and \(\ell^2\) norm at most \(\|\alpha\|_2\), by restriction to the actual multiples \(b d_3\) of the common dual left index. Right length and norm are untouched. All \(d_3,\delta,b\) are divisor-level actual choices of the original polynomial-height A.

Use fixed cusp H of Pascadi for regular Maaß, continuous and holomorphic dyads. Lengths below L, smooth real spectral decay and holomorphic factorial decay ensure all these comparisons cost only the respective \(\ell^2\) norms times \(O_*(Z)\) (and at most the one stated Hecke factor). For the exceptional spectrum use [Pascadi Theorem A, (1.4)–(1.5)](https://arxiv.org/html/2404.04239#S1.SS1). It applies to **arbitrary sequences on any dyadic length \(N\ge1/2\)** at both actual extreme cusps of width parameter \(\mu=1/L\); it allows weight \(X_0^{2\theta_j}\) if \(X_0\ll\max(1,L/N,L^2/N^3)\). A nonempty shortened dyad has length at least \(1/2\); shortening by b or \(d_3\) can only improve this hypothesis. With the natural upper lengths
\[
                    N_1=\delta Y/\mu,\qquad N_2=K/\lambda
\]
and \(\delta\le A^{.010000}\), on the original physical caps \(L/N_1\gg_*A^{.136087}\) and \(L/N_2\gg_*A^{.266049}\). Indeed \(Y\ll_*S^4 A^{.001000}/H\) from \(y/z\ll_*A^{.001000}\), and \(H\ge A^{.148087}\); for the right use \(K\ll_*FS^2\), \(\lambda\ge A^{-.001000}\), and \(\min(2\sigma-f_{\rm g})=.267049\) on the 64 exact corners. Compact normalized dual tails allow arbitrary tiny slack. Thus for both columns use the same \(X_0=A^{.130000}\). Weighted Cauchy on their true coefficients leaves at most the factor
\[
       O_*\!\left(Z\,\max\{1,(1/(Z X_0))^{2\theta_0}\}\right)
          \,\|\alpha\|_2\,\|\beta\|_2
\]
before the single Hecke factor. If \(A^{-.130000}\le Z\le A^{-.115000}\), the second factor is 1. If \(Z\le A^{-.130000}\), then the product is \(Z^{1-2\theta_0}A^{-.260000\theta_0}\), largest at \(Z=A^{-.130000}\) since \(1-2\theta_0>0\). Consequently the entire small-Z tail has \(O_*(A^{-.115000})\), not merely its top dyad. No unnormalized cusp level index, real spectral pole, or second Hecke penalty was used.

## 3. Same original normalization and exact strict maximum

The common arrays have \(\|\alpha\|_2^2\ll_* N_1 pH\), \(\|\beta\|_2^2\ll_* N_2/G\), by the actual complete p and \(P_o\)-period arithmetic after the two Voronois. The same bound uses the natural upper norms for short dual dyads and all divisor restrictions. Multiply by the exact common exterior
\(\sqrt{\mu\lambda}/(\delta\sqrt{A p^2 YK})\).
This gives \((\delta A R G)^{-1/2}\), with no additional geodesic width; the original target is \(RA\sqrt{KY/A}\). Sum four true prime choices \(O(S^4)\), then the actual divisor and dyadic subpower factors. Even without spending the helpful original scalar \(A^{-u-v^\sharp}\), \(G\gg_* F A^{-.001000}\) gives the base exponent
\[
          3\sigma+\pi+\eta_{\rm left}-1+.000500
                        \le .003423
\]
on the original six independent ±5-millionth corners. The maximum after the true one Hecke charge and the exceptional-safe small-Z factor is
\[
               .003423+\frac7{64}-.115000=-.002202.
\]
Choose all fixed technical losses below this margin. Thus the **whole** new deep \(Z\le A^{-.115000}\) band is paid, regardless of the raw f deep conductor, \(f_0\), t|f, or complementary argument units. The ordinary window above it and below the separately certified new high-Z comparison is not closed here.

[Exact scale and exponent checker](check_478_uncut_common_deep_Z.py).
