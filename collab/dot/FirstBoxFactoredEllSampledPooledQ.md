# Optimal pooled q-coefficient square in the sampled four-right cusp

This is an **actual coefficient bound** for the four-distinct, n-nonzero remainder of the positive sampled cusp reduction 316a2f3f. It is not an estimate for the remaining spectral trace. The positive enlargement in that reduction has already removed \((d,q)=1\), so no d-dependent q-selector has to be moved across a signed or spectral sum. Keep \(b\) fixed, \(q\asymp Q=S/b\), and the original \(q\)-unit gates and signed digit caps. All right prime dyads and q-dyads are comparable to those scales; their actual intervals need not coincide. The digit roles can use different sign supports or smaller caps inside the same \(O(K)\) integer envelope. It suffices here to assume \(S^{1/3}\ll K\ll S^{2/3}\), with the endpoint constants harmless; certainly this contains the remaining top digit range (smaller K already has the full-moment bound).

For ordered distinct primes \(\mathbf r=(r_1,\ldots,r_4)\), \(m=\prod_i r_i\), and signed nonzero digits \(u_i\) in their actual supports, put \(B_m(\mathbf u)=\sum_i u_i m/r_i\). At each \(r_i\), the sum reduces to \(u_i m/r_i\), a unit, so \(B_m\ne0\), and each fixed \(qk=B_m\) has at most one actual signed digit tuple for these ordered primes. This uses that the signed digit envelopes have width strictly less than every \(r_i\). Define the **pooled** coefficient
\[
 \beta_{\mathbf r}(k)=
   \sum_{\substack{q\asymp Q,\ (q,A m)=1\\q k=B_m(\mathbf u)}}
      \frac{q}{Q}w_q(q/Q)\prod_{i=1}^4\psi_{i,r_i}(u_i/K),
      \qquad k\in\mathbb Z\setminus\{0\}.
\]
Arbitrary preassigned bounded q and slot weights on the same support are permitted in this square bound. Fixed \(r\mid b\) deletions are simply kept. The actual arch \(W_d(d/N)\widehat W_h(nP_*/d)\) and cusp phase \(S_d(n,A k\overline{b m})\) no longer depend on q after this pooling. The outer scalar is \(Q P_*/d\). There is no replacement of any prime or q coefficient by a signed mean. The estimate is
\[
                 \sum_{\mathbf r}\sum_{k\ne0}|\beta_{\mathbf r}(k)|^2
                        \ll_\epsilon A^\epsilon S^4 K^4 .
\]
If different ordered tuples are combined at the same m, the additional Cauchy cost is at most \(4!\). By contrast direct Cauchy on the q-sum and divisor counting give \(Q\) times this scale.

## 1. Exact collision and local digit lattices

After bounding the exact square by absolute records, a collision has \(q k=B_m(\mathbf u)\), \(q' k=B_m(\mathbf u')\). Write \(q=g a,\ q'=g a'\), \((a,a')=1\), and dyadically \(a,a'\asymp U\), \(1\ll U\ll Q\); the bounded endpoint \(a=a'=1\) is included. All units at right primes are inherited from the actual q and q' gates. At every slot
\[
       a'u_i-a u_i'=r_i j_i,\qquad j_i\in\mathbb Z,\qquad
       \sum_{i=1}^4 j_i=0 .
\]
Indeed the local divisibility follows by reducing \(a'B_m(\mathbf u)-aB_m(\mathbf u')=0\) at \(r_i\), and the same exact equality of the **integers**, not only CRT residues, gives the zero sum after division by m. After fixing ordered right labels and both digit tuples and \(a,a'\), recover \(g\) as a divisor of the nonzero \(B_m(\mathbf u)\). Then \(q,q',k\) are fixed, and inadmissible dyads, level units or original endpoints simply reject the witness. In particular there is no independent \(Q/U\) count for g.

Put \(D_K=1+K^2/S\). At fixed \(a,a'\), the signed digit pairs in each containing symmetric square \([-C_0K,C_0K]^2\) belong to the lattice \(a'u-a u'=0\bmod r\) of index r. If it has two independent vectors in the square, the number is \(O(D_K)\) per r. For an explicit count choose a shortest nonzero lattice vector \(v\), primitive in the lattice. The parallel lines are spaced by \(r/|v|\); at most \(O(1+K|v|/r)\) meet the square, and each contains \(O(1+K/|v|)\) points. Rank two gives \(r\ll K|v|\), since a point independent of v lies in the square, and \(|v|\ll K\); the product is \(O(1+K^2/r)\). Thus rank two costs \(O(SD_K)\) per slot after summing r.

In rank one, any genuine nonzero pair is a multiple of the ambient primitive signed vector \((x,y)\) of height \(J\ll K\). The multiple is nonzero and \(<r\) in absolute value, so \(r\mid a'x-a y\). If this carrier is nonzero, fix the vector and recover r divisor-wise. There are \(O(J^2)\) vectors in a dyadic shell and \(O(K/J)\) actual multiples, so its total over r and directions is \(O_\epsilon(A^\epsilon K^2)\), encompassed by \(A^\epsilon S D_K\). If the carrier is zero, the direction is \(\pm(a,a')\) precisely; its cost is \(O(SK/U)\), and it can occur only for \(U\ll K\). The zero vector is never one of the signed digit slots. This also treats rank-one directions much shorter than \(S/K\), without replacing them by a generic rank-two cap.

## 2. Use the global sum of the four j_i on genuinely large a,a'

For \(U\ll K\), let \(j_*\) be the number of the special common directions \(a'x-a y=0\). Sum the other ranks with \(A^\epsilon S D_K\), and use the divisor witness for g. Since there are \(O(U^2)\) admissible \(a,a'\), the total for that dyad and count is at most
\[
        O_\epsilon\!\left(A^\epsilon S^4
                    U^2 D_K^{4-j_*}(K/U)^{j_*}\right).
\]
For \(j_*=0\) use \(U\ll K,\ D_K^4\ll K^2\). For \(j_*=1,2,3,4\) use, respectively, \(U\ll K,\,D_K^3\ll K^2\); \(D_K^2\ll K^2\); \(U\gg1,\,D_K\ll K\); and \(U\gg1\). All are \(O_\epsilon(A^\epsilon S^4K^4)\).

For \(U\gg K\) no zero \(j_i\) is possible for a true digit pair: it would be a nonzero multiple of \((a,a')\). Fix the first three local records by the rank bounds above, so \(j_4=-j_1-j_2-j_3\) is an exact signed integer. If it is zero, or its magnitude exceeds \(O(U K/S)\), there are no fourth witnesses. Otherwise put \(w=(a,j_4)\). The last equation \(a'u_4-a u_4'=r_4 j_4\) implies \(w\mid u_4\), and for each \(u_4\) it puts \(r_4\) in one progression modulo \(a/w\); \(u_4'\) is then uniquely determined. Since \(w\le|j_4|\ll UK/S\), the number is
\[
 (1+K/w)(1+S w/U)\ll K S/U
                    \qquad(U\ll Q\ll S).
\]
Both signs, the short interval endpoints, and the possible \(\gcd(a,j_4)>1\) are included. Distinctness and prime restrictions in the last slot can only lower this count. Thus the dyad costs
\[
          \ll_\epsilon A^\epsilon U^2(SD_K)^3 KS/U
           \ll_\epsilon A^\epsilon S^4 K S D_K^3
           \ll_\epsilon A^\epsilon S^4 K^4 .
\]
The last inequality follows from \(D_K^3 S\ll K^3\) on \(S^{1/3}\ll K\ll S^{2/3}\) (check separately \(K^2\le S\) and \(K^2>S\)). Summing the logarithmic dyads proves the pooled square. **Omitting the exact zero-sum of the j_i** incurs a spurious loss at large \(U\) precisely in the near-top regime.

Nothing in this proof estimates the opposite-cusp trace against these pooled coefficients. In particular it gives no full sampled fourth bound and says nothing about the different, post-\(\nu\)-Poisson four-distinct h comparison.

[Exact collision, lattice endpoints, and corner checker](check_first_box_ell_sampled_pooled_q.py).
