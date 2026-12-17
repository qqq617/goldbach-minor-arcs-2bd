# True first-box row: a signed one-\(r\) second moment for one fixed contrast

This is a local estimate in the true-prime comparison of [517 §2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md), with the actual \(N,P,S,F=N/P\) scales of [534 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/534-the-unique-short-direction-in-the-first-box.md). The inner prime \(r\asymp S\) is fixed and genuine, and \(r\nmid A\). The left denominator \(d=u-\ell g\asymp N\) is always a true prime. The conclusion is for **one fixed digit contrast**, not the sixth trace, not a digit-summed Gram entry, and not the original first-box estimate.

## 1. Statement and allowed coefficients

Fix \(r\). Let \(u\) run over the actual left primes in a fixed dyadic interval \(\asymp N\), excluding \(u\mid A\), and let \(\ell\) range in a fixed containing interval \(\asymp P\). Work with \(g>0\) in a fixed containing interval \(\asymp G\), \(1\le G\ll_{\log} F\). We may also take the full range \(1\le g\ll_{\log}F\) with \(G=F\) in the upper bound below. Let \(a_{u,\ell}\) and \(b_{g,d}\) be arbitrary coefficients with a common bounded envelope, the latter supported on the actual \(d\)-prime interval and on \(d\nmid A\). In particular the actual zero-one \(\ell=D e\) mask, as well as any mask depending only on \((u,\ell)\), can be included in \(a_{u,\ell}\). A genuinely joint weight in \((u,\ell,g)\) is not allowed unless already separated into such modes. Changing which \(d\)'s are prime inside the signed \(g\)-sum is never used.

Let \(B\) be a fixed rational with denominators coprime to the two actual primes \(u,r\) on the relevant indices, and suppose \(B_r\neq0\bmod r\); here \(B_r\) denotes its reduction. For instance \(B=a/p-b/q\) for fixed actual right primes \(p,q\) different from \(r\), and fixed nonzero short digits \(a,b\), is eligible when its \(r\)-residue is nonzero. Then
\[
 E_u(B)=\sum_{\ell,g} a_{u,\ell}b_{g,u-\ell g}
         e_{ur}\!\left(A B g\,\overline{u-\ell g}\right)
 \quad\hbox{satisfies}\quad
 \sum_{u\ {\rm true}} |E_u(B)|^2
 \ \ll A^{\epsilon} P\{NPG+N\sqrt{S}\, G^2\}.
 \tag{1}
\]
The bound is uniform in \(r\) and the nonzero \(B_r\). The reduction of \(B\) at \(u\) is only used for an \(\ell\)-dependent phase of modulus one; it may even be an arbitrary \((u,\ell)\)-dependent multiplier as long as it is independent of \(g\). The active reduction at \(r\) must be fixed before the \(u\)-average. More general coefficient envelopes may be extracted multiplicatively. Both orientations of the original \(u-d\) are treated separately, interchanging the copies to take \(g>0\).

In the full \(G=F\) range, the off-diagonal inside braces is smaller than \(N^2 A^{-.0842875+\epsilon}\), and (1) gives \(A^\epsilon N^3/F\). The RMS relative exponent compared with the trivial scale \(N^3\) is at most \(-.013670\), before arbitrarily small losses.

## 2. Cauchy in \(\ell\), only then broaden \(u\)

For actual left primes and rows, \(g,\ell\) are \(u\)-units and \(d=u-\ell g\) is a \(u\)-unit. At \(u\) the CRT phase is exactly
\[
 e_u\!\left(A B_u g\,\overline{rd}\right)
       =e_u\!\left(-A B_u\overline{r\ell}\right).
\]
Thus it is wholly independent of \(g\). Choose fixed smooth nonnegative majorants \(W(\ell/P)\) and \(U(u/N)\) of the original containing intervals. They can be chosen compactly supported in positive dyadic dilates; their derivatives are bounded independently of \(r,g,g'\). At each true \(u\), Cauchy in \(\ell\) bounds \(|E_u|^2\) by \(O(A^\epsilon P)\) times
\[
 \sum_\ell W(\ell/P)\left|
       \sum_g b_{g,d}\,e_r\!\left(A B_r g\,\overline{ud}\right)
                           \right|^2,\qquad d=u-\ell g .
 \tag{2}
\]
The \(u\)-phase has disappeared by factoring out of the inner modulus, not by discarding a phase depending on \(g\). The possibly irregular \(\ell=D e\) support has already been paid in the first Cauchy norm; broadening to the smooth \(W\) now acts on a nonnegative expression. The original \(d\)-prime support is unchanged inside (2). Multiply by \(U\) and extend the \(u\)-sum to all integers. This is the positive enlargement; no \(u\)-prime weight is removed from an expanded signed covariance. On the enlarged interval \(0<u\ll N<r\) and the actual prime \(d<r\), so the \(r\)-phases in (2) are well-defined. On \(g=g'\) after expansion, the raw term is bounded by \(A^\epsilon NPG\).

## 3. Signed fixed-\((g,g')\) off-diagonal

For \(h=g-g'\ne0\), put \(d'=u-\ell g'\). The true simultaneous change of variables and its inverse are
\[
 d'-d=h\ell,\qquad g d'-g'd=h u,\qquad
 \ell=(d'-d)/h,\quad u=(g d'-g'd)/h .
\]
Their exact integer gate is \(d'\equiv d\bmod |h|\) with the unchanged smooth support in the last two displayed real quantities. There is no additional residue gate on \(u\) after the positive enlargement. The two \(r\)-phases combine, before any absolute value in \(d,d'\), as
\[
 e_r\!\left(A B_r\bar u(g\bar d-g'\overline{d'})\right)
     =e_r\!\left(A B_r h\,\overline{dd'}\right).
 \tag{3}
\]
In particular there is no residual \(u\)-inverse. Because \(0<|h|\ll_{\log} F<r\), the coefficient \(A B_r h\) is a genuine unit.

The spatial weights left after this change are exactly
\[
 U\!\left(\frac{g d'-g'd}{hN}\right)
 W\!\left(\frac{d'-d}{hP}\right).
\]
Fourier-expand the two *fixed functions* \(U,W\) on the real line. Each mode factors into a unit-modulus function of \(d\) and a unit-modulus function of \(d'\). The integrated product of Fourier moduli is bounded independently of the size or sign of \(h\); the factors \(1/h\) enter only the real frequencies of bounded coefficient sequences, not derivatives of the fixed caps. This controls all smooth weights while preserving the signed sum in (3). The remaining weights \(b_{g,d}\overline{b_{g',d'}}\) are already separate for fixed \(g,g'\). No prime sum with an arbitrary additive twist is assumed.

At fixed congruence class modulo \(|h|\), map the two actual prime labels to \(v=\bar d,w=\overline{d'}\bmod r\). Both maps are injective since the intervals have length \(O(N)<r\) (or have bounded multiplicity with enlarged fixed constants). The full \(r\times r\) additive Fourier matrix \((e_r(A B_r h\,v w))\) has \(\ell^2\)-operator norm \(\sqrt r\): its row Gram is \(r I\). Restriction to any supported sets, including those prime labels, is contractive. Consequently this class's absolute bilinear bound is \(\sqrt r\) times the product of the two coefficient \(\ell^2\)-norms. Cauchy over the congruence classes gives \(\ll A^\epsilon N\sqrt S\) per pair of \(g,g'\); there is no additional factor \(|h|\). Thus the off-diagonal is \(O(A^\epsilon N\sqrt S G^2)\). Combining with the diagonal and the factor \(P\) in (2) proves (1).

## 4. Exact scope and scales

With \(z=\log_A N,\sigma=\log_A S,q=\log_A(PS)\) denoting the closed representative coordinates in 534, the exponent of \(\sqrt S F^2/N\) is
\[
 z+\tfrac52\sigma-2q\le -.0842875,\qquad
 f=z+\sigma-q\ge.027340 .
\]
All \(\log^{O(1)}A\) envelopes can therefore be absorbed with fixed room. For dyadic \(G\) the same result relative to \(N(PG)^2\) is \(A^\epsilon\{G^{-1}+\sqrt S/P\}\).

This does not extend to a sum over distinct digit contrasts. If one places \(B,B'\) on the two sides of the true \(g\)-square, then the \(u\)-phase cancels only for the shared contrast; in general the exact surviving factor, alongside the \(r\)-bilinear phase with coefficient \(A B_r h\), is
\[
       e_{ur}\!\left(A(B-B')g'\overline{d'}\right).
\]
It depends on the coupled \(u,d'\) and, after the same change of variables, usually on both of the true prime denominators \(d,d'\). Applying (1) per digit and using the triangle inequality does not yield the required sixth-trace normalization. No result is claimed for \(B_r=0\) or that genuine unequal-contrast covariance.

[Exact CRT, variable change and corner audit](check-first-box-prime-column-single-contrast-row-wave.py).
