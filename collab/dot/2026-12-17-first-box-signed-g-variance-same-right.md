# Original signed first-box variance: same right prime via a dependent two-pole sum

This is a second positive Cauchy on the **signed** sum before the row absolute in [517 §2](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md). It pays the equal-right-prime covariance, including unequal digits, and the same-\(g\) diagonal, in this new comparison. The genuinely unequal-right-prime, unequal-\(g\) covariance is open. This is not a transfer to the original \(S_6\) or \(D_8\) comparisons.

Use \(N,P,S,F=N/P,H\), and \(C_0=NS\), as in [534 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/534-the-unique-short-direction-in-the-first-box.md). All containing intervals below are fixed dyadic dilates or fixed polylogarithmic enlargements. True \(r,p\asymp S\) omit divisors of \(A\) and \(p=r\). True \(d\asymp N\) omits \(d\mid A\). The actual short digits are \(0<|a|\ll_{\log} H\) after the arbitrary-power tail, and \(0<g\ll_{\log}F\). The convention \(e_m(x)=e(x/m)\), \(e(x)=\exp(2\pi i x)\) is used for residue-field phases. All logarithmic and divisor-level losses are included in \(A^\epsilon\).

## 1. Exact normalized comparison, and where primality remains

After the original \(m\)-Poisson and payment of constant/mixed terms of 417, take \(u>d\), \(u-d=\ell g>0\). The real phase and right weight are separated by the original smooth modes in [517 equation (3)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/517-a-right-prime-and-the-actual-projective-sample.md). In one common mode, after extracting the original \(M/(PS^2)\), the signed sum has the shape
\[
 {\cal D}=\sum_{\substack{u,r,\ell\ {\rm original}}}
             w_{u,r,\ell}
           \sum_{g} b_g\,\alpha_{u-\ell g}
           \sum_{p\ {\rm true},\,p\ne r}\sum_{a\ne0}
                \psi_p(a/H)e_{ur}\!\left(A g a\,\overline{(u-\ell g)p}\right).
 \tag{1}
\]
Here \(\alpha_d\) is a bounded true-\(d\) coefficient, supported on its actual prime interval and \(d\nmid A\). The true left weights are the two \(\alpha\)-copies inherited from the original signed variance; the \(u\)-copy is in \(w_{u,r,\ell}\). The original \(\ell\) mask, including \(D e\) if retained, is also entirely in \(w_{u,r,\ell}\). The right \(r\)-copy, the scalar \(P/\ell\) and the common outer Fourier mode may be in \(w\). In particular the smooth functions before extracting modes depend on the real \(u,\ell,r,p,a\) scales, with \(d\) entering only its independent actual left coefficient and \(u-d=\ell g\); they do not insert an unseparated arithmetic weight in \((g,d)\). One can take \(b_g\) to be the fixed containing \(g>0\) range, or any additional bounded \(g\)-only mode. Arbitrary \(p\)-weights are permitted in \(\psi_p\), uniformly smooth in the digit. The second orientation swaps the original copies. No earlier row absolute value is taken in (1). The target is \({\cal D}\ll C_0^2 A^{-\delta}\).

Cauchy in the outer \((u,r,\ell)\) gives \(|{\cal D}|^2\ll A^\epsilon NSP\,{\cal V}\). In \({\cal V}\) the square is taken at fixed \(u,r,\ell\), and we may majorize it by fixed smooth nonnegative compact caps \(U(u/N)W(\ell/P)\) of the containing intervals and extend \(u,\ell\) to integers **before expansion**. Keep \(r\) true. Keep the **true prime \(d=u-\ell g\)** and its \(\alpha_d\) inside the signed \(g\)-sum. The target is
\[
                         {\cal V}\ll N^2 S^3 F\,A^{-\delta}.
 \tag{2}
\]
If caps permit artificial composite \(u\), all phases in the enlarged square are still defined. Indeed \(d\) is prime and \(d>\ell,g\); any common prime divisor of \(u\) with \(\ell\) or \(g\), or \(d\mid u\), contradicts \(u=d+\ell g\) and \(0<\ell,g<d\). Thus \((u,d)=(u,\ell)=(u,g)=1\), and likewise on the other copy \(d'\). Since \(p,r\gg S\) are on the larger scale than \(u,d\), they do not divide these smaller positive integers. The original \(p\ne r\) is retained. One does not require \((A,u)=1\) on the artificial rows, and the enlarged phase needs no inverse of \(A\).

## 2. The same-\(g\) diagonal, including nonprimitive artificial rows

Expand the \(g\)-square first. For \(g=g'\), the term is the sum of an actual squared right table, with bounded scalar weights, on positions \((u,r,d,g)\). There are \(O(A^\epsilon N^2S)\) such positions: \(g\mid u-d\ne0\) and \(\ell=(u-d)/g\). Associate \(c=ur\) and \(0\le x<c\) the residue \(Ag\bar d\). Since \(r\nmid A\) and \(r\nmid gd\), \(x\ne0\bmod r\); the allowed fourth moment [516 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/516-simultaneous-multiples-in-the-fourth-moment.md) requires \(x\ne0\bmod c\), but does **not** require \((x,c)=1\).

For each \(c,x\) fix \(r\mid c\) (at most divisor-level multiplicity). Then \(u=c/r\) is fixed. Put \(T=(A,c)\). We have \((g,c)=(d,c)=1\), so \((x,c)=T\), \(x/T\) is a unit modulo \(c/T\), and \(c/T\ge r\) since \(r\nmid A\). For fixed \(g\), the congruence
\[
        (x/T)d\equiv (A/T)g\pmod {c/T}
\]
therefore determines at most one actual \(d\asymp N\), then \(\ell\). The multiplicity is \(\ll A^\epsilon F\); we have not used the stronger injectivity of the original primitive sample on these artificial rows. Cauchy and 516 on the fixed smooth right table give
\[
 {\cal V}_{g=g'}\ll A^\epsilon
     (N^2 S)^{1/2}\left(F C_0^2(SH)^2(1+S/N)\right)^{1/2}
   \ll A^\epsilon \sqrt F\,N^{3/2}S^3 H .
 \tag{3}
\]
The relative cost in (2) is \(H/\sqrt{NF}\), with worst exponent \(-.0061575\).

## 3. Same \(p\) and equal digit when \(g\ne g'\)

Keep the genuine same right prime \(p\) from the two right columns, not \(p=r\). Set
\[
 h=g-g'\ne0,\quad d'=u-\ell g',\quad
 \ell=(d'-d)/h,\quad u=(g d'-g'd)/h.
\]
The inverse integer gate is \(d'\equiv d\bmod |h|\), with the exact smooth support in \(U,W\). At equal short digit \(a\) the full phase is
\[
                         e_r(A a h\,\overline{pdd'}).
\]
It is a true nonzero reciprocal-product Fourier kernel because \(0<|a|,|h|<r\) and \(p\ne r\). For each \(g,g'\) use the \(N\sqrt S\) signed bound of the same-contrast Fourier argument in 88543c04: expand the two fixed real hats in Fourier modes on \((g d'-g'd)/(hN)\) and \((d'-d)/(hP)\), which gives unit-modulus separated factors; then complete the restricted matrix \(e_r(k\bar d\,\overline{d'})\) within each genuine \(h\)-class and use its \(\sqrt r\) operator norm. Summing both coefficient norms over the classes costs at most \(N\). Thus this branch is \(\ll A^\epsilon S^2 H F^2 N\sqrt S\). Its relative cost is \(HF/(N\sqrt S)\), with worst exponent \(-.2596725\).

## 4. Same \(p\), distinct \(g\) and unequal short digits

Let \(a,b\) be the two original digits, \(D=a-b\ne0\). Its size is \(O_{\log}(H)<p,r\). Freeze actual \(r,p,a,b,h,d'\). Now \(d=d'-h\ell\), \(u=d'+g'\ell\), and \(g=g'+h\). In the allowed positive windows the first split is exact:
\[
 e_{ur}\!\left(A\left(\frac{a g}{p d}-\frac{b g'}{p d'}\right)\right)
    = e_r(A a h\,\overline{pdd'})\,
                      e_{ur}(A D g'\,\overline{p d'}).
 \tag{4}
\]
The integer identity \(g d'-g'd=uh\) reduces the split first term at \(r\) and annihilates it at \(u\). For the second term apply ordinary reciprocity between \(ur\) and \(d'p\):
\[
 e_{ur}(A D g'\overline{p d'})
  =e_{d'p}(-A Dg'\overline{ur})\; e\!\left(\frac{A Dg'}{ur d'p}\right).
\]
At \(d'\) we have \(g'\bar u=\bar\ell=-h\bar d\). At \(p\), the difference of this CRT trace and the trace of \(e_{d'p}(A D h\overline{r d})\) is exactly \(-A D g/(r u d)\), using \(g'd+uh=g d'\). Since \(g/(ud)=1/(\ell d)-1/(\ell u)\), the whole phase in (4) equals
\[
 \underbrace{
  e_r(A a h\,\overline{pdd'})
  e_{d'p}(A D h\,\overline{rd})
  e_p(-A D\,\overline{r\ell d})
  }_{\text{independent of }g'\text{ at fixed }\ell,d',h,r,p,a,b}
 \ e_p\!\left(\frac{A D\bar r}{\ell(d'+g'\ell)}\right)
 \ e\!\left(\frac{A Dg'}{ur d'p}\right).
 \tag{5}
\]
In particular the final \(p\)-phase has *not* been suppressed as a smooth Fourier mode. The first three factors and the arbitrary true-prime coefficient \(\alpha_{d'-h\ell}\) stay in the outer \(\ell\)-coefficient. The original \(\overline{\alpha_{d'}}\) is fixed. The weights \(b_{g'+h}\overline{b_{g'}}\) remain independent of \(\ell\). We take no absolute value across the \(g'\)-sum at this stage.

After Cauchy in \(\ell\) the residual inner smooth cap in \(L=\ell/P\) is a product of \(W(L)\), \(U((d'+g'P L)/N)\), and the genuine smooth exponential in (5), with uniform fixed-derivative bounds up to powers of \(\log A\) and an enclosing positive support. Indeed \(g'P/N\ll_{\log}1\) and
\[
                   \frac{A H F}{N^2 S^2}\asymp_{\log} 1 .
\]
Thus the original real oscillatory factor is retained uniformly even when \(|h|\) is small. At distinct \(g',j'\), the local difference of the two surviving \(p\)-phases is the rational function
\[
 \frac{A D\bar r\,(j'-g')}{(d'+g'\ell)(d'+j'\ell)} .
 \tag{6}
\]
The common \(\ell=0\) pole cancels **exactly** in this difference; if extending the resulting function to that single artificial point, remove its term to enforce the original unit convention, costing \(O(1)\) in a complete sum. The two remaining poles are nonzero, simple and distinct since \(d',g',j',D\) are nonzero modulo \(p\), with \(g'\ne j'\) and both much smaller than \(p\). Those poles are omitted. Any other inherited isolated excluded residue may likewise be removed at \(O(1)\); on the original positive supports \(\ell,u,d\) are all positive and smaller than \(p\). The ordinary Weil bound for a nontrivial additive rational function applies to (6) with every linear additive twist from Poisson: the simple poles preclude an Artin--Schreier exception. Smooth incomplete completion in length \(P<p\) then gives \(O(A^\epsilon\sqrt p)\) for the signed pair; the \(g'=j'\) pairs cost \(O(A^\epsilon P)\). This uses individual \(p\)-completion only, not completion modulo a product of two right primes.

Summing the resulting norm before Cauchy gives \(O(A^\epsilon(PF+\sqrt S F^2))\). Since \(\sqrt S F/P\le A^{-.0842875+o(1)}\), the signed bound for each fixed \(r,p,a,b,h,d'\) is
\[
                    O(A^\epsilon \sqrt P(PF+\sqrt S F^2)^{1/2})
                  =O(A^\epsilon P\sqrt F).
\]
The \(O(A^\epsilon N S^2 H^2 F)\) choices of the fixed labels give
\[
 {\cal V}_{p=p',\,g\ne g',\,a\ne b}
         \ll A^\epsilon N S^2 H^2 P F^{3/2}
         = A^\epsilon N^2 S^2 H^2\sqrt F .
 \tag{7}
\]
Therefore the relative cost is \(H^2/(S\sqrt F)\), largest exponent \(-.0085825\).

## 5. Exact remaining comparison

All cut sectors are disjoint as follows: \(g=g'\) with both right columns unrestricted; \(g\ne g',p=p',a=b\); and \(g\ne g',p=p',a\ne b\). The residual in this same positive variance is the signed term with \(g\ne g'\) and \(p\ne p'\). Its residual phase genuinely contains two right-prime fields rather than the one in (6); the above \(\sqrt p\) bound does not transfer to them. A bound for the residual at (2) would close this particular signed first-box comparison, but is not proved here.

For direct arithmetic verification, substitute \(F=NP^{-1}\), \(H=A^{z+\sigma+q-1+o(1)}\) and \(q=\log_A(PS)\). The four upper exponents from (3), equal-digits, (7), and the off-diagonal ratio of the incomplete \(g'\)-Gram are respectively
\[
 \tfrac12\sigma+\tfrac32q-1,\quad z+\tfrac32\sigma-1,\quad
 \tfrac32z+\tfrac12\sigma+\tfrac52q-2,\quad z+\tfrac52\sigma-2q .
\]
The eight closed vertices of 534 give the maxima stated above. All are separated from zero with fixed room.

[Exact phase, artificial-row and exponent audit](check-first-box-signed-g-variance-same-right.py).
