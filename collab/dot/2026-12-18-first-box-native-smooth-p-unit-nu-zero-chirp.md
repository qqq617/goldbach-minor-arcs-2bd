# Native smooth-p unit ν: the exact zero shared-u chirp after reciprocity

Use the genuine wide branch of [the exact native smooth-p completion](2026-12-18-first-box-native-smooth-p-nonprimitive-frequency.md), with its actual prime AP packets, before any optional left-unit p-gate or k-Poisson lift / reduced-conductor selection. This pays one actual internal sector of the **unit \(\nu\)** expansion: after reciprocal transport of the two opposite right first-argument chirps, the shared \(u\) first-argument chirp is exactly zero. The same argument pays any preassigned sparse set of shared chirp residues as in §4; the dense nonzero complement is not estimated. No independent p-residue or lift masks are combined.

## 1. Exact internal predicate with negative representatives

Keep the same actual \((\ell,t,k,u,r,r')\) as in the three-local p completion, with \(r\ne r'\), \(r\not\equiv r'\pmod u\) (a previously excluded r-only modular strip can remain excluded). Put \(c=u r r'\). The two true AP packets have coefficients \(B_d\bmod r,\ B'_{d'}\bmod r'\) and the \(u\)-coefficient \(B_u\) of the earlier comparison. Define, for nonzero right residues \(x,x'\),
\[
 A_r(x)=\sum_{d\ne u,\ d\equiv t\,(\ell)}\alpha'_d e_r(B_d\bar x),\qquad
 A_{r'}(x')=\sum_{d'\ne u,\ d'\equiv t\,(\ell)}
                   \alpha'_{d'} e_{r'}(B'_{d'}\overline{x'}).
\]
At every right prime use the **negative full set** \(-r<x<0\), \(-r'<x'<0\) for these unit residues. At \(u\) use \(z\in\mathbb F_u^*\). Opening the three exact Kloosterman factors on the unit \(\nu\) branch gives the same old \((S/c)\widehat\omega(\nu S/c)\), the old actual right role weights and the summand
\[
 A_r(x)\overline{A_{r'}(x')}\,e_u(B_u\bar z)\,
 e_u(\nu z\overline{rr'})\,
 e_r(\nu x\overline{u r'})\,
 e_{r'}(\nu x'\overline{u r}).
 \tag{1}
\]
In particular at \(r'\) use \(S_{r'}(+\nu\overline{u r},-B'_{d'})\), equivalently the conjugate formula in the source. The first-argument sign there is positive in (1).

Transport both right \(\nu\)-phases by exact additive reciprocity, including their real factor:
\[
 \begin{split}
 e_r(\nu x\overline{u r'}) e_{r'}(\nu x'\overline{u r})
  &=e_{u r'}(-\nu x\bar r)\,e_{u r}(-\nu x'\overline{r'})
                          \ e\!\left(\frac{\nu(x+x')}{c}\right).
 \end{split}
 \tag{2}
\]
The shared \(u\)-chirp now has numerator \(\nu(z-x-x')\overline{rr'}\bmod u\). Select its genuine zero event
\[
                        z\equiv x+x'\pmod u .
 \tag{3}
\]
Because \((\nu,c)=1\), this is exactly the shared-\(u\)-chirp zero in this chart, not a small-residue or approximate condition. The separate \(e_u(B_u\bar z)\) remains untouched. Keeping the real factor in (2), the complete \(\nu\)-phase is still \(e_c(\nu P)\) with
\[
                     P\equiv z\ (u),\quad x\ (r),\quad x'\ (r').
 \tag{4}
\]
Dropping the real factor in (2) would change this CRT point; it is restored before the subsequent completion.

## 2. Exact re-Poisson on each unit Möbius term

Since \(c=u r r'\) is squarefree with distinct true primes, apply the complete eight-term identity
\(1_{(\nu,c)=1}=\sum_{e\mid c,\ e\mid\nu}\mu(e)\).
Condition (3) is independent of \(\nu\), so it can be retained in each term. Exact re-Poisson from (4) yields
\[
 \frac{S}{c}\sum_{\nu\in\mathbb Z:\ e\mid\nu}\widehat\omega(\nu S/c)e_c(\nu P)
         =\frac1e\sum_{\substack{p\in\mathbb Z_{>0}\\p\equiv P\ (c/e)}}\omega(p/S).
 \tag{5}
\]
The \(p\)-support is the same fixed containing positive smooth interval \(p\asymp S\), and \(\omega(p/S)\) contains the exact old bounded real p-arch. A prime removed by \(e\) from the CRT condition imposes **no** residual gate on this new p; the estimates below use exactly that fact. All lost congruences are at the re-Poisson step (5), not a replacement of an original genuine weight by a prime/sieved p weight.

Useful uniform absolute bounds at fixed outer \((\ell,t,k,u)\) are
\[
 \begin{gathered}
 D_r(p)=A_r(x)\quad\text{when }x\equiv p\pmod r
                \text{ is the chosen unit representative},\\
 \sum_{p\asymp S}|D_r(p)|^2\lesssim SF,\qquad
 \sum_{p\asymp S}|D_r(p)|\lesssim S\sqrt F,\qquad
 \sum_{r}\sum_{-r<x<0}|A_r(x)|\lesssim S^2\sqrt F .
 \tag{6}
 \end{gathered}
\]
In the first two sums \(D_r(p)\) can be set to zero for \(r\mid p\), and neither requires \(u\nmid p\). These follow from the same exact injection of the true AP prime \(d\) into the distinct frequencies \(B_d\bmod r\), followed by full additive Parseval, inverse permutation at \(r\), and \(O(1)\) p lifts per residue; the last inequality uses Cauchy in the complete \(x\)-table and the \(O(S)\) actual r’s. Bounded right weights are carried by absolute envelopes in the eight already selected sectors.

## 3. All eight bounds at the native normalization

We show \(O_\epsilon(A^\epsilon S^3F/N)\) in each Möbius term per fixed true \((\ell,t,k,u)\). In every displayed p-to-representative identification, if the corresponding modulus is retained in (5), \(x=p-a r,\ x'=p-a' r'\) for the unique *negative* representatives; thus \(a,a'\) are positive integers in an absolute bounded range, because p is positive and \(p,r,r'\asymp S\). They are units modulo the much larger prime \(u\).

* \(e=1\). All three congruences hold and (3) gives \(p\equiv a r+a'r'\pmod u\). At fixed p, the two-direction degrees on true \(r,r'\) are \(O(1+S/N)=O(S/N)\): fix one prime and its determined \(a\) or \(a'\), and run over the bounded opposite quotient choices, each specifying one residue. Schur and the first bound of (6) give \(O((S/N)S^2F)\).
* \(e=u\). The unit residues \(x,x'\) are still determined by p. The chosen \(z\) is specified by (3) with no extra p congruence, and a nonunit choice can only delete a term. Use full opposite degree \(O(S)\) in the same Schur bound, and the exact \(1/u\) from (5): \(O(S^3F/N)\).
* \(e=r\). The \(r'\) congruence still gives \(x'=p-a'r'\), and the \(u\) congruence gives \(z\equiv p\). Thus the **free** negative \(x\) must satisfy \(x\equiv a' r'\pmod u\). Work at each bounded \(a'\) and use \(\sum_p|D_{r'}(p)|\lesssim S\sqrt F\) by positive enlargement of that absolute sum. For fixed \(r,x,a'\) there are \(O(S/N)\) true \(r'\), since \(a'\) is a unit. The factor \(1/r\), (6) and this one residue degree give \(O(S^{-1} S\sqrt F\,(S/N)S^2\sqrt F)=O(S^3F/N)\).
* \(e=r'\). Symmetric: the free \(x'\) must satisfy \(x'\equiv a r\pmod u\). The same bound holds; the actual signed conjugation is unchanged.
* \(e=ur\). Only \(x'=p-a'r'\) remains determined by p; \(x\) ranges over its complete negative representatives and \(z\) is determined by (3). Use \(\sum_{r,x}|A_r(x)|\lesssim S^2\sqrt F\) and \(\sum_{p,r'}|D_{r'}(p)|\lesssim S^2\sqrt F\) independently, with \(1/(ur)\lesssim1/(NS)\). This gives \(O(S^3F/N)\).
* \(e=ur'\). The symmetric two sums and factor \(1/(ur')\) give the same bound.
* \(e=rr'\). Now \(x,x'\) are free, but (3) pins \(p\equiv x+x'\pmod u\) with \(O(S/N)\) lifts. The two full \(A\)-packet \(\ell^1\) sums and \(1/(rr')\) give \(O((S/N)S^4 F/S^2)=O(S^3F/N)\).
* \(e=c\). There are \(O(S)\) completely free p values and \(z\) is determined by \(x,x'\). The two full \(A\)-packet sums times \(1/c\) give \(O(S S^4F/(N S^2))=O(S^3F/N)\).

The \(e\)-flags can be used and summed on the actual true prime tuple even if the old opposite modular strip has been imposed; that only restricts the counts. Sum \(O(F)\) actual \(u\)'s and the \(O(P^2K)\) native slots. The resulting ratio of the selected **unit-\(\nu\)** term to \(P^2F^3S^3/K\) is
\[
            \frac{K^2}{NF}\le A^{-.012315+o(1)}
\]
at the original corners. This argument is a strict bound for (3) inside the *unit ν* expansion including its seven nontrivial unit Möbius intersections, not a claim that independent k-Poisson cuts commute with it. No estimate of the generic nonzero chirp follows from the zero sector.


## 4. Literal prescribed translates, with exact dependence and disjoint union

At each actual \((\ell,t,k,u)\) and fixed original real mode, one may preassign a set \(\Gamma\subset\mathbb Z/u\) of residues. The set may depend on those outer labels, but not on the opposite primes \(r,r'\), the two inner left primes \(d,d'\), the \(x,x',z\) representatives, the re-Poisson \(p\), or \(\nu\). Use the literal predicate \(z-x-x'=h\pmod u\) for a fixed \(h\in\Gamma\), in place of (3). The original negative representatives and (2)–(5) are unchanged: the shared \(u\) chirp now has true first coefficient \(\nu h\overline{rr'}\), while the restored full CRT point is still \(P=(z,x,x')\). This is a specified spectral subterm, not a replacement of frequencies by additive translates in the actual prime weights.

For \(e=1\) the translated relation is \(p\equiv a r+a'r'-h\pmod u\), so the same two degrees hold because \(a,a'\) remain positive bounded units. For \(e=r\) and \(e=r'\) the free representative satisfies respectively \(x\equiv a'r'-h\) or \(x'\equiv a r-h\pmod u\); each pins exactly the same opposite residue as in the zero proof up to its fixed translation. For \(e=rr'\), the p-residue is now \(x+x'+h\), still with \(O(S/N)\) lifts. For \(e=u,ur,ur',c\) the \(z\) coordinate is simply determined by \(x+x'+h\) or discarded if nonunit; the other positive size bounds in §3 are unchanged. Thus each literal \(h\) obeys the same \(K^2/(NF)\) ratio with all eight unit Möbius terms controlled. The selected events for different \(h\bmod u\) are exactly disjoint in the unit-\(\nu\) expansion. Triangle over \(\Gamma\) costs its cardinality only, so \(\#\Gamma\ll A^{.012}\) still leaves a strict worst margin \(.000315\). For example the ordinary modular strip of width \(A^{.012}\) about a prescribed center is allowed. No adaptation of the shift to inner primes or Poisson representatives is inferred.

[Exact arithmetic checker](check-first-box-native-smooth-p-unit-nu-zero-chirp.py).
