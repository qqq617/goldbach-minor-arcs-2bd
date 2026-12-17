# Smooth-long Type I: a centered dual aperture in the direct positive W comparison

Status: a payment in an **independent direct** \(W_\rho\) sufficient comparison for the remaining small-divisor \(U=Z\) Type I. It starts before the short-left-strip Cauchy. In its exact two-coordinate Poisson chart the whole \(d\mid a\) Fourier sector is paid, as is a sparse set of the correctly dilated frequencies \(a\overline Q\bmod d\). This is neither a deletion in the already expanded 0968df85 Gram nor a transfer to the Selberg/Frobenius or independent high-pass estimates. The large nonprincipal aperture is open.

## 1. Same original direct norm; legal positive enlargements

Use the actual sample and first-variance normalizations of 4c805874 §1. Fix its logarithmic \(\delta\) profile, exact \(\rho\) profile and original common arch mode. Put \(g=g_1\) in that notation, \(R_0=V/\rho\), \(C=NR_0\), \(F=N/P\), and \(H=PV^2/M\), up to the usual log factors. The left sample contains true primes \(u>d\), \(u,d\asymp N\), coprime to \(A\), with \(u-d=\ell\delta\rho g,\ g\ll F/\rho\). The right variable is \(R\asymp R_0\), \(c=uR,\ x\equiv A g\bar d\bmod c\). At fixed mode write the actual table as
\[
 T(c,x)=\sum_{\substack{s\asymp V\\(s,c)=1}}\ \sum_{0<|h|\ll H} b_{s,h} e_c(hx\bar s).
\]
The bounded coefficients retain the \(A,\rho\) unit gates on \(s\), true \(s\) intervals and masks, and are common across \(u,R,\ell\). For the needed commonness across \(R\), one may start with the actual compact parameter separation in b7478997 §2 (including its \(PV^2/\mathcal L\) factor), but use its resulting table **before** any right-strip Cauchy and without invoking its axis estimates. The fixed-mode coefficient is then the inner \(\beta_{\delta s}\) times the separated \(s,h\) cap and fixed \(s\) gates. The other copy \(\beta_{\delta\rho R}\) and the pure \(R,u,\ell\) mode factors lie on the outside of the positive norm; their bounded absolute values may be taken there. The Schwartz \(h\) tail can be truncated arbitrarily far past a log-sized or \(A^\varepsilon\)-enlarged cap as in that construction. Only polynomial-height record counts are used here, and \(H\ll d\) and \(Hg\ll V\) have fixed power slack.

Remove the inner \(d\mid s\) column by splitting the **positive square** into two column norms first. Since \(d\) is prime, there are \(O(V/N)\) such \(s\), so its pointwise size is \(O_*((V/N)H)\). On the actual sample of size \(O_*(N^2V/\rho^2)\) its squared cost, divided by \(N^2V^3\), is \(O_*(H^2/(N^2\rho^2))\). No subtractive assertion about its cross terms is needed: use the norm triangle. In the other table now retain \((s,d)=1\).

For the remaining **positive square**, replace the external \(R\)-weight and interval by a nonnegative smooth majorant \(w(R/R_0)\), with fixed compact support bounded away from zero, and keep \((R,d)=1\). The genuine \((R,u g A)=1\) restrictions can be removed at this positive step if present: \(x=A g\bar d\bmod c\) is defined on the added rows too, and the table still requires \((s,c)=1\). No such monotonicity is used on a signed frequency sector. All \(u,d,\ell,g\) gates unaffected by the \(R\) enlargement can be retained, with bounded nonnegative weights or their upper envelope. Denote this enlarged norm by \(W_\rho^{\mathrm{dir}}\). It is sufficient, not asserted equal to the original \(W_\rho\).

## 2. Exact smooth lift and two-coordinate completion

For a pair of digits put \(Q=s t\), \(k=h t-h' s\), so their phase is \(e_c(kx\bar Q)\). Here \(u,d\) are units at \(Q\) in the given table; \(s,t\) need not be mutually coprime. Work first on the whole paired positive norm, including \(k=0\).

Set \(J=V/H>1\) up to the permitted harmless fixed factors. Choose a nonnegative Schwartz \(\varphi\) with \(\widehat\varphi(0)=1\) and \(\operatorname{supp}\widehat\varphi\subset(-1/2,1/2)\), for example a normalized square of the inverse Fourier transform of a smooth compactly supported function. Use the convention \(\widehat f(\xi)=\int f(t)e(-\xi t)\,dt\). Lift each \(x\) exactly as
\[
  d x=A g+uR m,\qquad  m\equiv-A g\overline{uR}\pmod d .
\]
The weight \(J^{-1}\varphi(m/(dJ))\) sums to 1 on each eligible progression in \(m\), exactly by Poisson on the progression, so this is no angular widening. On each lift, reciprocity gives
\[
 e_c(kx\bar Q)=e_Q(-k x\bar c)e\!\left(\frac{kx}{cQ}\right)
 = e_Q\!\left(-k\bar d(m+A g\bar c)\right)
   e\!\left(\frac{k m}{dQ}+\frac{A g k}{u R dQ}\right).
\]
Keep \(e(k m/(dQ))\) in the Poisson weight. Write
\(\Phi(r)=w(r)e(A g k/(u R_0 r dQ))\). Poisson in \(R,m\) modulo \(dQ\) yields the \(d\)-local Kloosterman sum \(S_d(a\bar Q,-A g b\overline{uQ})\) (the true \(R\)-unit and hyperbola at \(d\)); the \(Q\)-local \(m\)-sum contributes \(Q\mathbf1_{b\equiv k\bmod Q}\), and the \(Q\)-local \(R\)-sum is \(S_Q(a\bar d,-A g k\overline{ud})\). The \(m\)-weight contributes \(\widehat\varphi((b-k)J/Q)\), so **exactly** \(b=k\) survives; this is not an approximation that uses the arch length alone. The two local sums combine to \(S_{dQ}(a,-A g k\bar u)\). With the normalization \(J^{-1}\) and \(\widehat\varphi(0)=1\), the expression for this pair is
\[
 \boxed{\quad \frac{R_0}{dQ}\sum_{a\in\mathbb Z}
         \widehat\Phi\!\left(\frac{aR_0}{dQ}\right)
         S_{dQ}(a,-A g k\bar u).\quad}                              \tag{1}
\]
The normalizations use \(S_q(a,b)=\sum_{z\bmod q}^{*}e_q(az+b\bar z)\). There is no primitivity condition on \(k\) or squarefreeness condition on \(Q\). We retain the entire Fourier sums. The \(R\)-cap is smooth with normalized derivatives \(O_*(1)\) at fixed orders (the real arch is \(O_*(1)\) on the actual scale); if a cutoff is desired, Schwartz tails beyond \(dQ/R_0\) times a small fixed power are arbitrarily small by taking sufficient derivatives. A truncated residue class in \(a\) does not obey the next reverse transform exactly without restoring those tails.

## 3. Exact local frequency and the positive zero channel

The natural Fourier label is \(b_0=a\overline Q\bmod d\), independent of the choice of integer lift. Fix a representative \(a_0\equiv b_0 Q\pmod d\). Reverse \(\alpha\) in \(a=a_0+d\alpha\) **with its real cap**:
\[
 \frac{R_0}{Q}\sum_\alpha
 \widehat\Phi\!\left((\alpha+a_0/d)R_0/Q\right)e_Q(\alpha z)
 = \sum_{R\equiv z\bmod Q}\Phi(R/R_0)e(-a_0R/(dQ)).
\]
The remaining \(Q\)-factor \(e_Q(a_0\bar dR)\) and the displayed real correction combine to \(e_d(-b_0 R)\). Consequently, summing the actual right pairs, the \(b_0\) sector is exactly
\[
 \sum_{\substack{u,d,\ell,g\\u-d=\ell\delta\rho g}}
 \sum_{R}\frac{w(R/R_0)}{d}\sum_{v\bmod d}^{*}
      e_d\big(b_0(v-R)\big)\,|\mathcal D_c(v)|^2,\qquad c=uR,       \tag{2}
\]
where the unchanged external nonnegative weights are understood and
\[
 \mathcal D_c(v)=\sum_{s,h:(s,dc)=1} b_{s,h}\,
   e_s(-A g h\overline{dc})\,e_d(-A g h\overline{u v s})\,
   e\!\left(\frac{A g h}{d c s}\right).
\]
The reverse \(R\) sum in (2) need not have \((R,d)=1\): that original local gate has been expanded into \(v\). The \((R,Q)=1\), \((u,Q)=1\) and \((d,Q)=1\) gates are precisely the two actual slot gates. Summing all \(b_0\bmod d\) forces \(v=R\bmod d\), so restores the original \(R\)-unit condition and the original norm. Equivalently \(\mathcal D_c(v)\) is the same operator at inflated modulus \(dc\) and residue \(A g+c m_v\), \(m_v\equiv-A g\overline{u v}\pmod d\); inflated \(v=R\) is exactly the original \(x\) term.

The \(b_0=0\) sector is nonnegative. At a fixed \((u,d,\ell,g,R)\), set
\[
 B_\lambda(c)=
 \sum_{\substack{s,h:(s,dc)=1\\h\bar s=\lambda\bmod d}}
 b_{s,h}\,e_s(-A g h\overline{dc})\,
                    e\!\left(\frac{A g h}{d c s}\right).
\]
Here \(A g\bar u\) is a unit modulo the true prime \(d\). The full unit \(v\) average in (2) is exactly
\[
 \sum_{\lambda\bmod d}|B_\lambda(c)|^2
             -\frac1d\left|\sum_\lambda B_\lambda(c)\right|^2.
                                                                    \tag{3}
\]
The two terms arise from **literal** \(d\mid k\) and the constant companion \(-1/d\), respectively, not just from a nonunit \(k\) majorant or a pointwise Weil bound. Both absolute quantities are bounded by the first positive sum, by Cauchy on all \(d\) residues; their centered difference is nonnegative. Thus it is legal to estimate and separate the whole \(d\mid a\) term from (1). No positivity is claimed for its nonprincipal Fourier complement.

## 4. Completing the actual paired norm without an \(H\) factor

Fix \(d,g\) in the first term of (3). The variable \(c=uR\asymp C\) occurs at most divisor-level times: \(u\mid c\), \(R=c/u\), and \(\ell=(u-d)/(\delta\rho g)\) is then determined. The real phase in \(B_\lambda(c)\) depends only on \(c,s,h\) and the fixed \(d,g\). Its normalized derivatives in \(c/C\) on the true compact interval are \(O_*(1)\), since
\[
     \frac{A g H}{d C V}\ll_*\frac{A F H}{N^2 V^2}\asymp_*1.
\]
Use a compact cutoff covering the true \(c/C\) interval and Fourier separate this real phase. The resulting mode coefficients are bounded by a common integrable envelope in the real mode, after the standard small log/Schwartz losses; the outer phase \(e(\xi c/C)\) is common to all slots. Minkowski for the **positive** \(c,\lambda\) norm permits removing this outer phase per mode. No \(u\)- or \(R\)-dependence is thereby added to the inner coefficient. The dependent restrictions on \(u,R,\ell\) can then be dropped on the upper side; \((s,d)=1,\ (s,A)=1\), the right digit/smooth caps, and \((s,c)=1\) stay where required.

Split into \(a_1=(s,h)\) (absolute gcd), \(s=a_1 q,\ h=a_1 j,\ (q,j)=1\), and \(b_1=(q,g)\). The extra condition \((c,a_1b_1)=1\) is common to each such piece and can be dropped inside its own positive square. Put \(q_0=q/b_1\), retaining \((c,q_0)=1\); the phase becomes
\[
      e_{q_0}\!\left(-A(g/b_1)j\,\overline{dc}\right).
\]
Its numerator after the fixed \(d\)-dilation is a unit modulo \(q_0\) since \(b_1=(q,g)\), \((s,A d)=1\), and \(j\) was primitive at \(q\). Preserve the exact \(\lambda=h/s\bmod d\). At each fixed \((a_1,b_1,q_0,\lambda)\), the original \(s=a_1b_1q_0\) is fixed and the residue \(h\) mod \(d\) is fixed, hence there is at most **one** actual short \(h\). This single-digit fact is needed below; it is not an arbitrary joint coefficient projection. The number of digit-denominator records on the piece, summed over \(\lambda\), is \(O_*(V H/(a_1^2 b_1))\), since \(a_1\ll H,\ b_1\mid g\) and \(H g\ll V\).

In each such positive \((c,\lambda)\)-square enlarge \(c\) to a nonnegative Schwartz band-limited weight \(\Omega(c/L_0)\ge1\) on the true interval, with \(L_0=C_1 V^2\) for a sufficiently large fixed \(C_1\). Construct it again by squaring an inverse compact bump and rescaling near \(0\); \(C\ll V^2\) on the frame. Take its Fourier support such that all nonzero frequencies for periods at most \(4V^2\) are killed exactly after rescaling. Every cross term has period dividing \([q_0,q_0']\le4V^2\), hence its weighted integer average is **exactly** \(L_0\widehat\Omega(0)\) times its finite complete mean, by Poisson. There is no requirement that the least common multiple of the *whole* denominator family be small. The rapidly decaying added \(c\) tails are included in this exact positive majorant, not suppressed after going signed.

Here is the full local mean bound. Each single slot at \(q_0\) is a bounded coefficient times the unit-padded inverse phase \(e_{q_0}(j_*\bar c)\), \(j_*\) a unit. For two slots, work by CRT over their least common multiple. If a largest local exponent \(p^e\), \(e\ge2\), appears in only one of \(q_0,q_0'\), then at fixed lower lifts the shorter slot is unchanged and the unit inverse in the longest slot varies affinely with nonzero coefficient in the last lift. Summing the \(p\) lifts gives zero; ineligible nonunit lifts are simply zero. At an unmatched prime occurring to exponent \(1\), its complete local mean is exactly \(-1/p\) because inverse permutes the units and \(j_*\) is a unit (CRT dilations do not change that). At a matched exponent the absolute local mean is at most \(1\). Thus a nonzero cross mean has \(q_0=D r,\ q_0'=D r'\), with \(r,r'\) squarefree and coprime to \(D\) (also to each other); its magnitude is at most \(1/(rr')\). This includes the modulus-one constant if needed. For fixed \(\lambda\) and coefficients \(\alpha_{\lambda,q_0}\) use the upper bound
\[
 \sum_D\left(\sum_r\frac{|\alpha_{\lambda,Dr}|}{r}\right)^2
 \ll \log(2V)\sum_{q_0}|\alpha_{\lambda,q_0}|^2\sum_{r\mid q_0}\frac1r,
\]
where enlarging the \(r\)-sum to all positive eligible integers in this absolute bound is harmless. This proves the complete mean energy bound without assuming pair coprimality or an unweighted uniform right phase. Sum over \(\lambda\) using the single-digit record count. The piece costs \(O_*(V^3 H/(a_1^2 b_1))\) in the positive \(c,\lambda\) squared norm. Summing its square roots over \(a_1\) and over the actual \(b_1\mid g\) costs only a harmonic sum and divisor factors. Thus the fixed-\((d,g)\) bound is \(O_*(V^3 H)\).

Summing \(d\asymp N\), \(g\ll F/\rho\), the normalized **squared** contribution to \(W_\rho^{\mathrm{dir}}\) is
\[
    \frac{W_{\rho,b_0=0}^{\mathrm{dir}}}{N^2 V^3}
       \ll_*\frac{H}{\rho P}.
\]
The strict positive slack remains under the original harmonic outer \(\rho\) sum, with the square root in the actual first variance. This pays the entire \(d\mid a\) sector, not only its constant companion.

## 5. Sparse dilated nonprincipal apertures

For each fixed \(u,d,\ell,g\), let \(\mathcal B\subset\mathbb F_d\) have size \(\le K\). It can depend on those outer labels, but is common to **all** \(Q,k\) and the original \(R\) sum during the reverse transform. Restrict (1) to \(a\overline Q\bmod d\in\mathcal B\); (2) then has \(\sum_{b_0\in\mathcal B}e_d(b_0(v-R))\), of magnitude at most \(K\). Its absolute contribution is bounded by \(K\) times the same genuine positive zero-channel envelope:
\[
    \frac{|W_{\rho,\mathcal B}^{\mathrm{dir}}|}{N^2V^3}
       \ll_*\frac{K H}{\rho P}.
\]
The corresponding claim for a set in *undilated* \(a\bmod d\) would require controlling the dependence on \(Q\), and is not made. Also no \(R\)-dependent selection is moved backward through the \(R\) Poisson step. Taking \(K\le A^{.105}\) gives worst exponent \(-.004480\) in this squared normalization; the zero-channel bound by itself has exponent \(-.109480\). The earlier bad \(d\mid s\) column bound has exponent \(-.274530\), before extra \(\rho\) factors. These are the exact correlated 16 corners from ecff2cf2, with logarithmic and small power losses chosen sufficiently small. Overlapping sparse sets are combined by a disjoint choice or a single union at this same exact label. The large \(b_0\ne0\) signed sum in (2) is still unestimated, and no prior independent Fourier masks are asserted to transfer.

[Finite algebra and exact corner checker](check-first-box-type-i-direct-gram-d-principal.py).
