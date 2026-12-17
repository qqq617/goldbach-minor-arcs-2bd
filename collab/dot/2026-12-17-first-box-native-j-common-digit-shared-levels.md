# Native J: shared-u or shared-r row blocks of the common long-digit map 

Status: separate sufficient positive comparison for the first-box \(\mathcal T_{56}^{\circ}\), \(U=Y,\ell=D\), not a further mask in the post-Poisson own/opposite-y tensor. The shared **true left level** union below is power-paid in this comparison. Distinct and identical short marks are handled separately; the identical-\(c\) row block uses positivity instead of the divisor argument. No frozen theorem or Lean claim.

## 1. Exact positive map, normalization, and common input

Use the native asymmetric J full lift in the peer handoff at \(\texttt{c411030b2e8a706735ab48b469fc799908d690cc}\), §§1–3 of J, and the same pre-square mode separation and \(P_0\mid a\) deletion indexed in this branch at \(\texttt{33f03dfa}\). For each fixed profiled small common divisor and collection of common real modes, write
\[
 c=ur\asymp C_0=N V,\quad b=j p\asymp B,\quad v=e s,\quad
 e\asymp B,\ s\asymp V,\quad S=BV,\quad
 x_0=A g\overline{d_0}\pmod c.
\]
Here \(u,d_0\asymp N\) are true primes, \(r,s\asymp V\) are true primes on the other scale, \(u-d_0=\ell\delta g\ne0\), \(\ell\asymp P_\ell\) is genuine prime, \(g\lesssim F=N/P_\ell\), and \(p\) is the genuine prime in \(b\). The short \(j\lesssim J_*=A^{.00262}\) has no \(p\)-factor; \(b,c\) are coprime by their sizes. At fixed \(c\), unit sample \(x_0\) ranges over \(X_c\), the actual union over admissible \(b\), with \(O_*(N)\) samples. Indeed \(u,r\) are distinguished by scale, \(d_0\) has \(O(N)\) choices and, at fixed \(\delta,u,d_0\), the large prime \(\ell\) is unique in the nonzero \((u-d_0)/\delta\) since \(P_\ell^2\gg N\). Using multiplicity weights bounded by \(O_*(1)\) instead of the sample indicator costs only \(O_*(1)\). Short factors \(e\) have their original label and bounded weight \(w_e\) in the separated mode; the long-prime and digit input \(z_{s,a}\) is common across rows. The exact coprimalities on this side are \((e s,c b)=1\); other outside exclusions may be retained as zero rows.

Use the same lift \(x^{(0)}\equiv x_0\bmod c,\ x^{(0)}\equiv0\bmod b\), and \(\gamma\equiv a/(e s)\bmod b\). At the same lift, the \(p\)-nonprincipal part of each unit-at-\(p\) \(\gamma\)-fibre, with \(t\equiv\gamma\bmod j\), is exactly the sum of squares indexed by nonprincipal characters \(\chi\bmod p\). This uses the same projection as \(\texttt{52bb9851}\), not a new centre. The \(b/B\)-normalized positive norm of this part is \(\|M z\|_2^2\), where row \(i=(c,x_0,b,t,\chi)\) of the map is
\[
 M_{i;(s,a)}
 =\sqrt{\frac{b/B}{p-1}}\,
   w(a/H)\,{\bf1}_{(s,cb)=1}\!
    \sum_{\substack{e\asymp B\\(e,cb)=1}}
      w_e\,{\bf1}_{a\equiv t e s\ (j)}
          \overline{\chi(a)}\chi(e s)
                      e_c(a x_0\overline{b e s}).                 \tag{1}
\]
A bounded sample weight can multiply the row by its square root. Multiplicative characters are zero on nonunits. A common smooth \(w\) may be inserted by taking it identically one on the retained \(a\) support and absorbing the original common caps into \(z\); extend the operator domain to all integers \(a\) in \(\operatorname{supp}w(a/H)\). Alternatively first truncate the common caps at \(H A^\epsilon\) and use \(H A^\epsilon\) in this paragraph and the proof, at arbitrary fixed small exponent cost. Because \(\chi(0)=0\), the extra \(a=0\) column is zero. Taking a single separated mode before this square is legitimate by the summable-mode Minkowski inequality. No \(\chi\)-dependent coefficient multiplier is moved past \(X_c\).

We have \(\|z\|_2^2\lesssim V H\), while the target for \(\|Mz\|_2^2\) is \(C_0 N S^2\) times a strictly negative power. Thus a sufficient squared operator bound is
\[
 \|MM^*\|_{\rm op}\ll A^{-\eta}\,\mathcal O_0,\qquad
 \mathcal O_0=\frac{C_0NS^2}{VH}=\frac{C_0^2B^2}{H}.              \tag{2}
\]
This comparison uses unit nonprincipal, not the later arbitrary signed deletions. A block will be paid below as a small operator-norm summand of \(MM^*\); deleting a block does not assert positivity on its complement.

## 2. Exact off-diagonal block at distinct \(c,c'\) and \(p,p'\)

Fix row groups \((c,x_0,b,t)\) and \((c',x'_0,b',t')\), omitting the characters from the group labels. Put \(b'=j'p'\), assume \(p\ne p'\) and \(c\ne c'\), and open two true \(e,e'\). Use \(s\) unit at both rows; \(e,e'\) each retain their own unit gate. Set
\[
 L=\operatorname{lcm}(j,j'),\quad q_b=Lpp',\quad
 \alpha=[x_0\overline{b e}]_c,\quad
 \alpha'=[x'_0\overline{b'e'}]_{c'} .
\]
Representatives in brackets lie in the least nonnegative intervals. All prime factors of \(q_b\) are smaller than those of \(cc'\), so \((q_b,cc')=1\); also \((L,pp')=1\). The tail congruences on \(a\) are inconsistent unless \(t e\equiv t'e'\bmod(j,j')\), since \(s\) is a unit modulo \(j j'\). If consistent, define the single \(A_0\bmod L\) by
\[
 A_0\equiv t e\bmod j,\qquad A_0\equiv t'e'\bmod j'.
\]
Then \(a\equiv s A_0\bmod L\). Write \(\theta_s=\alpha\bar s/c-\alpha'\bar s/c'\), using the two respective inverses. With \(\widehat W(\xi)=\int W(y)e(-\xi y)\,dy\) and \(W=|w|^2\), a-Poisson on the full \(q_b\)-period yields
\[
 \begin{split}
 &\sum_{a\equiv s A_0(L)}W(a/H)\bar\chi(a)\chi'(a)e(a\theta_s)\\
 &=\frac{H}{q_b}\sum_{h\in\mathbb Z}
       \widehat W(H(h/q_b-\theta_s))\,
       e_L(h s A_0\overline{pp'})
       \tau(\bar\chi)\chi(h\overline{Lp'})
       \tau(\chi')\overline{\chi'}(h\overline{Lp}).
                                                               \tag{3}
 \end{split}
\]
The overlines on \(Lp',Lp\) are the local inverses modulo \(p,p'\), respectively. Formula (3) is ordinary periodic Poisson with the additive transform at \(+h\), followed by CRT. Unit-frequency Gauss factors have absolute magnitudes \(\sqrt p,\sqrt{p'}\); the \(h\)-nonunit terms vanish. Both Gauss phases and the \(\chi,\chi'\) values of \((Lp')^{-1},(Lp)^{-1}\) are diagonal unit factors on the two character groups. The cap multiplier, including its Fourier mode, is independent of these characters.

By elementary additive reciprocity, choose \(n_s\in\mathbb Z\) so that
\[
 \theta_s=-J_s/s+D/s+n_s,\quad
 J_s=\alpha\overline c-\alpha'\overline{c'}\quad(\text{inverses modulo }s),
 \quad D=\alpha/c-\alpha'/c'.
\]
Use the integer
\[
 T=(h-q_b n_s)s+q_b J_s.
\]
Then exactly
\[
 H(h/q_b-\theta_s)=\frac{H(T-q_bD)}{q_b s},\quad
 s\mid Tcc'-q_b(\alpha c'-\alpha'c),\quad
 h s\equiv T\bmod q_b.                                          \tag{4}
\]
The character factors in the row Gram become \(\chi(eT)\overline{\chi'}(e'T)\); the tail phase is \(e_L(T A_0\overline{pp'})\). Fix \(T,e,e'\). The integer \(Tcc'-q_b(\alpha c'-\alpha'c)\) is nonzero: \(c,c'\) are products of true primes in disjoint size ranges, and \(c\ne c'\) supplies a prime \(d\mid c\) with \(d\nmid c'\). Modulo \(d\) the integer is \(-q_b\alpha c'\ne0\), since \(x_0,b,e\) are units at \(c\) and \((q_b,cc')=1\). This argument explicitly allows one common prime between \(c,c'\). Each possible \(s\) is therefore a positive divisor of a nonzero polynomial-height integer, and each \((T,s)\) determines \(h\) uniquely. Unit-frequency gates may only decrease the absolute local estimate.

Normalize the character matrix using the unitary DFT \(\mathcal F_p(\chi,z)=\chi(z)/\sqrt{p-1}\), \(z\in(\mathbb Z/p)^*\), and similarly on \(p'\). The row factors in (1) supply the two inverse square-root factors in these DFTs. Thus, up to bounded weights and diagonal unit factors, the character block is the restriction of \(\mathcal F_p K\mathcal F_{p'}^*\), where a residue cell \((z,z')\) in \(K\) has the factor
\[
 \frac{H}{L\sqrt{pp'}}\sum_{\substack{T,s\\ eT\equiv z(p),\ e'T\equiv z'(p')}}(\text{bounded weights})\
        \widehat W\!\left(\frac{H(T-q_bD)}{q_b s}\right).          \tag{5}
\]
This statement is for the nonprincipal rows and columns: to apply the full unitary DFT, use the right-hand matrix of (5) also as a formal extension at principal characters, then project down. It is not a claim that the principal Gauss formula equals that extension. The omitted phases in (5) depend on \(T,s,e,e'\) and the fixed row groups, but not on either character. If \(p\mid e\) or \(p'\mid e'\) the row term was already excluded. Otherwise the two cell locks determine one residue class \(T\bmod p p'\).

In \(|T-q_bD|\lesssim 2^m q_b V/H\), a cell has \(O(1+2^m L V/H)\) possibilities for \(T\) and divisor-level \(s\) for each. The tail of \(\widehat W\) makes the \(m\) sum convergent with any desired small exponent loss: the determinant on this shell is \(O(A^{O(1)}2^m)\) and its divisor cost is \(O_\epsilon(A^\epsilon 2^{m\epsilon})\). As \(V/H\) is a positive power, the \(1\) is harmless even at \(m=0\). Thus every cell in (5) is \(O_*(V/\sqrt{pp'})\), and its Frobenius norm, hence its operator norm, is \(O_*(V)\). Restricting the characters to their true nonprincipal sets is contraction after the full transform. Summing the two genuine short columns \(e,e'\) by the triangle inequality costs \(B^2\). The block bound \(O_*(VB^2)\) is uniform over all group labels, including arbitrary \(t,t'\).

## 3. Aggregate row Schur, keeping all small tails

Take the symmetric row-group mask
\[
 c\ne c',\quad p\ne p',\quad (u=u'\text{ or }r=r').
\]
For each fixed group on the first side, in the shared-\(u\) case there are \(O(V)\) possible \(c'=u r'\); in the shared-\(r\) case \(O(N)\) possible \(c'=u'r\). Each has \(O_*(N)\) possible \(x'_0\). At fixed \(j'\lesssim J_*\) there are at most \(O(B/j')\) admissible \(b'=j'p'\), and for each at most \(j'\) tail rows \(t'\). Hence
\[
 \sum_{b'}\#\{t'\}\lesssim B J_* .
\]
The same count holds in the other direction by exact symmetry; the true sample and prime weights do not need to be smoothed or enlarged in a signed expression. Combining the uniform block norms by block Schur, the two row thresholds relative to \(\mathcal O_0\) are
\[
 \frac{N V\,(B J_*)\,V B^2}{\mathcal O_0}=\frac{BHJ_*}{N},
 \qquad
 \frac{N^2\,(B J_*)\,V B^2}{\mathcal O_0}=\frac{BHJ_*}{V}.       \tag{6}
\]
For \(c\ne c'\) the two equality branches are disjoint (shared \(u\) and shared \(r\) would give \(c=c'\)). One can use triangle for the two small signed operators; no monotonicity of the masked Gram is asserted.

Use the closed frame
\[
 n\in[.25995,.26005],\ r\in[.29989,.300185],\
 \log_A P_\ell\in[.199815,.20006],\
 \lambda\in[.06245,.0625],\ q_*\in[.5624,.5625],\
 \log_A J\in[0,.00262],\quad
 \sigma=r+\lambda,\ h=n+\sigma+q_*-1 .
\]
The two maxima of (6) are respectively \(-.009695\) and \(-.04983\) before arbitrarily small Fourier/tail losses. Auxiliary minima \(H/B^2\) and \(V/H\) have log exponents \(.05974\) and \(.11495\); \(P_\ell^2/N\) has exponent at least \(.13958\). Thus (6) is a strict paid row-Gram slice in the actual normalized sufficient operator. The full operator, in particular distinct left pairs with all phases common but unaggregated, remains an open sufficient bound. Do not transfer this payment to the separate signed native-J ordinary-y masks, or to the frozen result.

## 4. Same genuine short mark: do not reuse the distinct-mark Gauss product

Retain \(c\ne c'\), and now \(p=p'\), so \((L,p)=1\). On the two unit character sets put \(\vartheta=\bar\chi\chi'\).

**Nonprincipal \(\vartheta\).** The exact local DFT is the single one at modulus \(p\) for \(\vartheta\), and the AP Poisson modulus is \(q_b=L p\), not \(L p^2\). The same \(T\) identity, cap and nonzero determinant in (4) hold with this \(q_b\). The row-character dependence, after the local inverse factors are put on their two sides, is \(\chi(eT)\bar\chi'(e'T)\) times \(\tau(\vartheta)/\sqrt p\). The last phase is constant in \(T,s\) for each fixed \((\chi,\chi')\), but need not factor. Use Frobenius, not unitary conjugation of that phase: for the \(\chi\ne\chi'\) entries, take the Frobenius norm of the transformed full residue matrix before multiplying entries by their unit phases and before deleting its character diagonal. Neither operation increases the Frobenius norm. The residue matrix, with prefactor \(H/(L\sqrt p)\) and the two row DFT normalizations as before, is supported on \(z'=(e'/e)z\bmod p\). A cell fixes \(T\bmod p\), so has \(O_*(LV/H)\) \(T,s\) pairs, and size \(O_*(V/\sqrt p)\). There are at most \(p-1\) cells. The bound is \(O_*(V)\) per \(e,e'\) and \(O_*(V B^2)\) after their sum.

**Principal \(\vartheta\): the true \(\chi=\chi'\) diagonal.** Here \(\bar\chi(a)\chi(a)=1-{\bf1}_{p\mid a}\). Use the original common AP \(a\equiv s A_0\bmod L\) minus its \(p\mid a\) sub-AP (unique class modulo \(Lp\)), not a square-root Gauss bound. The full AP gives amplitude \(H/L\) and modulus \(q_b=L\) in (4); the sub-AP gives \(H/(Lp)\) and \(q_b=Lp\). In both cases the unrestricted \(T\) count is \(O_*(q_b V/H)\), because the same nonzero determinant divisor bound applies. The phase \(\chi(e/e')\) has unit norm and there is the row normalization \(1/(p-1)\). Hence a diagonal character entry is \(O_*(V/p)\) per \(e,e'\), also sufficient for the \(O_*(V B^2)\) block bound. This estimate keeps the signed AP difference; the absolute bound on its two pieces does not use positivity.

With \(p\) fixed, all \(b'=j'p\) have a total at most \(O(J_*^2)\) possible \((b',t')\), since \(\sum_{j'\lesssim J_*}j'\lesssim J_*^2\). The relative shared-\(u\) and shared-\(r\) operator bounds now are \(HJ_*^2/N\) and \(HJ_*^2/V\), with respective worst exponents \(-.069575\) and \(-.10971\) on the same closed frame. This argument addresses a separate row mask from §3; masks are group-level and may be combined by exact partition and the operator triangle inequality.

## 5. Identical \(c\): positivity before any signed off-diagonal bound

All blocks with \(c=c'\) are a direct sum on the row space; the \(c\) block is the positive \(M_c M_c^*\) from the very same map (1), retaining every \(p,p'\) and every tail. Thus the norm of the direct sum is bounded by the largest \(\operatorname{Tr}(M_c M_c^*)\), not the sum in \(c\). At a fixed \(c\), there are \(O_*(N)\) samples and \(O(BJ_*)\) pairs \((b,t)\); the \(p-1\) in (1) absorbs the number of characters. Triangle within one row bounds the squared short factor by \(O_*(B^2)\), and there are \(O(VH)\) smooth long/digit columns. Hence the trace is \(O_*(C_0 H B^3 J_*)\), giving relative norm \(\ll_* H^2 B J_*/C_0\), whose worst exponent is \(-.124645\). This is an actual positive block, not an assertion for its arbitrary signed restrictions.

Together §§3–5 pay the exact union \(u=u'\) or \(r=r'\). The moduli are products of one prime on each of two strictly separated scales, so cross identification of those two primes cannot occur.

## 6. Two additional genuine row incidence masks, after the union

For a given \(c\), the unit \(x_0\) recovers \(d_0,g\): equality of two \(x_0\)'s gives an integer equality \(g d_0'=g'd_0\) since \(FN\ll c\); the two true primes \(d_0,d'_0\) exceed \(g,g'\) and hence coincide. For fixed \(\delta,u,d_0\) the genuine \(\ell\) is unique as in §1, so it is also a row label.

First retain \(d_0=d'_0\) after deleting the shared-level union. In particular \(c\ne c'\). For each \(c'\) the fixed \(d'_0\) allows at most one \(\ell',g',x'_0\) in the same \(\delta\)-profile. There are \(O_*(C_0)\) choices of \(c'\), so the signed row Schur bound is at most the shared-\(u\) count \(O_*(N V \, B J_*)\), summed separately for the distinct and same \(p\) proofs. Removing already treated true level equalities only reduces block counts; no character-level truncation is involved.

Second, after these deleted masks, retain \(\ell=\ell'\) and \(p=p'\) together. For fixed \(c'\) and \(\ell'\), there are at most \(O(F)\) actual \(g'\) and hence at most \(O(F)\) sample rows. With \(p=p'\) the \((b',t')\) count is \(O(J_*^2)\), so the relative Schur bound is \(H F J_*^2/N\), worst exponent \(-.00934\). This does **not** pay shared \(\ell\) with distinct \(p\), or shared \(p\) alone. In both extra masks the restrictions depend on the complete row-group labels, so the character blocks of §§2/4 stay intact.

After these exact masks, the unequal-left, unequal-\(d_0\) row covariance remains open (with the stated single mixed \(\ell,p\) overlap also removed). This is still only the independent common long-digit sufficient operator.

Checker: `python -B collab/dot/check_first_box_native_j_common_digit_shared_levels.py`.

[Finite CRT, row incidence and frame audit](check_first_box_native_j_common_digit_shared_levels.py).
