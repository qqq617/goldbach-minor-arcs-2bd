# First box: pool both right tables before the second g-contrast Cauchy

This is a new positive sufficient comparison for the signed expression in §1 of [5540f239](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/5540f239d43198700d17e57c70f9b411901487f0). It pays the newly formed diagonal and all repeated right labels. It does not prove the remaining signed four-distinct covariance, nor does its extra square commute with the old high-\(\eta\)/high-\(\mu\) masks. No \(S_6\), \(D_8\), or frozen proof claim.

## 1. Exact signed parent and only positive enlargement

Use \(F=N/P\), \(C_0=NS\) and \(H\) of the first box. A common original smooth mode in 5540f239 has, after removing its common outside factor,
\[
\mathcal D=\sum_{u,r,\ell\ {\rm original}}w_{u,r,\ell}
 \sum_{g} b_g\alpha_{u-g\ell} T(ur,Ag\overline{u-g\ell}),\qquad
 T(c,x)=\sum_{p\asymp S,\ p\nmid Ac}T_p(c,x),
\quad
 T_p(c,x)=\sum_{a\ne0}\psi_p(a/H)e_c(a x\bar p).
\]
The same genuine \(r\) remains prime with \(r\nmid A\), and the right digit hats and right prime weights are the same as in that mode. The \(\alpha\) coefficient is supported on true primes in its dyadic interval and omits \(d\mid A\). In particular \(g>0,\ell>0\). All constants and fixed polylogarithmic changes of support are absorbed in \(A^\epsilon\).

The first positive Cauchy, over \((u,r,\ell)\), costs \(O(A^\epsilon NSP)\) and leaves
\[
\mathcal V=\sum_{u,r,\ell}U(u/N)W(\ell/P)
  \left|\sum_g b_g\alpha_{u-g\ell}T(ur,Ag\overline{u-g\ell})\right|^2 ;
\qquad V_*=N^2S^3F .
\]
Here \(U,W\) are fixed nonnegative compact containing caps chosen at that positive stage, as in 5540f239. They permit integer \(u,\ell\), not arbitrary left primes \(d\). This definition does not impose either of the separately proved right frequency masks. The \(g=g'\) part of this same \(\mathcal V\) is already paid in that reference.

For \(g\ne g'\) make the integral change
\[
h=g-g',\quad j=g',\quad d'=u-j\ell,\quad d=d'-h\ell,\quad u_j=d'+j\ell .
\]
Both \(d,d'\) retain their original true-prime gates. The true support up to the fixed smooth containing caps now has \(|h|\ll F\), \(j,j+h\asymp_{\rm supp} F\) (only positivity and an \(O(F)\) upper bound are needed), and \(u_j,d,d'\asymp N\). Put
\[
B_j^1=T(u_jr,A(j+h)\bar d),\qquad B_j^2=T(u_jr,Aj\bar d'),
\qquad b_j(h,d',\ell)=U(u_j/N)b_{j+h}\overline{b_j}.
\]
The exact signed different-\(g\) part is
\[
\mathcal V_{\ne}=\sum_{h\ne0,d',\ell,r}
 W(\ell/P)\,\alpha_{d'-h\ell}\overline{\alpha_{d'}}
 \sum_j b_j(h,d',\ell)B_j^1\overline{B_j^2}.
\tag{1}
\]
There is no dependence of \(\alpha_{d'-h\ell}\overline{\alpha_{d'}}\) on \(j\). Unlike Cauchy with individual right primes and digits fixed, the next Cauchy keeps each entire right table **inside** the \(j\)-sum:
\[
 |\mathcal V_{\ne}|^2\ll A^\epsilon F N P S\,\mathcal W,\qquad
\mathcal W=\sum_{\substack{h\ne0,d',\ell,r\\ d',\,d'-h\ell\ {\rm true}}}
 W(\ell/P)\Big|\sum_j b_j(h,d',\ell)B_j^1\overline{B_j^2}\Big|^2 .
\tag{2}
\]
The \(W\)-cap may be split equally between the two Cauchy factors; it is bounded and nonnegative. The target is
\(\mathcal W_* = V_*^2/(FNPS)=N^2 S^5 F^2\).
We simply use the unmasked full two-table product, including the \(p=q\) subterm of (1); hence there is no separate signed same-right subtraction across this Cauchy. The already known original \(p=q\) estimate remains valid in its own norm. Below all repeated right identifications in \(\mathcal W\) itself are handled separately.

## 2. Pointwise bounds and actual \(j=j'\) term

Uniformly for \(0<x<c\), \(c\asymp C_0\),
\[
\sum_p |T_p(c,x)|\ll A^\epsilon S,\quad
\max_p |T_p(c,x)|\ll A^\epsilon H,\quad
\sum_p |T_p(c,x)|^2\ll A^\epsilon SH .
\tag{3}
\]
For the first bound Poisson the full integer digit sum at the prime-inverse phase, subtracting its exact removed zero digit. At dual width \(L c/H\), \(L\ge1\), the congruence \(p t\equiv x\pmod c\) is \(p t=x+cm\), with \(|m|\ll 1+LS/H\). This integer is never zero. Each \(m\) therefore has divisor-level \(p\) choices and \(t\) is determined. Multiply by \(H\) and the actual common Schwartz dyadic decay; the direct zero-digit subtraction costs at most \(O(S A^\epsilon)\). The other two bounds follow from the original short digit support and this sum. This does not use primitivity of \(x\).

The real issue is the multiplicity after enlargement to composite \(u\), not an arbitrary F-fold count. In a nonzero \(j\) term, for either orientation write \((u,r,d_*,g_*)=(u_j,r,d,j+h)\) or \((u_j,r,d',j)\). Then \(u=d_*+g_*\ell\), \(d_*\) is a true prime \(>g_*,\ell\), and \((u,d_*g_*\ell)=1\) by this relation. Since \(r>u,d_*,g_*,\ell\), the sample
\[
c=ur,\qquad x\equiv A g_*\bar d_*\pmod c
\]
has \((x,c)=T_0=(A,u)\), and \(x\ne0\bmod r\). Fix a small absolute constant \(\kappa>0\) accounting for the fixed support dilates (or keep the true polylogarithmic divisor in it). If \(T_0\le \kappa r/F\), then \(c/T_0\) is strictly larger than every possible \(|g_1d_2-g_2d_1|\) when two such positions have the same \(c,x\). After division by \(T_0\) the \(A/T_0\) coefficient is a unit modulo \(c/T_0\). Thus \(c/T_0\mid g_1d_2-g_2d_1\) implies equality as integers. The reduced fraction \(g_*/d_*\) uniquely recovers \(g_*,d_*\); then \(\ell=(u-d_*)/g_*\), \(j\), and the opposite row are recovered for each fixed \(h\). There are at most divisor-level choices of \(r\mid c\). This proves the same image bound for both orientations, without assuming \(u\) prime or \(A\) a unit modulo \(u\).

Apply \(|B_j^1B_j^2|^2\le (|B_j^1|^4+|B_j^2|^4)/2\) to each \(j=j'\) term of (2). By the preceding recovery and the full-table projective fourth moment [516 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/516-simultaneous-multiples-in-the-fourth-moment.md), the contribution for each \(h\) of \(T_0\le\kappa r/F\) is
\[
 \ll A^\epsilon C_0^2(SH)^2(1+S/N)\ll A^\epsilon N S^5 H^2 .
\]
Here 516 is applied only to the fixed original hats on nonzero residues, and its nonprimitive input is explicitly allowed.

For \(T_0>\kappa r/F\), \(u\) is a multiple of some divisor of \(A\) larger than \(\gg S/F\). On the fixed \(u\)-interval this costs \(O(A^\epsilon(1+NF/S))=O(A^\epsilon NF/S)\) available integers, since \(NF/S\) is a fixed positive power on the box. For each \(h,u,r\), the pair \(j,\ell\) determines \(d'\) and has \(O(A^\epsilon FP)=O(A^\epsilon N)\) choices. Thus there are \(O(A^\epsilon N^2 F)\) exceptional positions per \(h\), and (3) bounds their fourth products by \(O(A^\epsilon S^4)\). Totally,
\[
 |\mathcal W_{j=j'}|
 \ll A^\epsilon(FN S^5H^2+N^2F^2S^4),\qquad
 \frac{|\mathcal W_{j=j'}|}{\mathcal W_*}
 \ll A^\epsilon\left(\frac{H^2}{NF}+\frac1S\right).
\tag{4}
\]
At the box corners the exponents of these two terms are at most \(-.012315\) and \(-.29989\) respectively. The first is \(\sigma+3q-2\) in the notation of 534. Thus this actual pooled Cauchy diagonal is paid; it does not inherit the per-digit \(H/\sqrt F\) loss.

## 3. Every repeated right prime, and the exact remaining covariance

We need only consider \(j\ne j'\) here, since (4) has handled the other terms. Expand the four whole right tables in (2). For a specified equality of two of their labels, on any two actual rows \((c_i,x_i)\), \((c_k,x_k)\), (3) gives
\[
  \sum_p |T_p(c_i,x_i)T_p(c_k,x_k)|\ll A^\epsilon SH.
\]
Summing the other two slots absolutely costs \(O(A^\epsilon S^2)\). This argument dominates any further incident equality or inequality, so the six equality flags and their intersections are legal finite inclusion–exclusion, or equivalently a dominated union bound. The number of actual tuples \((h,d',\ell,r,j,j')\) is at most \(O(A^\epsilon FNP S F^2)=O(A^\epsilon N^2 S F^2)\). The entire repeated-label sum is therefore
\[
 \ll A^\epsilon N^2 S^4 F^2 H
       =A^\epsilon\mathcal W_*\,(H/S).
\tag{5}
\]
Here \(H/S\) has worst exponent \(-.14745\). If a right label is locally prohibited in one slot (\(p\mid Ac_i\)), that slot is zero, so all true exclusions remain in (5).

The remaining target is the **signed** sum in (2) after expansion with \(j\ne j'\) and all four right labels distinct. Its two physical levels are \(u_jr\) and \(u_{j'}r\), linked by \(u_j-u_{j'}=(j-j')\ell\); both have the same fixed \(d,d',r,\ell,h\) in (1). The sufficient estimate is \(O(\mathcal W_* A^{-\epsilon_0})\) on *this* signed sum. Its completely absolute blockwise bound reaches \(\mathcal W_*\) by (3), not a saving. Equations (4)–(5) are separate from the old high-\(\eta\)/high-\(\mu\) signed mask and do not estimate this covariance.

[Finite regrouping, masks and exponent checks](check-first-box-pooled-right-g-cauchy.py).
