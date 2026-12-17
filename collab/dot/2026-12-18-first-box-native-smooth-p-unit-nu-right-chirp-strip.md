# Unit ν in the smooth-p opposite variance: the prescribed right-prime short chirp residue

Use the actual wide **unit** outer-p completion of [04408866](2026-12-18-first-box-native-smooth-p-nonprimitive-frequency.md), before the optional d-unit/GRH cuts or any k-Poisson lift split. This is an independent right-prime residue selector on the fully opened three-local table. It can select a genuinely nonzero shared-u chirp. It is not a claim of a generic unit \(\nu\) bound.

## 1. Exact predicate and re-Poisson

Use the same complete negative representatives \(-r<x<0,\ -r'<x'<0\) for the two right Kloosterman variables, and \(1\le z<u\) for the left one. The two genuine d-packets \(A_r(x)\), \(A_{r'}(x')\) have the actual prime AP weights, with the conjugate at the second packet. Precisely as in the full p-completion, (i) its \(\nu\)-phase before reciprocity is
\[
 e_u(\nu z\overline{rr'})e_r(\nu x\overline{u r'})
                         e_{r'}(\nu x'\overline{u r}),
\]
(ii) reciprocating the last two factors gives the shared \(u\) first-argument chirp \(\nu(z-x-x')\overline{rr'}\) and the true real factor \(e(\nu(x+x')/(u r r'))\), and (iii) with that real factor restored the same exact CRT point is \(P\equiv z\ (u),x\ (r),x'\ (r')\). No shift or phase is discarded.

Here put \(H_0=z-x-x'\) as a **literal integer in these chosen representatives**, and for one designated opposite prime \(r\) select
\[
                            H_0\equiv \xi\pmod r .
 \tag{1}
\]
We use a fixed integer \(\xi\) of polynomially bounded size fixed before the inner prime pairs, representatives, re-Poisson p and \(\nu\) (it may depend on the outer \(\ell,t,k,u\) and real mode). In particular \(\xi\) in a short least-residue strip below has this meaning. Condition (1) is not a condition on \(H_0\bmod u\), and unlike a \(u\)-residue condition it would depend on changing the representatives. The wide condition \(r\ne r'\), \(r\not\equiv r'\pmod u\), and any already retained r-only strip of the source are unchanged.

Apply the exact eight-term unit Möbius expansion \(1_{(\nu,c)=1}=\sum_{e\mid c,\ e\mid\nu}\mu(e)\), \(c=u r r'\), while retaining (1). In each term the true real oscillation is part of \(P\), so exact re-Poisson is
\[
  \frac{S}{c}\sum_{\nu\in\mathbb Z:\ e\mid\nu}\widehat\omega(\nu S/c)e_c(\nu P)
  =\frac1e\sum_{p\equiv P\ (c/e)}\omega(p/S).
\]
Here \(p\asymp S\) is still the artificial smooth positive integer variable; the old real arch is included in the uniformly bounded \(\omega\). If a congruence is lost because its prime divides \(e\), do not silently reinstate the corresponding p gate. Each term retains the AP packet coefficients and the remaining unit scalar \(e_u(B_u\bar z)\).

## 2. Exact bounds for the eight terms

At fixed actual \((\ell,t,k,u)\), if a modulus is present then write
\[
 z=p-j u,\quad j=\lfloor p/u\rfloor;\qquad
 x=p-a r,\quad x'=p-a'r',
\]
with \(a,a'\) positive bounded integers, from the **negative** right representatives. If the modulus does not divide \(c/e\), its representative remains free. We repeatedly use the earlier true prime injection and complete local Parseval (not cancellation of arbitrary right coefficients):
\[
 \|A_r\|_{\ell^2(x)}^2\lesssim SF,\quad
 \sum_{r,x}|A_r(x)|\lesssim S^2\sqrt F,\quad
 \sum_{p\asymp S}|D_r(p)|^2\lesssim SF,\quad
 \sum_{p\asymp S,r}|D_r(p)|\lesssim S^2\sqrt F .
 \tag{2}
\]
Here \(D_r(p)=A_r(p\bmod r)\) in the chosen unit representative, zero when \(r\mid p\). For one p-block of length \(u\asymp N\), the local \(\ell^1\) is at most \(\sqrt{NSF}\) by Cauchy. There are \(O(1+S/N)=O(S/N)\) blocks indexed by \(j\). All proof bounds below are after the exact selected re-Poisson and therefore can drop additional selectors pointwise only in their **absolute** majorants.

* **\(e=1\).** Substitution in (1) gives
  \(r\mid a'r'-p-j u-\xi\).
  When the integer on the right is nonzero, fixing \(p,r\) leaves \(O(1)\) choices of \(r'\) by the bounded choices of \(a'\) and one residue modulo \(r\). In the other direction, at fixed \(p,r'\), \(j\) and \(a'\) are determined, and the nonzero polynomial-size integer has only divisor-many \(r\)'s. Schur and (2) give \(\lesssim S^2 F\) per \(u\). At the exceptional **integer zero** \(a'r'=p+j u+\xi\), there are \(O(1)\) \(r'\) per p, since \(a'\) has a bounded range. Bound its packet by \(F\), then use the last bound in (2) on the other r packet. This gives \(\lesssim S^2 F^{3/2}\) per \(u\). No divisor estimate is used at zero.
* **\(e=r\).** Now \(z=p-j u,\ x'=p-a'r'\) but x is free. The condition says \(x\equiv a'r'-j u-\xi\pmod r\). For each fixed \(r,x,j,a'\) there are \(O(1)\) actual \(r'\) (one residue modulo \(r\)). For each such choice the p-sum of \(|D_{r'}(p)|\) in block j is at most \(\sqrt{NSF}\). Bound all a' choices by a constant, and use \(\sum_{r,x}|A_r(x)|\lesssim S^2\sqrt F\), the \(S/N\) blocks, and \(1/e\asymp1/S\). This gives \(\lesssim S^{5/2}F/\sqrt N\) per \(u\).
* **\(e=r'\).** Now \(x=p-a r,\ z=p-j u\), but \(x'\) is free. Condition (1) is \(r\mid x'+j u+\xi\). Fix \(j,u,x',\xi\). If \(x'+j u+\xi\ne0\), this is a nonzero integer of polynomial height, giving divisor-many actual \(r\). Apply the same p-block \(\ell^1\) bound to \(D_r(p)\), and sum \(r',x'\) by (2), with \(S/N\) blocks and \(1/r'\). The result is again \(\lesssim S^{5/2}F/\sqrt N\) per \(u\). If \(x'=-j u-\xi\), there is **at most one** possible \(x'\) for each p and \(r'\); bound its packet by \(F\), sum true \(r'\) with \(1/r'\) at bounded cost, and use \(\sum_{p,r}|D_r(p)|\lesssim S^2\sqrt F\). This separately gives \(\lesssim S^2 F^{3/2}\). In both alternatives \(j\) is the actual \(\lfloor p/u\rfloor\), not a gridded surrogate.
* **\(e=rr'\).** Only z is fixed by p. At fixed \(p,z,r,r'\) the relation \(z-x-x'\equiv\xi\pmod r\) has two-direction degree \(O(1)\) between the actual residue representative intervals: each has length \(O(S)\asymp r\). Schur and (2) give \(\lesssim SF\) per tuple in the sum over \(x,x'\). Summing \(O(S^3)\) tuples \(p,r,r'\) with \(1/(rr')\) gives \(\lesssim S^2F\) per \(u\).
* **\(e=u\).** Both right reps are determined by p; the condition pins at most one \(z\), since \(1\le z<u<r\). With no p congruence at \(u\), the opposite-label Schur degree is \(O(S)\). Include \(1/u\) and (2) to give \(\lesssim S^3F/N\).
* **\(e=ur\).** Only \(x'\) is determined by p; fixed \(x,x'\) pin at most one \(z\) as above. The product of the independent full \(\ell^1\) sums \(\sum_{r,x}|A_r(x)|\) and \(\sum_{p,r'}|D_{r'}(p)|\), times \(1/(ur)\), gives \(\lesssim S^3F/N\).
* **\(e=ur'\).** The analogous two sums with \(x\) determined by p, using \(1/(ur')\), give the same bound: regardless of which right congruence remains, at most one z satisfies (1) for fixed \(x,x'\).
* **\(e=c\).** All p residues are freed, but \(x,x'\) again specify at most one z. There are \(O(S)\) p values, two full \(\ell^1\) bounds, and the factor \(1/(u r r')\), giving \(\lesssim S^3F/N\).

Add the \(O(F)\) actual \(u\)'s and \(O(P^2K)\) old slots. Relative to \(P^2F^3S^3/K\), the corresponding ratios and their exact worst exponents are
\[
\begin{array}{c|c}
 K^2/(SF)&-.022450\\
 K^2/(S\sqrt F)&-.0085825\\
 K^2/(\sqrt{SN}F)&-.0173825\\
 K^2/(NF)&-.012315 .
\end{array}
\]
For example the third exponent is \((z+\sigma)/2+3q-2\) and the second \((3z+\sigma)/2+5q/2-2\), evaluated at the original enclosing corner. Hence one can sum the exact disjoint least-residue choices \(|H_0|_r\le A^{.0084}\) in (1), retaining strict worst margin \(.0001825\) before the arbitrarily small losses.

The opposite \(r'\)-orientation is obtained by interchanging the two actual packets and their conjugations, with the same negative representative choices. If both oriented strips are removed, use the exact disjoint partition of their union into the first strip and the second strip outside the first. The second estimate is valid on that further restriction because, after the exact unit re-Poisson, each of its eight bounds was an absolute count/Cauchy estimate valid after this additional restriction on the external prime labels and representatives, independent of \(\nu\) and of the two inner AP sums. This does not pull through optional p-gates or the older k-Poisson lift selectors. The complement with generic right residues remains the actual signed problem.

[Exact arithmetic checker](check-first-box-native-smooth-p-unit-nu-right-chirp-strip.py).
