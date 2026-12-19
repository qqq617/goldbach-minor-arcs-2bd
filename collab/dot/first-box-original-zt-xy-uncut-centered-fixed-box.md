# Original ZT/XY: uncut centered fixed-box comparison by a two-form sieve

**Scope.** An independent original **uncut linear** comparison on a single common compact product-scale box of the \(ZT/XY\) allocation, with raw \(c=DV\) and the actual \(e=jP_0\) weight. It estimates the entire prescribed \(D_{ce}\) on that box, including its complete unit center, with size \(O(A(\log\log(3A))^{O(1)}/\log(2A))\). No selected high Fourier term is estimated by this result. Arbitrary separate physical-scale shell sums, additional e-dependent joint profiles, and the generic signed covariance remain outside its scope.

## 1. Original weight placement and q pullback

Use the actual \(U=ZT,\ m=XY,\ c=DV\) with \(U\asymp N,\ m\asymp M,\ c\asymp C,\ NM\asymp A\); the left intervals stay in their fixed positive exponent bands and both T types are allowed. Put \(n=Um\) and \(Q\asymp A/C\). The fixed box has true compact positive \(n/A\) and \((A-n)/A\) endpoint scales, so \(q=(A-n)/c\), when integral, lies in an enclosing \(q\asymp Q\). In particular \(N/Q\ge A^{.089850-o(1)}\). An optional bounded common q window is \(W_0((A-n)/(cQ))\) on the original **whole centered expression**, on the same real arguments when \(c\nmid A-n\) in the harmonic term. Alternatively take it to be one on the complete box. This window and all other common endpoint masks or bounded joint profiles used here are independent of \(e\); they remain exact, and can be bounded in absolute value *after* recombining the e sum. No delicate real Fourier separation is needed for such a common mask.

The genuine left total logarithm is written as a finite sum of single-factor logarithms, with placements \(\ell_U,\ell_m\in\{0,1\}\), \(\ell_U+\ell_m\le1\); the true right logarithm \(\log(DV)\) belongs to \(c=DV\). Each coefficient has bounded original factorization multiplicity. Let \(p=P_0\); its row has \((p,A)=1\), a fixed positive exponent band, \(|\beta_p|\ll1\) and the actual short \(j\)-interval/independent bounded-variation profile \(g_p(j)\), uniformly bounded in variation. In particular the original \(e=jp\) window, for each true p, is an actual interval on j; intersect it with the true fixed cell and keep all initial integer endpoints. We require this **common** e profile as in the [pooled raw fixed-box comparison]; if an earlier real mode decomposition is used, the integrated relevant profile norms must be bounded here as in that comparison. The original sign is \(\mu(e)=-\mu(j)\) since \(j<p\). The original \((e,A)=1\) must be kept, including in the center; no profile of e depending on an inside \(U,m,c\) label is slipped through a regrouping.

## 2. Direct hit bound by two genuine affine forms

On a hit \(ce\mid A-n\), the actual \(q=(A-n)/c\) is positive, integer and prime to \(A\) since \(n\) is \(A\)-unit. Sum e first, before taking moduli of weights. Because \((j,p)=1\), \(e\mid q\) means \(p\mid q\) and \(j\mid q/p\). The original \((j,A)=1\) is automatic in this hit q array. The resulting weight \(w(q)\), including \(W_0(q/Q)\), is exactly (1) of the [pooled raw fixed-box comparison], up to the original common overall sign. Its proved \(O(Q)\) squared norm, and the log-bounded q interval size, give \(\sum_{q\asymp Q}|w(q)|\ll Q\). Nothing about a conditional q covariance is used.

Fix one such q and one genuine \(m\). If there is an actual row, \((q,m)\mid A\) by \(Um+qc=A\), so \((q,A)=1\) makes \((q,m)=1\). There is a fixed solution \(U_0 m+q c_0=A\). The genuine parameter branch is
\[
                         U=U_0+q k,\qquad c=c_0-m k ,
\]
for k in the compact intersection of the two physical dyads. Its integer interval length is \(O(N/Q)\), of fixed positive-power scale as an upper enclosure including its endpoint. Both actual \(U=ZT\) and actual \(c=DV\) are rough at a fixed small power, by the genuine prime-factor scales. At each prime \(p'\nmid 2Aqm\) the two affine forms have different roots modulo \(p'\), since equality of those roots would imply \(p'\mid U_0m+qc_0=A\). Therefore an elementary Selberg sieve of dimension two gives uniformly
\[
 \#\{k\text{ with both actual rough supports}\}
                  \ll \frac{N/Q}{L^2}(\log(2L))^{O(1)},
 \qquad L=\log(2A).                                             \tag{2}
\]
Here is the exact coefficient and endpoint verification. Let \(K=2Aqm\), use squarefree divisors supported on primes not dividing \(K\), and set \(\rho(d)=2^{\omega(d)}/d\). The residue count for \(d\mid Uc\) is exactly \(2^{\omega(d)}\), by CRT. Put \(R=A^{.001000}\), \(F(d)=\prod_{p'\mid d}(p'-2)/2\) on this squarefree support,
\[
        G=\sum_{\substack{r\le R\\(r,K)=1}} \frac{\mu^2(r)}{F(r)},
        \qquad y_r=\frac{\mu(r)}{G F(r)},\qquad
        \lambda_d\rho(d)=\sum_{\substack{d\mid r\\r\le R}}\mu(r/d)y_r .
\]
All permitted squarefree products are understood here. The nonnegative square \((\sum_{d\mid Uc}\lambda_d)^2\) equals one on the two true rough supports. Indeed \(\lambda_1=1\) and the selected primes at level \(R\) divide neither actual factorized integer. The exact zero main follows from
\(\rho([d,e])=\rho(d)\rho(e)/\rho((d,e))\), with
\(1/\rho((d,e))=\sum_{r\mid(d,e)}F(r)\).
It is \(\sum F(r)y_r^2=1/G\). The integer endpoint error is at most
\(\sum_{d,e}|\lambda_d\lambda_e|\,2^{\omega([d,e])}\ll R^{10}\) using \(|\lambda_d|\le R^3\) and \([d,e]\le R^2\), a fixed-power negligible error relative to \(N/Q\).

For the mean, \(1/F(d)\ge 2^{\omega(d)}/d\). The unrestricted sum of \(\mu^2(d)2^{\omega(d)}/d\) up to \(R\) is \(\gg(\log R)^2\): convolve \(\tau\) with the Euler correction whose local factor is \((1+2z)(1-z)^2=1-3z^2+2z^3\); the absolute weighted \(1/n\) sum of the correction converges and its product at \(z=1/p'\) is positive. The elementary \(\sum_{n\le R}\tau(n)/n\sim(\log R)^2/2\) and dominated convergence give the claim. Splitting each unrestricted squarefree d into its part supported on \(K\) and its coprime part loses at most
\(\prod_{p'\mid K}(1+2/p')\ll(\log(2L))^{O(1)}\), since \(K=A^{O(1)}\). This proves the required lower bound for \(G\) and hence (2). No independence of primality in these two affine forms has been assumed.

There are \(O(M/L)\) possible actual \(m=XY\) labels: at fixed X use the elementary prime upper bound on the real Y product interval, then sum the reciprocal of actual X in its fixed positive exponent band. A true \(U\) or \(c\) has bounded indexed multiplicity. Thus, after the original right logarithm and at most one original left logarithm,
\[
       |T_{\mathrm{hit}}|
          \ll L^2\cdot Q\cdot(M/L)\cdot
                     \frac{N/Q}{L^2} (\log(2L))^{O(1)}
          \ll \frac{A}{L}(\log(2L))^{O(1)} .                    \tag{3}
\]
This is a direct bound on the whole uncut raw hit in the common physical box; it does not use either of the separately bounded angular-band tests.

## 3. Exact full harmonic center on the same box

On genuine labels \((n,e)=(c,e)=1\) automatically because the entire \(e\le A^{1/16+o(1)}\) is smaller than every actual left prime and both actual D,V. This does **not** drop \((n,c)=1\), which is retained exactly. Consequently
\[
      \frac{\mathbf1_{(n,ce)=1}}{\varphi(ce)}
                   =\frac{\mathbf1_{(n,c)=1}}
                          {\varphi(c)\varphi(e)} .
\]
The e-independent original profile, including the same real q-window pullback if present, therefore leaves in the center exactly the signed scalar
\[
       -\sum_{p\ \mathrm{actual}}\frac{\beta_p}{p-1}
               \sum_{\substack{j\\(j,A)=1}}\frac{\mu(j)g_p(j)}{\varphi(j)}.
                                                               \tag{4}
\]
The \(j\)-unit gate is **not** removed in this sum, since the center q need not be an integer. The equality uses true \(p>j\), and \((p,A)=1\) remains in the actual external p labels.

For uniformity in the \(A\)-unit condition, the function \(\mu(j)1_{(j,A)=1}/\varphi(j)\) is the Dirichlet convolution of \(\mu(n)/n\) with a multiplicative \(h_A\). For a prime \(r\nmid A\), its local coefficient is
\(h_A(r^k)=-1/[r^k(r-1)]\), \(k\ge1\), from the ratio
\((1-z/(r-1))/(1-z/r)\).
For \(r\mid A\) it is \(h_A(r^k)=r^{-k}\). Thus
\(\sum_n|h_A(n)|\ll\prod_{r\mid A}(1-1/r)^{-1}\ll(\log(2L))^{O(1)}\).
Also \(\sum_{n\le x}\mu(n)/n=O(1)\) uniformly, by the elementary identity
\(\sum_{n\le x}\mu(n)\lfloor x/n\rfloor=1\) and the bounded floor error per term. It follows by convolution and bounded-variation partial summation that the inner sum in (4) is \(O((\log(2L))^{O(1)})\), uniformly in p and the true j endpoints. Summing \(1/(p-1)\) over the true positive-exponent prime band stays bounded.

Finally the actual physical left weighted count is \(O(NM/L)\): each independent prime product dyad has \(O(N/L)\) or \(O(M/L)\) labels by counting the last prime and summing harmonic weights over the earlier fixed positive exponent bands, and there is only the single original left logarithm. The genuine \(DV\) product dyad has \(\sum |B(c)|/\varphi(c)\ll1\) by its true prime count and \(\varphi(DV)\asymp DV\). Bound the remaining bounded common masks and \(\mathbf1_{(n,c)=1}\) in modulus only at this final absolute estimate. This proves the center counterpart of (3). The result is a whole uncut fixed-box contribution with exact original sign and full center; there is no estimate of a high angular projector of that box, or of the unpooled sum of physical boxes with moving \(N,C\).

[pooled raw fixed-box comparison]: first-box-original-zt-xy-pooled-p0-fixed-box-log.md

[Finite checker](check-first-box-original-zt-xy-uncut-centered-fixed-box.py): 2,317 two-form CRT boxes, 2,072 uniform center convolution rows, and 1,931 exact original full-center factorizations. It does not test the analytic mean-square or sieve bounds.
