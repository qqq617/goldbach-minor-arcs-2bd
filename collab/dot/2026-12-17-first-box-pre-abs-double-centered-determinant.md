# Pre-absolute first-box 56: exact doubly centered determinant comparison

This is a signed comparison **before** the absolute-row sufficient bound \(\mathcal R\) of [517 equation (4)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md). It is separate from the absolute prime-column sixth norm and from either version of D8. No analytic estimate for the signed determinant correlation below is asserted.

Use the actual 56 first-square scales \(M N\asymp_{\log} A,\ P,\ S,\ F=N/P,\ C=NS,\ H\asymp_{\log} P S^2/M,\ V=S/H\). Put \(Z=N S^2/H\asymp_{\log}CV\), \(W=Z/S\asymp_{\log}NV\). The coordinate \(W\) in this note is only a scale, not the sample determinant in the integer-outer sixth norm. Original \(u,d\asymp N\), \(p,r\asymp S\) are true primes not dividing \(A\), \(u>d\), \(u-d=\ell g\), \(\ell\asymp P,\ g\ll F\). The other orientation is by swapping copies; take the real signed sum with that orientation or bound this half absolutely **after summing**. The repeated \(u=d\) and \(p=r\) true first-square terms are already separately paid.

## 1. Signed term after the first positive square

The first positive square, its joint unit residue and the smooth \(m,\ell\) weights are those of [417 §§2–3](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/417-a-marked-prime-in-any-short-product.md). Both original mixed terms, the double center, and the complete-period mean of the true multiplication have already been combined/paid there and in 517 §2. Here \(p\ne r\) so in that notation \(\delta=1\). The true product of hits has coefficient \(\alpha_u\overline{\alpha_d}\beta_p\overline{\beta_r}\), with no absolute value in either right-prime variable. Its two congruences in \(m\) are \(m u\equiv A\bmod\ell p\), \(m d\equiv A\bmod\ell r\); since \(\ell\mid u-d\) they give exactly one class modulo \(\ell p r\). Indeed with \(i=\overline{dp}\bmod ur\),
\[
 m_0=\frac{A(1+\ell g p i)}{u}\in\mathbb Z,\quad m_0u-A=A\ell g p i,\quad
 m_0d-A=A\ell g(dp i-1)/u .
\]
The two own-unit conditions are true; cross equality between left and right primes is excluded or impossible by scales. Nothing here reinstates a character center from the previous \(m\)-square.

Consequently, after the complete \(m\) mean has been removed, the exact nonzero \(m\)-Poisson term per tuple is
\[
 \frac{M w(\ell/P)}{\ell p r}\,
 \alpha_u\overline{\alpha_d}\beta_p\overline{\beta_r}
 \sum_{k\ne0}\widehat\psi\!\left(\frac{k M}{\ell p r}\right)
 e\!\left(\frac{Ak}{u\ell p r}\right)e_{ur}(A g k\overline{dp}).
 \tag{1}
\]
In particular \(m\)-frequency zero is already excluded in (1) and not restored. The real phase in (1) is exact from \(m_0/(\ell p r)\). As in #517, extract \(M/(P S^2)\) and truncate the Gevrey \(k\)-tails with arbitrary negative power. The remaining real mode is a smooth function of \(u/N,\ell/P,p/S,r/S,k/H\) with fixed log-power derivative costs (\(A H/(N P S^2)\asymp_{\log}1\)). Use the authorized fixed multiplied caps and Fourier separation of these variables, with separate weights in \(u,d,\ell,p,r\). Equivalently, choose a common smooth compact digit cap \(\Psi(k/H)\) for each mode; a remaining \(p\)-cap dependence can be separated at this step, not moved into a divisor weight later. All mode losses here and below are log powers or \(A^\epsilon\). The signed target for the sum after extracting \(M/(P S^2)\) is \(C^2 A^{-\delta}\), since \(M C^2/(P S^2)=MN^2/P\). Arbitrary per-row signs depending on \(r\) are **not** inserted.

## 2. The actual missing digit and the first centered prime-divisor side

For fixed original \((u,d,g,p,r)\), put \(X=Ag\bar d\bmod ur\) and \(b_0\equiv Ag\,\overline{dp}\pmod u\). With the real Fourier sign convention \(e(-x\xi)\), digit Poisson gives for the cap of one normalized mode
\[
 \sum_{k\ne0}\Psi(k/H)e_{ur}(kX\bar p)
   =H\sum_{b\equiv X\bar p\ (ur)}
                       \widehat\Psi(-H b/(ur))-\Psi(0).
\]
On \(b\equiv b_0\pmod u\), put \(z=p b,\ y=(dpb-Ag)/u\). The original progression is exactly \(r\mid y\). Poisson on the **whole** progression \(b\equiv b_0\pmod u\) shows
\[
 \frac{H}{r}\sum_{b\equiv b_0\ (u)}\widehat\Psi(-H b/(ur))
   =\sum_{j\in\mathbb Z}\Psi(jr/H)e_u(j b_0)=\Psi(0).
\]
The last equality holds for the genuine effective compact support \(O(H\log^{O(1)}A)\ll r\); a smooth omitted tail has arbitrary small error. Thus the digit sum is exactly (up to the already allowed tails)
\[
 H\sum_{\substack{z,y\in\mathbb Z\\d z-u y=Ag\\ p\mid z}}
      \widehat\Psi(-H z/(u p r))\bigl(1_{r\mid y}-1/r\bigr).
 \tag{2}
\]
This \(1/r\) is the missing digit \(k=0\) in (1), **not** a restored \(m\)-mean or a restored mixed center.

The argument \(-H z/(u p r)\) is a smooth normalized real function of \(z/Z,u/N,p/S,r/S\). Take the same common Schwartz-truncated or effective compact arch and separate these variables on the complete right-hand side of (2), keeping the hit and the \(1/r\) with identical modes. The real \(z/Z\) mode may cross zero; it is common when \(p,r\) vary. True integer zero poses no complication: \(z=0\) would force \(u\mid Ag\), and \(y=0\) would force \(d\mid Ag\), both impossible since these primes do not divide \(A\) and \(g<\min(u,d)\). No \(z\) or \(y\) unit hypothesis modulo \(A\), \(g\), \(p r\), or any transformed modulus is made.

One may release the omitted \(p=r\) at this signed step with a separately paid error: when \(p=r\) and \(p\mid z\), the determinant gives \(p\nmid y\), as \(p\nmid Ag u\). There is therefore only its \(-1/p\) baseline. The \(b\)-progression has a smooth \(O(W/u)=O(V)\) effective count; including the \(H/p\) gives \(O(HV/S)=O(1)\) per actual \((u,d,g,p)\), also after common modes. At most \(A^\epsilon N^2 S\) tuples occur by the divisor bound for \(g\mid u-d\), so the error divided by \(C^2\) is \(O(A^\epsilon/S)\).

## 3. The other center is harmless on the same whole line

For fixed \(u,d,g,p,r\), insert the \(-1/p\) alongside \(1_{p\mid z}\), but only on the whole line in (2) and with its same smooth \(z/Z\) arch. Write \(z=z_*+u j,\ y=y_*+d j\), with \(j\in\mathbb Z\), using \((u,d)=1\). Since \(r\nmid d\), \(r\mid y\) selects exactly one \(j\bmod r\). In the \(-1/p\) insertion there is no \(p\mid z\) gate left, so \(j\) has a genuine common smooth arch at scale \(J=Z/u\asymp_{\log} S V\). The \(j\)-Poisson zero exactly cancels between \(1_{r\mid y}\) and \(1/r\), and every nonzero mode is at argument \(\gg J/r\gg_{\log}V\). Rapid decay gives arbitrary negative power, uniformly in the choice of base point and the common smooth mode. This covers even \(p=r\) in the already expanded support and does not rely on sign or positivity of the determinant sum. All polynomial label counts are harmless by choosing the fixed decay power sufficiently high. It would not justify an insertion with a moving one-wrap cut or a per-row absolute value inside the line.

Thus for each genuine separated mode it suffices to bound the **signed** comparison
\[
 \begin{split}
 \mathcal D_0&=\sum_{\substack{u>d\ {\rm true}\\g\mid u-d,\ (u-d)/g\asymp P}}
    U_u D_d L_{(u-d)/g}
    \sum_{d z-u y=Ag}\Phi(z/Z)\,\Gamma_1(z)\overline{\Gamma_2(y)},\\
 \Gamma_i(t)&=\sum_{\substack{s\asymp S\\s\ {\rm true\ prime},\ s\nmid A}}
                  \beta_{i,s}\,(1_{s\mid t}-1/s),
 \end{split}                                                       \tag{3}
\]
where coefficients are the actual separated ones (conjugations can be absorbed in the second mode), not arbitrary joint functions of \(u,d,g,p,r\). The original \(\ell\)-window and allowed bounded outer factors stay in (3). All true left unit windows stay, and the determinant line contains neither integer zero axis. The normalized signed nonzero variation from (1) is \(H\mathcal D_0\) plus the paid errors, with the factor \(M/(P S^2)\) still outside; in particular a bound
\[
                 |\mathcal D_0|\ll (C^2/H)\,A^{-\eta}\quad(\eta>0)
\]
after summing the intended actual labels (or uniformly on logarithmically many \(g\)-dyads) would suffice. This is the exact new comparison only. It does not use a peer one-wrap moment upper bound beyond its range, and is not a reduction of the original absolute \(\mathcal R\) or a proof of the wide prime-column sixth cycle.

[Exact phases, congruences, and determinant audit](check-first-box-pre-abs-double-centered-determinant.py).
