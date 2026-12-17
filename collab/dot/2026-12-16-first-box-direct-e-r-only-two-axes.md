# First box: two paid axes in the actual right-completed inverse-row comparison

This is a partial estimate for the original direct linear pairing, not a Schatten/D8 bound. It concerns one particular positive comparison, completing the **right physical** coordinate but retaining the actual short left inverse rows. Within it, the estimates below are for signed four-distinct terms, not monotonic enlargements of those terms.

Use the first-box scales \(N,P,S,H,V=S/H,C=NS\) and \(\mathcal D=N^2S^3\) of exact baseline [534](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/534-the-unique-short-direction-in-the-first-box.md), coterminal with [574](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/574-removing-repeated-sample-columns.md). Here \(u\asymp N,r\asymp S\) remain the original primes, \((ur,A)=1\). A fixed nonnegative bounded smooth short \(\ell\)-cap is chosen in the original positive row comparison and covers all true labels; the signed \(u\)-unit mean is subtracted **after** this operation. Complete physical grid \(X=r x+u y\bmod ur\), so the true row is
\[
 x=-A\overline{r\ell}\pmod u .
\]
This is the scaled \(x\), not the literal residue \(X\bmod u\). Right completion in \(y\) gives a sufficient Frobenius estimate at threshold \(\mathcal D^2/(CN)=N^2S^5\): true noncolliding \(E^\circ\) is supported on those rows and has squared mass \(O(CN)\). Projection onto the right units, or subtracting its constant row, is not needed for this upper comparison. If a \(u\)-unit mean is used, it is on the same original \(\ell\)-cap; the paid axes below are valid for either the raw row or its signed center. These axes do not pay the ordinary full right-completed Frobenius norm.

## Exact distinct-four transform

Keep the full integer angular lifts \(d,e\) in this comparison. Caps are the original high-pass hats \(\Phi_v\), with \(\Phi_v(0)=0\) and effective short scales \(H,H_0=H A^{-.0027}\); \(G_v=\widehat\Phi_v(-\,\cdot)\), Fourier convention \(e(-t\xi)\). Thus a uniform tail is \(J_L(t)=(1+|t|)^{-L}+\alpha(1+\alpha|t|)^{-L}\), \(\alpha=H_0/H\), up to bounded original modes. Prime weights remain the original common separable modes. For genuinely distinct \(p,q,p',q'\) impose \((ur,pqp'q')=1\). Put \(D=pq,D'=p'q'\), \(M=p q q'\).

The exact single corner is
\[
 F_{d,p,q,c}(X)=\frac Hq\sum_n W_d(n/(Hq))e_c(nX\bar D)e_q(nd\bar p),\qquad
 W_d(s)=\int G_p(t)\overline{G_q((pt-Hd)/q)}e(-st)\,dt .
\]
Completion only in \(y\bmod r\) matches \(nD'-mD=r a\), not \(ur a\). It leaves \(e_u(x r a\overline{D D'})\). Substituting \(m\) and completing \(n\bmod pq\) at signed frequency \(h\) gives
\[
 \Omega_{h,d,e}(\xi)=\int W_d(s)\overline{W'_e((p'/p)s-\xi)}e(-hHs/p)\,ds ,
 \qquad \xi=\frac{ra}{HM}.
\]
Indeed \(n_0=r a\overline{D'}\bmod D\), \(m=-r a\bar D\bmod q'\). The right phase becomes \(e_M(r a R\bar p')\), \(R=(h,h+d,e)\) at \(p,q,q'\). Together with the untouched \(u\)-phase, \(a\)-Poisson modulo \(uM\) has frequency \(\nu\) satisfying
\[
 B=p'\nu\equiv u r R_v\pmod v \quad (v=p,q,q'),\qquad B\equiv x r\pmod u .
\]
Its prefactor is exactly \((r H^2/(q q'))(H/p)(HM/r)=H^4\). The arguments \(u\) and \(r\) in the right congruence are both essential. The \(\xi\)-Fourier transform evaluates \(t'=H\nu/(ur)\): in the \(s\)-integral \(t=(p'/p)t'-Hh/p\), and the residual \(\xi\)-phase is \(e(-\xi t')\). In particular no additional \(t'\)-integration or \(u^{-1}\) factor survives.

Sum \(h,h+d,e\) independently over \(\mathbb Z\), which requires that both \(d,e\) sums are complete. The right table of a color \(v\), before its assigned conjugation, is
\[
 L_v(b;\theta)=\sum_{\lambda\equiv b\ (v)}
                      G_v(H(\theta-\lambda)/v),\quad
 b=B\overline{ur}(v),\quad \theta=B/(ur).
\]
The spectator factor is \(\overline G_{p'}(H B/(ur p'))\). The exact Fourier form of \(L_v\) is
\[
 L_v(b;\theta)=\frac1H\sum_{a\ne0}\Phi_v(a/H)
                                    e_v(a(\theta-b)),
\]
where the expression denotes \(e(a(\theta-b)/v)\) for real \(\theta\). This follows by one-dimensional Poisson with \(G_v=\int\Phi_v(z)e(tz)\,dz\); the zero is truly zero. Its finite slope mean is zero, with infinity set to zero. Conjugations throughout follow the original two corner factors. The left weight is
\[
 R_u(B)=\sum_{\ell}\nu_\ell\,\mathbf1_{\ell B\equiv-A\ (u)},\qquad
 R_u^\circ(B)=R_u(B)-\mathbf1_{u\nmid B}\frac{P_\nu}{u-1},
 \qquad P_\nu=\sum_\ell\nu_\ell\ll P .
\]
Thus \(B=0\bmod u\) is inactive in either case, in particular \(B=0\) is absent. The absence here is an exact left Fourier gate, not a physical \(X=0\) subtraction. At every step \(r\) is the same true prime.

This formula applies to the all-lift comparison. It is not a claim that a restriction \(d,e\ne0\) can be inserted into the three independent \(\lambda\) sums. If such angular deletions are separately used on the original linear sample, they are independent estimates.

## Axis 1: \(r\mid\nu\)

Take \(\nu=r m\) and \(z=p'm=B/r\). It is nonzero and \(u\nmid z\). The right table arguments become \(z/u\), with true slope modulo \(v\), and the true left class is \(\ell z\equiv-A\bar r(u)\). The spectator is \(G_{p'}(Hz/(up'))\). Thus \(|z|\ll A^\epsilon N V\) on a suitable effective window; longer windows from the mixed hat are treated on their true \(A^{.0027}\) breadth below. For each fixed \(u,r\), over a box \(|z|\ll N V L\), the raw left weight and the same-weight positive baseline together have mass \(O(P V L)\) because \(\ell\) is unit and each class is unique; here \(L\ge1\) is a real width factor. Given \(z\ne0\), the sum over \(p'\mid z\) is divisor-level. Retain the prime exclusion \(p'\nmid ur\) and other true exclusions. Put the four marks in disjoint color supports via expectation to enforce distinctness; the argument is uniform for any realized colors.

For the full high-pass, a radius \(L\) dyadic window \(z/u=O(VL)\) and each true color satisfy
\[
 \sum_{v}|L_v(z/u\bmod v;z/u)|\ll A^\epsilon V.
\]
To see the uniformity for mixed hats, truncate \(\lambda\) at distance \(\ll VL_1\) from \(z/u\) for each of the two cap widths \(L_1=1,\alpha^{-1}\), with dyadic decaying tails. The short branch has bounded height and \(O(V)\) possible \(\lambda\); the long branch has height \(O(\alpha)\) and \(O(V/\alpha)\) possible \(\lambda\). For each \(\lambda\), \(v\mid z-u\lambda\ne0\), so at most divisor-level primes contribute. The arch spectator has the same two scales and heights: \(\sum_{L\ {\rm dyadic}} L\sup_{z/u\asymp VL}|G_{p'}(Hz/(up'))|\ll1\), uniformly in \(p'\). The \(L\) in the left count is therefore canceled by the true spectator amplitude, with no \(H/H_0\) cost. All labels have polynomial height; very far tails are arbitrarily small. Consequently both the actual axis and its signed centered version in the four-distinct expansion are \(O(A^\epsilon H^4 S \cdot NPV\cdot V^3)=O(A^\epsilon NPS^5)\). Relative to \(N^2S^5\), the cost is \(P/N\), exponent at most \(-.027340\).

## Axis 2: at least one multiplicative finite-slope axis

For each right local table use the exact split
\[
 A_v(b;\theta)=L_v(0;\theta)\frac v{v-1}
                                (\mathbf1_{b=0}-1/v),\qquad
 P_v=L_v-A_v .
\]
Then \(P_v(0)=0\) and \(P_v\) has zero mean on the true unit classes. On the actual nonzero integer \(B\), an aggregate \(A\)-leg is pointwise \(O(A^\epsilon)\): \(\sum_v|1_{v\mid B}-1/v|\) over the true right primes is bounded by divisor-level plus \(\sum_{v\asymp S}1/v=O(1)\). This also uses the uniform bound for \(L_v(0;\theta)\), true on every effective angular width since \(V/\alpha\ll S\) and the long branch has height \(\alpha\). In a signed distinct-four contribution introduce one four-color selector (expectation with a fixed multiplier), pull \(p'\mid B\) at divisor-level, take one \(A\)-leg by this pointwise bound, and use Cauchy for the two remaining aggregate legs under \(R_u+\rho_u\), \(\rho_u=\mathbf1_{u\nmid B}P_\nu/(u-1)\). For \(P\)-legs use \(P=L-A\); the same weighted \(L^2\) follows. The union with Axis 1 is exact by partition into \(r\mid\nu\) and \(r\nmid\nu\) first. There is no need for a signed claim about intersections of nonlocal masks: each \(A/P\) expansion is taken only inside \(r\nmid\nu\), and before the positive weighted \(L^2\) one may enlarge that subset. Since \(r\) is prime and \(p'\nmid r\), \(r\mid\nu\iff r\mid B\) independently of the summed \(p'\).

For clarity, the weighted \(L^2\) uses the actual common coefficient modes of \(T_v=H L_v\). At fixed prime \(r\), with \(X\asymp NSV\), apply the per-\(\beta\) Bessel argument of the first-box long-representative weighted one-color moment with \(\beta=r\) and \(C_*=-A\). In short: after the positive mean/center split, the mean in the full integer \(B\) window is \(O((P/N)N X S H)\) for \(T_v\), because \(X/S^2=N/H\) is a fixed positive power and the primitive additive phase is exactly zero only at \(p=q,a=a'\). For the centered different-prime terms, \(Q=pq\), \(\nu_1\sim H\), \(\nu_1 r=a q-b p\) is a strict equality after Poisson in \(B\) modulo \(u\). Since \(r\asymp S\), each \(Q,\nu_1\) determines the two short digits for each ordering, and the total number of labels is \(O(SH^2)\) at fixed \(r\): fix \(p,a\), use \(d=(a,r)\) (here \(d=1\) for prime \(r>H\)), then \(d\mid b\) and \(q\bmod r/d\) is fixed. Right \(\ell^2\) is \(O(\sqrt S H)\). The centered left Fourier factor in \(Q\bmod u\) has mean zero and mean square \(O(P)\) uniformly in the real arch modes; its additive zero vanishes exactly. The positive \(Q\)-box has width \(S^2\gg N^2\); distinct true \(u,u'\) have a full joint period, whose zero mean kills the main term, and a smooth enlargement gives arbitrary power-decaying alias tails. The left norm is \(O(S\sqrt{HNP})\), and the prefactor is \(X/N\). The relative error to \(N X S H\) is \(\sqrt{H S P/N^3}\), exponent at most \(-.0773575\). Equal-prime center is zero at its zero Poisson frequency and otherwise a negligible tail since \(up/X\ll1\).

For the real arch, it suffices to take a positive smooth envelope in \(B/(X L)\) on each spectator dyadic width \(L\), after pulling \(p'\mid B\) by the divisor bound. The one-color \(L^2\) proof can retain the **exact** real digit modulation, without any angular separation cost. Relabel digits \(a\mapsto-a\) in the display for \(L_v\) and absorb the change \(\Phi_v(t)\mapsto\Phi_v(-t)\) into the fixed cap. Suppose the pair digit numerator is \(n=a q-b p\), and the phase on the true \(B\) variable is
\[
 e_Q(b_0 B)e(-n B/(urQ)),\qquad
 b_0\equiv n\overline{ur}\ (Q),\qquad
 w=(ur b_0-n)/Q\in\mathbb Z .
\]
The same formula holds with \(Q=p,\ n=a-b\) on a shared-prime pair. This phase is exactly \(e(Bw/(ur))\). The centered Poisson on a fixed \(u\)-class is then supported, up to arbitrary power-decaying tails, on \(r\mid w\) because \(X L/(ur)\asymp V L\). This is exactly \(r\mid n\); when \(\nu_1=n/r\), the zero real arch equals the common integral and the residual phase is \(e_u(-\nu_1 B\bar Q)\). The full-integer mean is similarly supported on \(ur\mid w\), equivalent to \(u\mid \nu_1\) as well, giving only the true diagonal by \(|\nu_1|\ll H<u\). This shows the stated weighted estimate \(O((P/N)N X L S H)\) at radius \(X L\), with unchanged cap coefficients and with the same error ratio, since the extent in \(\nu_1\) remains \(O(H)\). The true spectator cap, whose height at width \(L=\alpha^{-1}\) is \(O(\alpha)\), pays the factor \(L\), as in Axis 1. This also handles both cap scales and smooth tails directly.

Divide the two one-color \(L^2\) estimates by \(H^2\), sum over \(r\), and apply Cauchy. The error in the left centered mean is strictly smaller than \(P/N\). The total signed four-distinct axis bound is
\[
 \ll A^\epsilon H^4 \frac{P}{N} C^2 V^2
     = A^\epsilon P N S^4 H^2.
\]
Relative to the direct \(N^2S^5\) threshold it is \((P/N)H^2/S\), max exponent \(-.022450\) at the exact joint corners. All terms with more than one selected axis are covered by the same bound. The three \(P_v\) terms with \(r\nmid\nu\) remain open. The estimates do not imply the full left-row comparison, the original first-box inequality, or D8.


[Exact CRT and real modulation checks, finite Gaussian checks, and exact corners](check-direct-E-R-only-two-axes.py).
