# First-box 56: matched full-level right products in the native signed digit-band norm

The original-weight, right-prime digit-band comparison has a power-small sector where the two right products agree modulo the **whole** original common divisor \(\ell\). The proof uses a sharp fourth moment of either actual prime AP packet, at each fixed \(\ell,t,k\), without widening its left prime support. The sector is an exact part of the signed squared expansion and also admits a genuine four-distinct-right restriction. This does not bound the dominant unmatched residue covariance.

## 1. Source and finite prime AP moment

Use [the native unmasked AP digit-band table](2026-12-17-first-box-original-ap-haar.md) and its actual scales \(N,S,\ell\asymp P,F=N/P,H=PS^2/M\), up to logarithms. Keep the original right prime \(p,r\asymp S\), \(p\ne r\), true unit \(t\bmod\ell\) and \(0<|k|\asymp K\le H A^{o(1)}\); thus \(k\) is a unit modulo every original right level. Work one admitted uniformly bounded separated real mode at a time, with weights independent of the opposite right prime in each AP wave. Keep the nonnegative common norm weight \(W(k/K)\) on its original compact digit band. In its source normalization the squared target is
\[
 \mathcal T_K=N^4S^4/(P^2 K).
\]

Fix \(\ell,t,k\). For \(p\) prime in its original interval and \(r\) in its opposite prime interval,
\[
 U_t(p,r;k)=\sum_{u\equiv t\,(\ell)}\alpha_u e_p(Ak\,\overline{\ell r u}),\qquad
 D_t(p,r;k)=\sum_{d\equiv t\,(\ell)}\alpha'_d e_r(Ak\,\overline{\ell p d}).
\]
There are \(O(F)\) actual prime left labels \(u\) in the progression. All are \(<p,r\) at sufficiently large \(A\) since \(z<\sigma\) with fixed slack. For each original \(p\), each \(r^{-1}\bmod p\) has \(O(1)\) lifts in the original opposite interval; \(r=p\) is excluded. Since \(Ak\bar\ell\) is a unit modulo \(p\), the **positive** fourth-power sum can be bounded by its complete additive \(r^{-1}\) square of the squared wave:
\[
 \sum_{r\ne p}|U_t(p,r;k)|^4\lesssim p\,E_2(p),\qquad
 E_2(p)=\#\{(u_1,u_2,u_3,u_4): u_1^{-1}+u_2^{-1}\equiv u_3^{-1}+u_4^{-1}\pmod p\},
 \tag{1}
\]
where log/divisor weight bounds were absorbed and the appended additive zero is used only in this positive completion. The same holds with either prime support further restricted independently as a role color.

Here is the divisor-level estimate on the **original p levels**. For a fixed quadruple in the one true left AP, clear the rational inverse equation by the product of its distinct prime denominators \(B\). The resulting integer
\[
 J=\sum_{w\in\{u_1,u_2,u_3,u_4\}_{\rm distinct}}
       m_w B/w,\qquad m_w=\#\{i\le2:u_i=w\}-\#\{i>2:u_i=w\},
\]
has polynomial size in \(A\). For each \(m_w\ne0\), reduction modulo the actual prime \(w\) is \(m_w B/w\not\equiv0\bmod w\). Therefore \(J=0\) precisely for paired multisets, including repetitions, numbering \(O(F^2)\); no spacing assumption on the AP is used for this step. For every other quadruple \(p\mid J\), since \((p,B)=1\), and there are divisor-many \(p\)'s. It follows that
\[
 \sum_p E_2(p)\lesssim S F^2+F^4\lesssim S F^2,\qquad
 \sum_{p,r}|U_t|^4+\sum_{p,r}|D_t|^4\lesssim S^2F^2 .
 \tag{2}
\]
Here \(F^2\ll S\) with fixed slack. The second wave uses the symmetric, separate positive completion. This argument is uniform in every fixed \(t\) and effective nonzero \(k\), so Jensen gives the same fourth-power bounds for the exact complete-unit means \(\bar U,\bar D\), and therefore for \(U_t-\bar U,D_t-\bar D\), by a constant-factor triangle inequality. No signed sum over either original right prime is replaced by an integer interval.

## 2. Exact signed matched-product covariance

Define \(B_t(p,r;k)=b_p b_r(U_tD_t-L_t)\) in the raw case, or with the two left packets centered as already authorized. The identical literal \(L_t\) remains the same-left subtraction, and \(|L_t|\lesssim F\) by the true AP cardinality. Bounded role weights, (2) and Schwarz give
\[
 \sum_{p,r}|B_t(p,r;k)|^2\lesssim S^2F^2.
 \tag{3}
\]
Define the zero-filled full unit product vector
\[
 Q(z)=\sum_{p\ne r\,:\,pr\equiv z\,(\ell)}B_t(p,r;k).
\]
For each original \(p\), fixing \(z\) pins one residue of the original \(r\) modulo \(\ell\). Thus each product cell has \(O(S^2/P)\) pairs, since \(P\ll S\). Cauchy per cell and (3) imply
\[
 \|Q\|_{\ell^2((\mathbb Z/\ell)^*)}^2\lesssim S^4 F^2/P.
 \tag{4}
\]
The exact matched-product sector of the expanded native square is \(\sum_z|Q(z)|^2\): the common \(e_\ell(Ak\,\overline{tz})\) chirp cancels on matching cells. This is a part of the expansion specified by literal \(pr\equiv p'r'\pmod\ell\), not a pointwise absolute bound on the total square. To extract the all-four-distinct piece alone, independently color actual right primes uniformly with four colors and restrict the four ordered prime slots to their four designated distinct colors. A genuine four-distinct tuple has expectation \(4^{-4}\), and a repeated one cannot contribute. For each choice of colors use two genuine right-restricted tables \(Q_{12},Q_{34}\); their matched term is \(\sum_z Q_{12}(z)\overline{Q_{34}(z)}\), bounded by the two versions of (4). Taking this exact bounded-expectation identity preserves the original signed weights. There is no claim of (4) after inserting an arbitrary cross-pair indicator inside a cell.

Sum over the \(O(P^2 K)\) native slots \((\ell,t,k)\) with the actual \(W\). Dividing by \(\mathcal T_K\) gives the ratio
\[
       K^2/(P F^2)=K^2P/N^2
       \le A^{-.012315+o(1)},\qquad
       2h+\log_A P-2z=\sigma+3q-2\le -.012315.
 \tag{5}
\]
The last inequality uses exactly the enclosing \(56\) corner \(\sigma\le.300185,\ q\le.5625\). This controls either the whole matched sector or its four-distinct restriction in the same signed comparison.

## 3. Projection compatibility and narrow modular relations

The published [right-product \(D_5\) centering](2026-12-18-first-box-right-product-d5-haar.md) has two distinct ways to formulate a matched block; both are harmless here.

* If matching **output coordinates** on the zero-filled vector after \((I-P_D)\), (4) holds by ordinary counting-measure \(\ell^2\) contraction of the exact complete-unit conditional projector. For cross colors apply Cauchy to the two separately contracted arrays. This does not claim any projection is contractive in the sampled native norm.
* If matching **original right product labels** before distributing the mean, sum the projected table instead against the chirp \(h(z)=e_\ell(Ak\overline{tz})+(D-1)^{-1}e_v(Ak\overline{Dtz})\). This is precisely the adjoint action of the earlier complete-unit projector with the same \(v\)-coordinate held fixed, and \(|h(z)|\le2\). The original-label matched block is the corresponding weighted diagonal \(\sum_z h(z)\overline{h(z)} Q_{12}(z)\overline{Q_{34}(z)}\), bounded by (4) directly. It need not equal the projected-output matched block.

More generally, at each actual \((\ell,t,k)\), a relation on the two full product cells with at most \(J_*\) permitted neighbors **in each direction** has operator norm at most \(J_*\) by Schur, even with entry multipliers of absolute value at most one. Hence the same comparison pays any such exact relation, in the original labels with the original chirp or its bounded centered version, or on the projected output vector. The relation must depend on the two **cell coordinates**, not on constituent primes within a cell. For example one can take \(|z-z'|_\ell\le A^{.012}\), or \(|A t^{-1}(z'-z)|_\ell\le A^{.012}\) (the latter is an actual modular strip for \(m_0Q_2-m'_0Q_1\bmod\ell\) in the paired lift). Here \(|\cdot|_\ell\) is the size of the least absolute representative. Multiplication by the unit \(At^{-1}\) is a permutation, so both directions have \(O(A^{.012})\) neighbors, and (5) still gives fixed margin \(.000315\). Four-color extraction works for these relations exactly as above. This is not a statement about arbitrary signed cross-cell rank/content masks from earlier expanded packet estimates, or about transfer of a bounded positive diagonal to the wide complement.

[Finite inverse collision and coloring checker](check-first-box-right-product-full-match.py).
