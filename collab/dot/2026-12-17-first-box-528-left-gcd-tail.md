# Exact large left gcd in the varying-factor #528 chart

Status: a strict slice of the **true offzero first-variance comparison** in d7bdb2d2 §3. The signed complete period, low mixed terms and same-\(U\) term are outside this slice and are handled by the same first-variance ledger, not by this cutoff. The small-gcd spectral comparison is separate.

Use all actual gates and notation of d7bdb2d2 §3, with \(b=(U_1,U_2)\), \(\rho=(x,c)\) and \(\mathcal L=\ell\delta sR\). There is a stronger exact local identity than the bound used in the original proof:
\[
 \ell\delta\,x
 = A \ell\delta g' w+uR\ell\delta J_0
 \equiv A \ell\delta g'w-u m'_0
 \equiv -A \pmod b .
\]
Here \(uR\ell\delta J_0\equiv-u m'_0\pmod b\) by the definition of \(J_0\), and \(u m'_0=A(1+\ell\delta g' s i)\) with \(s i\equiv w\pmod b\). This does not divide by \(u\) at \(b\), and makes no \((b,u)=1\) assumption. As \((A\ell\delta,b)=1\), \(x\) is a unit modulo \(b\). Since \(x\equiv A g'\bar d\pmod{uR}\), \((A,uR)=1\), and \((g',u)=1\), it follows literally that
\[
                       (x,c)=(g',R).                              \tag{1}
\]
This is compatible with the exact phase and modes before any absolute rearrangement.

Restrict the original offzero linear comparison to actual \(b\ge G_0\). At a fixed \(b,U_1,U_2\), there are only divisor-level possible \(g\mid U_1-U_2\) and \(\rho\mid g'\), including for composite right \(R\). In the shell \(\rho\asymp B\), (1) forces \(R\) to be a multiple of the **entire** \(\rho\). As \(B\ll F\ll S/\delta\), it has \(O(S/B)\) possibilities (one can retain \(\delta\) in the denominator). Therefore the total sample size in the shell is
\[
 \ll_* \sum_{G_0\le b\ll F}\left(\frac Nb\right)^2\frac S B
           \ll_* \frac{N^2 S}{B G_0}.                              \tag{2}
\]
For fixed \(b\) the \(U_i/b\) integer intervals have \(\asymp N/b\) possible entries up to bounded constants, not independent new \(b\)-weights. The \(\rho\)-dyad's divisor count is spent at the actual pair \(U_1,U_2\) before any right sum. The d7bdb2d2 injection and mode proof is unchanged, and the fixed-\(\rho\) #573 right moment is a positive enlargement. Summing it over \(\rho\asymp B\) costs exactly \(O_*((N^2S^2/B+B S^3H)(SH)^2)\), while the sample bound (2) already covers the **whole dyad**. Hölder in the original \(N^2S^2\) linear units consequently gives
\[
 \left(\frac{|\mathcal R_{b\ge G_0,\ \rho\asymp B}|}{N^2 S^2}\right)^4
 \ll_*G_0^{-3}
      \left(\frac{H^2}{B^4 S}+\frac{H^3}{B^2 N^2}\right).            \tag{3}
\]
The first Cauchy's \(M/(PS^2)\) factor and actual modes remain unchanged. No saving is asserted for \(b<G_0\) by this argument.

For the same actual left Vaughan \(a\)-row the following are exact rational corner bounds on the **large-\(b\) slice only**. Here \(\omega_{\max}\) is the top of \([.003200,\omega_{\max}]\), and \(G_0=A^\eta\).
\[
\begin{array}{c|c|r|r}
 \omega_{\max}&\eta&\max(2h-\sigma-3\eta)&\max(3h-2\nu-3\eta)\\ \hline
 .042700&.010300&-.000165&-.139945\\
 .046750&.013000&-.000165&-.143995
\end{array}
\]
The inherited first-period and mixed phase conditions still hold on the larger row: \(f\ge.000090,\ f\le.044535,\ \nu+\sigma\le.607035<2/3,\ h\le.169535<\sigma\); \(S\sqrt{NS}/M\) has strictly negative relative exponent \(1.5(\nu+\sigma)-1\). These are not bounds on the untruncated rows without a separate proof for small \(b\).

[Exact finite and rational corner checker](check-first-box-528-split-left-gcd.py).
