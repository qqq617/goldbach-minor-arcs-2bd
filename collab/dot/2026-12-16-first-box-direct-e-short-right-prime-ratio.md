# Direct E: an actual short right-prime ratio sector

Original direct linear pairing of [574](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/574-removing-repeated-sample-columns.md), with the original common bounded short digit coefficients (no dependence on \(u,r,X\)), true \(c=ur\), \(u\asymp N,\ r\asymp S\), and \(\mathcal D=N^2S^3\). This estimate is for an actual original right-prime pair restriction of the direct linear pairing, not a projection imposed on an already transformed D8 problem.

Write \(T_p(c,X)=\sum_a b_{p,a}e_c(aX\bar p)\) with \(0<|a|\ll A^\epsilon H\). The original fixed cap modes or the common interval decompositions can be retained whenever their coefficients are independent of \(u,r,X\), or handled mode by mode. Keep the true unit tests \(p,q\nmid c\), \(p\ne q\), and original prime exclusions. Test against the same \(E_c\) supported on actual units, including the optionally collision-deleted table \(E_c^\circ\), with \(\sum_c\|E_c\|_{\rm F}^2\ll C N\). No new sample deletion is needed.

For each true \(r\) restrict the ordered pair \(p,q\) to
\[
 p\equiv j q\pmod r,\quad 1\le |j|\le L,\qquad
 L=A^{.071},\qquad k=(p-jq)/r\in\mathbb Z\setminus\{0\}.
\]
The representative \(j\) is unique; \(k\ne0\) because \(p,q\) are distinct primes, and \(|k|\ll1+L\). Within this restriction the normalized direct pairing enjoys a fixed power saving. The term with \(p/q\) outside these residue representatives is not estimated here. This estimate need not be applied through another noncommuting angular or frequency mask.

## 1. Frobenius of the grouped actual right sector

For fixed \(c,p\), let \(U_p=T_p\sum_q\overline{T_q}\), where the sum is over the restricted \(q\) for that \(r,p\). Work on the full physical grid \(X=r x+u y\bmod c\) for this positive Frobenius upper bound; this fills in the unit axes only before the nonnegative square. There it has exactly its additive frequency expansion. For a covariance of \(q,q'\), write \(p-jq=rk,\ p-j'q'=r k'\). Completion in \(y\) requires
\[
 a-a'\equiv j b-j'b'\pmod r.
\]
Because \(H L A^\epsilon\ll r\), this is a literal integer equality. Completion in \(x\), after multiplying by \(pqq'\), then requires
\[
 u\mid b k q'-b' k' q .
\]
Indeed \((a-a')qq'-bp q'+b'p q=-r(b k q'-b'k' q)\), and \((u,r)=1\). At \(q=q'\) both \(j,k\) coincide; \(u>|k|\) and \(u>|b-b'|\) force \(b=b'\), hence \(a=a'\). There are \(O(A^{O(\epsilon)} S L)\) choices of the ordered prime pair per \(r\): for each \(p,j\) there are \(O(1)\) integer \(q\asymp S\) in its residue class. The summed diagonal is \(\ll A^{O(\epsilon)}C^2 S L H^2\).

When \(q\ne q'\), the integer in the divisibility by \(u\) is nonzero: equality forces \(q\mid b k\), impossible since \(b k\ne0\) and \(|b k|\ll A^\epsilon H L<q\). Fixing \(r,p,q,q'\), there are \(O(A^{O(\epsilon)}H^3)\) choices \(a,b,b'\), and the first equality determines \(a'\). Each nonzero integer chooses only divisor-level true primes \(u\). The off-diagonal is therefore \(\ll A^{O(\epsilon)}C S^2 L^2 H^3\) (weights bounded), smaller than the diagonal by \(L H/N\ll A^{-.066+o(1)}\). Consequently
\[
 \sum_{c,p}\|U_p\|_{\rm F}^2\ll A^{O(\epsilon)} C^2 S L H^2 .       \tag{1}
\]
A physical unit restriction, when desired in the *linear* pairing with \(E_c\), is immaterial: \(E_c\) already vanishes off the units. Do not insert a unit-point multiplication into the frequency expansion of \(U_p\) before the spectral step.

## 2. Actual dilated bands and the common zero mode

On every fixed physical left row, the literal right additive frequencies contributed by \(p,q\) are \((a-jb)\bar p\bmod r\). Thus all nonzero right frequencies of \(U_p\) lie in
\[
 \mathcal I_{r,p}=\{\bar p\,m\bmod r:\ 0<|m|\ll A^\epsilon H L\}.
\]
This inclusion is for the actual grouped table, not a hypothetical frequency interval for the full \(U\). At each nonzero \(b_0\bmod r\), at most \(O(A^\epsilon H L)\) \(p\asymp S\) have \(b_0\in\mathcal I_{r,p}\), by counting residues \(b_0 p\) in the short symmetric interval (bounded number of lifts per residue). Therefore, with \(\mathcal P_{r,p}\) the right orthogonal projector onto this nonzero band, Parseval gives
\[
 \sum_{c,p}\|\mathcal P_{r,p} E_c\|_{\rm F}^2
       \ll A^\epsilon H L\, C N .                            \tag{2}
\]
No condition on spacings of the \(E\) points is needed for (2); this argument uses multiplicity of the **actual dilated bands**, not an interval large sieve applied to each \(p\).

The omitted right additive zero is exactly \(a=j b\), as \(H L\ll r\). For fixed \(p,j\) this has only \(O(A^\epsilon H/|j|)\) short choices, and each \(q\) is in its single residue class. Thus the sum of these row-constant pieces is bounded pointwise by \(O(A^{O(\epsilon)} S H)\), including the logarithm in \(j\). Its pairing with actual \(E_c\) normalizes to \(O(A^{O(\epsilon)}H/S)\).

For the nonzero piece Cauchy in (1)–(2) gives normalized squared bound
\[
 \frac{(C^2 S L H^2)(H L\,C N)}{(N^2S^3)^2}
       = \frac{H^3 L^2}{S^2}.
\]
At the exact joint corners, for \(L=A^{.071}\) the exponent \(3h+2(.071)-2\sigma\) is at most \(-.000165\). The initially chosen \(\epsilon\) and all polynomial tail margins can be made smaller than this fixed gap. Both signs of \(j\) are included, as are arbitrary bounded original sample weights. This pays just the stated actual short-ratio sector of the direct linear comparison, not the dense remaining ratios, not a simultaneous union with earlier nonlocal dual masks, and not a Schatten/D8 assertion.

[Exact right matching, zero mode, band multiplicity and corner checker](check-direct-E-short-right-prime-ratio.py).
