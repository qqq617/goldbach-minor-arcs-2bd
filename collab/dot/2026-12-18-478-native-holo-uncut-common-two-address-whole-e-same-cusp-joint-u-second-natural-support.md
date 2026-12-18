# #478 clean joint-u comparison: actual smooth support of the second alias

Keep the exact [second s-full arm](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-small-alias.md) and [second s-root correction](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-root.md), after the both-completed first u-arm. This note concerns the stated smooth positive \(N_0,N_1\asymp G S U_0\) and signed \(|J|\asymp S U_0\) dyads, \(U_0=U/X,\ U\asymp\sqrt{A/(GS)},\ 0<X\ll1\), and actual bounded first-alias envelopes \(C\ll_*K\asymp|\xi|\ll_*S^3\). The other initial source restrictions, true prime labels, original smooth real modes, and each shifted unit-detector term are kept. Large first aliases induced by wide detector shifts are not cut by this result.

For each of the three exact r options put \(I=1\) or \(r\) as in the parent. The actual effective second alias length is
\[
                            V_{\mathrm{nat}}=I G S^2 .
\]
For every fixed \(\eta>0\), the whole \(|\nu|\ge A^\eta V_{\mathrm{nat}}\) tail of these exact comparisons is \(O(A^{-M})\) for any fixed target \(M\), allowing the usual sufficiently small fixed slack on the first-alias and original smooth envelopes. This is direct real Fourier decay before Kuznetsov. It does not estimate the remaining second aliases inside this length.

## 1. The exact w integral has only one fast second frequency

In all six options the signed second Poisson uses period \(k I Q\), \(Q=sN_0\), including the s-root case: there the prescribed nonzero s-residue and the N0-unit group partition Q independently. Change \(n_1=N_0/t_2+kU_0 w\), so \(J=t_2U_0 w\), \(N_1=N_0+t_2 k U_0 w\). The centering phase \(e(-\nu/(kIP))\), \(P=s t_2\), is removed by exact reciprocity with the finite k-factor. All other finite factors of the true second Poisson are independent of \(w\), including the s-root \(e_s(\xi A k\overline{r N_0^2})\), its exact Gauss decomposition if used, and either of the two r-class phases. Those phases are not treated as slowly varying weights in w; they are already constants of this real integral.

Write \(v=u/U_0\) only here for the normalized variable in the first u-Fourier transform. Before any real mode separation the second integral has an exact residual phase \(e(-\nu U_0 w/(IQ))\). For each detector class \(a'\bmod d'\), \(d'\mid A t_1t_2\), its other two variable phases are exactly
\[
        e\!\left(-\frac{\xi v}{t_2 C w}+\frac{a'U_0v}{d'}\right),
       \qquad
        e\!\left(-\frac{\xi A}{t_2 U_0 w C N_0}\right).
\]
The detector shift in the first is independent of \(w\) at fixed \(v\), regardless of the size of its representative. The coefficients controlling the w derivatives of the remaining phases are \(|\xi|/(t_2 C)\ll_*1\) and \(|\xi| A/(t_2 U_0 C N_0)\ll_* X^2\). The polynomial reciprocal \(1/w\) has bounded normalized derivatives because the signed original J dyad is compact away from zero. The two signed components of this dyad can be handled separately.

The original real weights are smooth on \(u/U_0=v\asymp1\) and the actual J dyad. The normalized labels after this change are \(N_1/(GSU_0)=N_0/(GSU_0)+(t_2/S)(k/G)w\), \(J/(Su)=t_2 w/(Sv)\), and \(H_0/(Gu)=A/(G u J)+N_0/(GJ)\); \(H_1/(Gu)\) adds \(k/G\). Their fixed derivatives in w are bounded with the original \(O_*(1)\) scales, preserving the single original \(\min(1,X)\). The positive N dyads can be localized by their smooth windows since they are away from zero. The only unit, divisibility, or J-root constraints in the n1 variable were precisely the arithmetic gates included in its finite completion. No hard cutoff on w or ν has been introduced inside this arch. Thus the differentiated real weight, at fixed v, is \(O_*(\min(1,X))\) to arbitrary fixed order, with the usual controlled fixed powers of the ratios \(K/S^3, |k|/G\) if the smooth tails have been enlarged. One can first fix the target number of derivatives, then use sufficiently small slack in those envelopes. Integration in w is over the compact J window and produces no endpoint terms.

Integration by parts against \(\nu U_0/(I Q)\) consequently gives arbitrary power decay in
\[
              1+\frac{|\nu| U_0}{I Q}\asymp
              1+\frac{|\nu|}{I G S^2}.
\]
Use ordinary polynomial absolute bounds for the finite sums and remaining labels, and the actual \(1/d'\) detector weights (their total after triangle inequality is divisor-level); a sufficiently high derivative order makes the infinite signed \(\nu\) tail negligible. This argument is valid both before and after the exact level inclusion-exclusion, since neither its coprime restrictions nor its finite Kloosterman norms depend on w. It is not obtained by a spectral projection and does not move any old-alias mask.

## 2. Consequences for the published option bands

In both second cusp geometries the true test satisfies
\[
          Z^2\asymp X^2\,\frac{K}{S^3}\,\frac{V}{I G S^2},
          \qquad V\asymp|\nu|.
\]
Hence there is no polynomially large second \(Z\) on the surviving bounded-X support. For \(X\le A^{-x}\) the surviving bound is \(Z\ll_* A^{-x}\); for \(X\asymp1\) the ordinary \(Z\asymp1\) is still possible at the genuine natural upper edge. In particular a high-\(\kappa\) or high-spectral-argument estimate cannot by itself resolve the generic natural edge. The statements below are about this actual second alias scale only.

The first-alias chapter [higher moments](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-higher-moments.md) and exact [option ledger](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-option-ledger.md) give the following conservative open intervals. Each row gives the already paid lower edge, in exponent \(\log_A V\); the upper edge is \(g+(2+i)\sigma+o(1)\), where \(i=0\) or \(1\) for \(I=1\) or \(r\). If additional proved sectors have been independently removed, the actual residual may be smaller.

| Exact second arm | I | Maaß paid through | Holomorphic/continuous paid through |
|---|---|---:|---:|
| s-full, plain s modulus | 1 | .205 | .287 |
| s-full, extra s power | 1 | .215 | .287 |
| s-root, \(s\mid\xi\) | 1 | .215 | .287 |
| s-root, \(s\nmid\xi\) | 1 | .104 | .139 |
| s-full, plain s modulus | r | .326 | .435 |
| s-full, extra s power | r | .329 | .435 |
| s-root, \(s\mid\xi\) | r | .329 | .435 |
| s-root, \(s\nmid\xi\) | r | .218 | .287 |

On the stated exact \((\sigma,g)\) envelope the natural log upper edge is in \([.322490,.323560]\) for \(I=1\), and \([.470135,.471215]\) for \(I=r\). There is no automatic universal \(\nu\ll S^3\) truncation in the r residue comparison; if a separate source happens to supply that cutoff one may of course intersect with it. The original \(\nu=0\), the independently inverse-completed first u axes, and the branch outside the stated initial source are separate. Nothing here proves cancellation on the listed nonzero ordinary intervals.
