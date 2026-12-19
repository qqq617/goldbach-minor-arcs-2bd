# Small actual determinants in the whole ambient projective dual

**Scope.** In [the exact whole unfolded projective dual], keep the coprime \(q,q'\) cross and its literal nonzero integer determinant \(\Delta=\kappa q'-\kappa'q\). The whole divisor kernel (all additive conductors, all paired Gaussian scales) on \(0<|\Delta|\le A^{.785000}\) is strictly small at the ambient sufficient-bound scale. This is independent of the large-determinant low-conductor and adaptive Gaussian comparisons and is **not** a cut in an old signed \(h,a,n,v\) table.

Use the same actual common real modes, \(I=S_i,\ q,q'\asymp Q=I^2,\ K=HI,\ V\asymp Q/K,\ C=NS_o\), and \(X=qq'/(CV),Y=C\). For true nonzero \(\Delta\) the exact paired Gaussian divisor sum is \(O_*(1)\): the individual real functions are uniformly bounded and the number of actual divisors is \(\tau(|\Delta|)\). Keep the exact \(CV\) dual scalar.

## 1. An elementary inner subcase

At fixed actual \(q,\kappa,\Delta\), the true \((\kappa,q)=1\) gives one residue \(q'\equiv\Delta\bar\kappa\bmod q\). The actual \(q'\) dyad has length \(O(q)\), so there are only boundedly many such \(q'\); then \(\kappa'=(\kappa q'-\Delta)/q\) is determined as an integer, with the original signed caps and actual \(h\)-pair multiplicity. This gives \(O_*(I^2H^2L)\) pairs for \(|\Delta|\le L\).

For the entire paired Gaussian mixture, \(\widetilde W(0,0)=0\), both first derivatives vanish by evenness, and its Hessian is bounded: at scale \(a=2^j\) the normalized functions contribute \(O(a^2)\) to the Hessian times the actual coefficient \(a^{-11}\). For \(0<|\Delta|\le A^{.615000}\) both positive divisors are at most \(|\Delta|\), while \(\min(X,Y)\gg_* A^{.619670}\). Thus the full divisor sum has additional factor \(O((|\Delta|/\min(X,Y))^2)\). This elementary route on its own has maximum relative exponent \(-.004795\). It is superseded on its own band by the following stronger counting comparison; the gains are not combined.

## 2. A four-digit count for the larger band

Write the true denominators \(s_1,s_2,s_3,s_4\asymp I\), with \(q=s_1s_2,q'=s_3s_4\); their actual prime factorization has bounded role multiplicity. Put \(M=s_1s_2s_3s_4\). The exact determinant is
\[
             \Delta=\sum_{i=1}^4 \epsilon_i h_i\,M/s_i ,
 \qquad |h_i|\ll_*H,\qquad \epsilon_i\in\{1,-1\}.
\]
We only upper-bound an **absolute count**. Use precisely \(W(t)=e^{\pi}e^{-\pi t^2}\ge1\) for \(|t|\le1\) on each \(h_i/H\) and on \(\Delta/L\), with the original soft enlargement of the h-cap and a uniform divisor-level coefficient envelope. These are positive majorants of the actual count, not replacements in a signed source. Nonzero and other digit units may be relaxed inside this positive count. Moving \(p'\)-digit conditions are handled as follows: the unmarked comparison uses \(p_*=1\) and no marked digits. In a frozen auxiliary comparison from the [positive projection] keep true \(p_*=p'\) and at least one marked \(p'|h_i\) in **each copy** of the quadratic norm. Write \(k\ge2\) for their total marked slots. This comes from the exact digit inclusion–exclusion and positive squared-norm comparison before opening its copies, not a signed-subterm inequality.

Use the ordinary Fourier variable \(\xi\) for the Gaussian in \(\Delta/L\), and then put \(t=\xi M/L\). The factor in \(dt\) is \(L/M\). At any fixed small \(\varepsilon>0\), retain \(|\xi|\le A^\varepsilon\), hence \(|t|\le A^\varepsilon M/L\). The Fourier Gaussian is exponentially small beyond this, uniformly on the whole finite polynomial-size set of denominator quartets; each accompanying h-sum is absolutely at most its Poisson amplitude. The same exponential tail bounds the complement of the ensuing short residual gates, by taking their cutoffs \(A^\varepsilon\) times the indicated natural widths. At an unmarked digit, Poisson in \(h_i\) gives height \(O_*(H)\) and the genuine condition
\[
 |t-k_i s_i|\ll_* s_i/H
\]
for an integer \(k_i\). At a marked digit write \(h_i=p_*h_i'\); Poisson gives height \(O_*(H/p_*)\) and the condition
\[
 |p_* t-k_i s_i|\ll_* p_*s_i/H .
\]
Here and below the stars allow arbitrarily small fixed soft losses (or growing logarithmic Gaussian cutoffs). If these conditions fail, the Gaussian terms are power-small; each actual Poisson progression has only \(O(1)\) relevant representatives since \(H/p_*\gg1\). The signs \(\epsilon_i\) have no effect on these symmetric intervals.

Put \(Z=I/H\), and use the **single shared integer** \(\lambda=\lfloor p_* t\rfloor\), also for negative \(t\). At a marked slot there is a signed integer residual \(r_i=\lambda-k_i s_i\) of size \(O_*(p_*Z)\). At an unmarked slot it is \(r_i=\lambda-p_* k_i s_i\), also of size \(O_*(p_*Z)\) but in the one exact class \(r_i\equiv\lambda\bmod p_*\), so there are only \(O_*(Z)\) possible values. In both cases \(s_i\mid\lambda-r_i\).

* In the central \(|\lambda|\ll_*p_*Z\) interval, count all four actual \(s_i\) freely. Its total length in \(p_*t\) is \(O_*(p_*Z)\).
* Outside that interval each \(\lambda-r_i\ne0\). At every fixed \(\lambda,r_1,\ldots,r_4\), each actual \(s_i\) is a divisor of a **nonzero** polynomial-size carrier. Thus all four denominators are recovered up to divisor-level multiplicity, with no independent prime-count factor. The number of \(\lambda\)'s is \(O_*(p_* I^4/L)\) on this band; the product of the four residual counts is \(O_*(p_*^k Z^4)\). Each \(\lambda\)-cell has length at most one in \(p_*t\). This remains a valid count when \(M\) varies across the actual quartet: take the containing fixed \(I\)-dyad for the upper endpoints and for the \(L/M\) factor.

The combined frequency measure and amplitude is \(O_*(H^4 L/(p_*^{k+1}I^4))\). Consequently the true small determinant count per frozen choice, with \(k=0,p_*=1\) in the unmarked case, is
\[
 \ll_* \frac{I H^3L}{p_*^k}+I^4.
\]
Summing at most \(O_*(J_o)\) frozen p' choices at \(k\ge2\) shows that the total count needed by the positive input comparison is
\[
                         O_*(I H^3L+J_o I^4).                \tag{1}
\]
There is no endpoint \(+1\) issue: \(Z=I/H\) and \(p_*I^4/L\) are power-large on the stated actual range. The only possible zero integer carrier has already gone into the central count.

## 3. Normalization and exact margins

Use (1) with \(L=A^{.785000}\). Multiply by the actual \(CV\) scalar and the divisor-level whole-kernel weight. Divide by the true \(V\)-lift and the coefficient Parseval \(c\asymp C\) as in the ambient comparison. The exterior factor is at most \(C\sqrt N\) and the target is \(\mathcal B=N^2I^2S_o\). The two exact relative exponents for \(C\sqrt N\sqrt{I H^3L+J_o I^4}/\mathcal B\) are at most \(-.003700,-.098725\); hence this whole small-determinant component costs \(O(A^{-.003}\mathcal B)\) with fixed sufficiently small soft losses. No estimate on the complementary determinant band follows.

[the exact whole unfolded projective dual]: first-box-original-projective-dual-antisymmetric-conductors.md
[positive projection]: first-box-original-native-smooth-high-positive-n-projection.md
[Arithmetic and corner checker](check-first-box-original-projective-dual-small-actual-determinant.py).
