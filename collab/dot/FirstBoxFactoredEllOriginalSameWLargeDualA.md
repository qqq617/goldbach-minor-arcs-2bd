# Large dual address divisor, with w equal and q still pooled

This is a separate GRH-conditional estimate in the positive, fixed-left-modulus version of the [q-pooled spectator norm](FirstBoxFactoredEllOriginalSpectatorQPool.md), on the genuine small-g scope \(g\le A^{.00275}\). Inside that norm, the whole input supported on the true dual divisor \(a=(B,q)\ge A^{.154}\) is small. Both q and the active products are still pooled before squaring. The untouched small-a input can therefore be used instead by the norm triangle. This does **not** bound arbitrary individual large/small signed cross sectors, and does not concern unequal w. The divisor a is from the dual B address of the [exact t-Poisson return](FirstBoxFactoredEllOriginalSameWQ.md), not the earlier primal \(\delta\).

Use the latter note's real modes, true left \(w\asymp W=N/g\), \(Q=S/b\), \(J_0=J/G\ll_* F\ll w\), \(P_*\asymp P\), local mean-subtracted \(D_p\), and disjoint right colors. Its entire exact returned \(q,w\) entry is
\[
 \frac{P_*\mu(e)}{e w Q}w_q(q/Q)
 \sum_{(B,w)=1} \mathcal W(-B/(qw))\,Z_1^*(qw,B)Z_2^*(qw,B)
      N_w^-(B)e_{P_s}(B s\overline{qw}).
\]
The factor \(q/Q\) before return was canceled only by the explicit \(1/q\) from t-Poisson and v-completion. No new \(q^{-1}\) or \(a^{-1}\) belongs in this formula.

## 1. Exact positive split and diagonal in the rational addresses

Take an a-band \(a\asymp D\gtrsim A^{.154}\). Split such bands by triangle in the original positive norm, using a smooth dyadic decomposition supported in the a-band. To implement a literal hard lower endpoint one can instead first bound the sum of the complete smooth bands above it, leaving a smooth transition at the endpoint. For a literal hard endpoint within a band, the argument below is unchanged: smooth bands in a with their exact fixed endpoint have the same GRH square-root estimate by partial summation. The scalar \(w_q(aq'/Q)\) is smoothly separated in \(\log(a/D)\) and \(\log(q'/(Q/D))\) by Fourier inversion on their fixed compact product. Mellin frequencies carry integrable polynomial derivative losses. The left cutoff and right real caps are unchanged. Any standard original divisor congruence on q here is just \((q,A)=1\) as in the original q-pooled source, and it splits exactly as \((a,A)=(q',A)=1\).

Write \(q=a q'\), \(B=a B'\), \(c'=q'w\). The transformation is a bijection of the actual integer B addresses onto
\[
 (a,w)=1,\qquad (B',c')=1,\qquad q'\asymp Q'=Q/D,\qquad
 |B'|\ll q'w.
\]
In particular \(B'/c'=B/(qw)\), the compact real cap is the same, and the entire active and spectator kernel is independent of a **except for the exact omission of any right prime dividing a**. Indeed for other p, \(B\overline{qw}=B'\overline{c'}\pmod p\). In the main sum extend those omissions away by using this last reduced expression for all a; this extension is subtracted below before norm triangle. No nonunit inverse at p is used in the extension. In the true domain the omitted terms never occurred.

At fixed \(w,\beta\in U_w\), pool jointly over **all** nodes \((q',B')\) with \(B'\equiv\beta\bmod w\) and these true primitive/real restrictions. Each q′ has \(O(1+q')=O(q')\) genuine lifts (including negative and multiple real periods), so there are \(O((Q')^2)\) nodes. Averaging over both original spectator primes and s before Schur, the kernel for two nodes is
\[
 \prod_{i=3,4}\ \sum_{\substack{p\in{\cal P}_i\\p\nmid q_1'q_2'w}}
 p\,\widehat{|D_p|}\!\left(-\Delta\,\overline{w q_1'q_2'}\right),
 \qquad \Delta=B_1'q_2'-B_2'q_1'.
\]
Here and below \(p\nmid q'w\) tests are vacuous at the remaining \(q'\ll S/A^{.154}\) and \(w\ll N\ll S\); fixed original deletions remain. Each genuine centered integer frequency k at p has
\[
       p\mid \Delta+w q_1'q_2' k,\qquad
       p|\widehat{|D_p|}(k)|\ll_*\min(K,S/(1+|k|)).
\]
If the integer on the right is nonzero, its divisor-many primes give \(O_*(S)\) after summing k, not one absolute estimate for each spectator prime pair. If it is zero, primitive numerator-denominator pairs give \(q_1'=q_2'\): cross-multiplying implies \(q_1'\mid q_2'\) and conversely. Then \(B_1'\equiv B_2'\bmod q_1'w\). At each fixed node there are only \(O(1)\) such nodes, since the original B′ interval has bounded length in units of \(q_1'w\), regardless of the chosen representative. The resonant kernel is \(O(S^2K^2)\). Thus the row and column sums of absolute kernels are bounded by
\[
             O_*(S^2(K^2+(Q')^2))=O_*(S^2K^2).
\]
For the last step \(Q'\ll S/(b A^{.154})\ll K\) uses \(K\ge\sqrt S\) with a strict scale margin. It is important that q′ was **not** Cauchy detached. The same proof without the fixed-\(\beta\) condition applies when \(Q'=O(1)\), with \(O(W)\) instead of \(O((Q')^2)\) total nodes. Since \(W\ll N\ll K^2\) this also costs \(O_*(S^2K^2)\).

## 2. Signed a-average before the square (GRH)

After the smooth q separation the left input at fixed w and \(\beta=B'\bmod w\) is
\[
         U_w(\beta)=\sum_{\substack{a\asymp D\\(a,Aw)=1}}
                               W_a(a)N_w^-(a\beta).
\]
For nonprincipal characters modulo w, the multiplier \(\sum_a W_a(a)\chi(a)\) is \(O_*(\sqrt D)\) on Dirichlet GRH. For precision, in an A-coprime split, \(\sum_{d\mid(a,A)}\mu(d)\), terms with \((d,w)>1\) vanish, and each other progression has primitive character on \(a/d\), with smooth scale \(D/d\). For the other imprimitive Euler exclusions repeat on divisors supported on primes of w outside the induced conductor. Every surviving primitive twist is nonprincipal, and Mellin inversion on the half-plane \(\Re(s)=1/2+\varepsilon\) gives \(O_*(\sqrt{D/d})\), allowing the stated mode decay and also summing the divisor factors. No residue classes whose characters could become principal are selected. For an exact interval endpoint the same bound follows from the GRH square-root estimate for character partial sums (or truncated Mellin inversion of its interval), followed by partial summation in the smooth factor. The q/a reciprocity phase is already on the reduced period and imposes no extra a conditions.

By the exact normalized multiplicative Parseval on \(U_w\), together with ordinary additive Parseval and the true nonzero n span \(O(J_0)\ll w\),
\[
 \sum_{\beta\in U_w}|U_w(\beta)|^2
 \ll_* D wJ_0+\phi(w)^{-1}D^2|\lambda_{\rm prin}|^2
 \ll_* D wJ_0 .
\]
Here \(\lambda_{\rm prin}=\sum_\beta N_w^-(\beta)=O_*(J_0)\) by the Ramanujan divisor estimate on nonzero n. The relative extra term is \(O_*(D J_0/w^2)\ll1\), since \(D\ll Q\le S\), \(J_0\ll_*F\), \(w\gg N A^{-.00275}\). Using Fourier-\(L^1\) integration in the separated a/q′ mode before squaring gives the same bounds for the original cap.

At each w now use Cauchy in \(\beta\) with this same left norm, and apply the jointly pooled spectator Schur calculation above to the entire right \((q',B')\) sum there. On the right global sum in w the two corrected active factors cost at most
\[
      \ll_* S^2\bigl((Q'W)^2+SK\bigr)SK.
\]
This is one \(O_*(S)\) pointwise factor and one original [#573 m=1](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/573-even-moments-for-integer-denominators.md) at \(c'=q'w\), \(B'\) primitive with \(O(1)\) real lift periods. Composite q′,w need not be coprime. Only divisor-many preimages \((w,q')\) of a level \(c'\) occur; take the exact units and then a positive upper bound. Each true Haar correction is \(O_*(K)\) by the nonzero B′ prime divisor bound, and contributes \(\ll_* (Q'W)^2K^2\) to the m=1 norm. The main table's reciprocity test uses the same real \(B'/c'\) cap; it is separated by the fixed smooth modes exactly as in the t-return note. Thus the variance on the extended main input is
\[
 \ll_*\frac{P^2 J_0 W S^4K^4}{e^2}
             \left[\frac{S}{KD}+ \frac{Db^2g^2}{N^2}\right].
\]
The two bracketed terms are strictly below 1 throughout the genuine domain. In the second term \(D\ll Q=S/b\) is essential. In the first the worst exponent is \(\sigma/2-.154\le-.0039075\).

## 3. Exact top-band prime corrections

A right prime dividing a is possible only for \(D\asymp S,\ b=O(1),\ q'=O(1)\), with exactly one such prime in the four disjoint colors: \(a\ll S<S^2\). Subtract the forbidden inputs as a disjoint sum over its color. A prime forced by a cannot belong to more than one color, and there is no second forbidden prime. Below are two different norm estimates for these exact subtracted inputs, not a signed deletion by a positivity assumption.

* **Spectator deletion, color 3 or 4.** At fixed \(P_s\) the marked p is fixed, and there are \(O(1)\) a (and \(O(1)\) q′): \(a/p=O(1)\). Cauchy over these and then in B′ uses \(\sum_{\beta\in U_w}|N_w^-(a\beta)|^2\ll_*wJ_0\) with a true w-unit. There are \(O(1)\) B′ lifts per \(\beta\) at these q′. The spectator mass is \(\sum_{P_s,s}|E_{P_s}(s)|\ll S^2K^2\), and active tables are independent of that spectator prime. The same #573 m=1/pointwise bound for the two active factors gives \(\ll_* S^2(W^2+SK)SK\), with \(W^2\gg SK\). Summing w accordingly, the correction variance is
\[
       \ll_* P^2 J_0 W S^5K^3/(e^2 Q^2).
\]
This estimate does not take an inverse of the deleted a at its spectator prime; it uses the auxiliary reduced expression for the term being subtracted.

* **Active deletion, color 1 or 2.** Write \(a=p\,v\), \(v=O(1)\), with its unique marked prime; its one deleted active factor is \(p\widehat D_p(-B'\overline{c'})=O(K)\), not the full active table. The opposite active and both spectator colors are unchanged, so at fixed \(w,q',B'\) they are independent of the a-sum of the deleted factor times \(N_w^-(aB')\). The corrected digit/Gauss sum over a has square at most \(O_*(S^2 K^2 J_0)\): at fixed primitive B′, complete residues of a with multiplicity \(O(1+S/w)\), using \(\sum_\beta|N_w^-(\beta)|^2\ll_* wJ_0\), then Cauchy with \(O(SK^2)\) for the deleted factors. Use the **whole-w, all-\(\beta\) spectator Schur** from §1 at \(q'=O(1)\). Taking that Schur bound before Cauchy in \(\beta\) avoids an extra W factor. Now only the opposite active #573 m=1 norm \(\ll_*(W^2+SK)SK\) is needed. This gives
\[
       \ll_* P^2 J_0 S^5K^5/(e^2 Q^2).
\]
Both arguments retain the actual fixed \(A,b\) prime exclusions and keep \((a q',A)=1\); other genuine dyadic tests are bounded in the positive sums. The smooth factors of the deleted cases are kept as bounded common real modes or inside the indicated a-Cauchy. Those estimates hold for each signed correction individually, so norm triangle accounts for all four.

## 4. Normalization and precise remainder

Relative to \(P^2 J_0 W S^4 K^4/e^2\), the two deletion variance ratios are respectively \(S/(Q^2 K)\) and \(SK/(W Q^2)\), both strictly tiny even if the true \(b=O(1)\) on their support is not used. Restoring \(QSK\) from the pooled-q front, taking the square root and normalizing by \(C^2(SK)^2\) gives exactly the same admissible envelope as the same-q,w diagonal note,
\[
  \ll_* \frac{K\sqrt W}{b e N\sqrt{F G}}.
\]
Its worst exponent \(\sigma/2+3q_*/2-1\le-.0061575\) is actually below the required \(-.0054\), and the \(b^{-1}\) factor permits even unweighted accumulation over b. This result is inside a positive same-w sample with q pooled. It controls the stated large-a **input vector**. After a norm triangle the small-a input remains as a single unresolved vector, not as an assertion that all signed large/small intersections were paid. Nothing was enlarged/restricted on a previously bounded unequal-w, response or primal-\(\delta\) sector.