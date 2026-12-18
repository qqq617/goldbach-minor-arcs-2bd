# Genuine shifted \(\kappa\)-diagonal in the short-clock quartic

**Scope.** In the actual positive sufficient norm [short-clock criterion], first split off \(v=v'\) and the already paid same-prime \(j\)-Gram on \(v\ne v'\). Expand the square of the remaining distinct-prime \(j\)-Gram, at its true smooth weight, on the original good inverse rows \(L_0=A\bar k_0\bmod |z|\). Keep only the literal phase mask \((z,q q')=1,\ h\bar q\equiv h'\bar q'\pmod{|z|}\) defined below. This genuine piece of the positive-moment expansion is strictly small at the **quartic target**. The mask is a contribution to the expanded square, not a separately positive norm. Neither the unequal-residue complement nor any branch \((z,qq')>1\) is estimated here; no bound of the whole positive rectangle, original comparison, or any other parent follows.

## 1. Exact \(j\)-Poisson and the identified mask

Use all notation and top dyads of [short-clock criterion]. In particular \(|z|\asymp B,\ v,v'\ll_*F,\ J=D^2/H\), and \(L_0\) is the actual representative in \(0\le L_0<|z|\). Here \(q=p_1p_2\) and \(q'=p_3p_4\) are the ordered prime products of the two different copies of the **distinct-prime** \((v,v')\) \(j\)-Gram, with \(p_1\ne p_2,\ p_3\ne p_4\); these are not structural fixed prime labels. The \(p_1,p_3\) marks evaluate the \(v\) clock, the \(p_2,p_4\) marks the \(v'\) clock. Each slot has its own actual \(p_i\nmid K_v\) or \(p_i\nmid K_{v'}\) unit gate. Let \({\cal K}_q\) be the unique CRT value of \(K_v\bmod p_1,\ K_{v'}\bmod p_2\), and similarly for \({\cal K}_{q'}\).

In the unit-\(z\) mask, the affine \(j\)-roots of the two genuine clock tests have combined residue
\[
 \lambda_q=\overline{\sigma z}\big(A\overline{{\cal K}_q}-L_0\big)\pmod q.
\]
Each \(j\)-period center keeps only its nonzero local \(j\)-frequency. Thus the exact smooth \(j\)-Poisson of the pair is
\[
 \frac{J}{q}\sum_{\substack{h\in\mathbb Z\\(h,q)=1}}
       \widehat U(-Jh/q)\,
       e_q\big(\sigma h L_0\bar z-\sigma A h\bar z\,\overline{{\cal K}_q}\big),
                                                               \tag{1}
\]
where \(U(j/J)\) is the actual Hilbert weight in [short-clock criterion]. This convention uses \(h\equiv\) the finite \(j\)-frequency. Consequently \(0<|h|\ll_*H\) with arbitrary Schwartz tails; no zero Fourier label occurs. The second copy is complex conjugate, uses \(h'\) and \(q'\), and has the same first residue sign before conjugating. Smooth top cutoffs may be softly enlarged by arbitrary small powers; choose them so \(H\ll_*D\) survives and discarded frequency tails, even summed with polynomial weights before restricting the mask, are arbitrary-power small. Prime/mode weight coefficients here are independent of the inverse-row labels.

For either sign of the actual \(z\), exact reciprocity is
\[
 e_q(\sigma h L_0\bar z)
   =e_z(-\sigma h L_0\bar q)\, e\!\left(\frac{\sigma h L_0}{q z}\right),
 \qquad e_z(x)=e(x/z).
\]
Use inverses modulo the positive absolute modulus and the **signed** \(z\) in both phases. Thus the named mask \(\kappa=\kappa'\), with \(\kappa=h\bar q\bmod |z|\), \(\kappa'=h'\bar q'\bmod |z|\), cancels the genuine inverse-row phase exactly, without assuming \(L_0\) is a unit at \(z\). The remaining real factor is
\[
 e\!\left(\frac{\sigma L_0}{z}(h/q-h'/q')\right)
     =1+O_*(1/J),
\]
since the actual \(|L_0/z|\le1\) and both Fourier coefficients have the true aperture \(H/D^2\). This approximation is **only on the κ-diagonal**; its uniform error is paid by absolute count below. The same mask is exactly \(|z|\mid\Delta\) with \(\Delta=h q'-h'q\).

## 2. Distinct primes and an actual inverse-row cancellation

Suppose all four actual primes are distinct. Since \(h\) and \(h'\) are primitive at their denominators and the denominators are distinct, \(\Delta\ne0\). At fixed primes and \(h,h'\) the genuine signed \(z\) therefore has only divisor-many choices. There is no free \(B\) assignment to \(z\) in this arm. For each fixed such \(z\), \(v,v'\), the remaining product in (1) and its conjugate is a tensor product of **four one-pole functions** in \(k_0\): at \(p_i\) it is \(e_{p_i}(c_i\overline{k_0+z v_i})\) on the unit domain, and zero at the pole. Here \(v_i\) is its true \(v\) or \(v'\), and \(c_i\in U_{p_i}\) since \(A,z\), the other prime in its \(q\) pair and the corresponding \(h\) or \(h'\) are all units there. Its exact sign is the one from (1): the product over \(q\) has numerator \(-\sigma A h\bar z\), the \(q'\) product \(+\sigma A h'\bar z\). No amplitudes involving \(L_0\) remain except the separately bounded \(O_*(1/J)\) remainder.

The inverse sample is exactly \(0\le k_0<|z|,\ (k_0,z)=1\). Restoring the previously removed divisor-many clock-zero \(k_0\)'s in this particular bounded phase costs only \(O_*(1)\) per \(z,v,v',q,q',h,h'\); subtract those actual rows again. Now apply the exact Möbius expansion of \((k_0,z)=1\) and write \(k_0=d u\), \(d\mid z\), \(0\le u<|z|/d\). In particular \(d\) is prime to all four right primes; the local unit exclusions remain the actual poles. The large-\(d\) tail at \(d>A^{.035}\) has total length \(O_*(B A^{-.035})\): \(d\mid |z|\) so this interval has length \(|z|/d\ge1\) with no extra endpoint.

For \(d\le A^{.035}\) set \(L=|z|/d\). Use ordinary van der Corput on integer shifts \(p_1 m\) in \(u\), with \(1\le m\le L/(2p_1)\) up to harmless floor conventions. This count is a positive power and is \(\ll_*B/D \ll D\), so \(p_i\nmid m\) at all three other primes. At the preserved \(p_1\) the shifted product is exactly its unit indicator: the rational phase cancels but its pole remains. One may complete over the three other primes after subtracting this one \(p_1\)-progression, which costs \(O(L/D+1)\) in the correlation. At each other prime, the two shifted poles are distinct since \(d,p_1,m\) are units there, and their residues have nonzero coefficients. Its complete correlation, even with an arbitrary additive completion frequency, is \(O(\sqrt{p_i})\) by the ordinary Weil bound for additive rational phases with two distinct simple poles; exclusion of those exact poles is part of this sum. The polynomial linear completion term does not cancel their simple poles. By CRT and Fourier completion of the actual shifted interval, the three-prime correlation is \(O_*(D^{3/2})\), uniformly in \(m,d,v,v'\). No four-prime complete bound or false extra \(p_1\)-period is used.

The resulting absolute \(k_0\)-sum for fixed \(z\) is
\[
 O_*\left(D^{3/4}\sqrt B+\sqrt{DB}+B D^{-1/2}
                      +B A^{-.035}\right).                   \tag{2}
\]
Indeed per \(d\), the squared van der Corput bound is
\(O_*(L D+L D^{3/2}+L^2/D+L)\) when the number of shifts is \(L/p_1\). Sum the resulting terms over the exact \(d\mid z\), including the explicit high tail. Restoration of the finitely many removed rows contributes the smaller \(O_*(1)\) separately. The approximate real factor's correction costs \(O_*(B/J)\) instead of (2); this uses the actual \(\kappa\)-recovered \(z\) and does not pass a nonsmooth \(L_0(k_0)\) weight through van der Corput.

The two outside factors are \(J^2/(q q')\asymp J^2/D^4\), and the total prime-tuple bound is \(O(D^4)\), with \(O_*(H^2)\) choices of the signed nonzero pair \(h,h'\) and \(O_*(F^2)\) clock pairs. One \(B\) is precisely saved by the recovered \(z\), before applying (2) at its genuine value. Relative to the total target \(B^2 F^2 J^2/a^2\) after the actual \(z\) shell, the four-distinct main term is
\[
 O_*\big(a^2 H^2 D^{3/4}/B^{3/2}\big).
\]
The accompanying ratios are \(a^2H^2\sqrt D/B^{3/2}\), \(a^2H^2/(B\sqrt D)\), \(a^2H^2 A^{-.035}/B\), and \(a^2H^2/(BJ)\); all are strictly smaller at the true closed frame. The exact worst hard exponent is \(-.012295\), with room for arbitrary small soft Fourier and divisor costs. No amplitude on the \(X\)-pool or an average over \(A\) is used.

## 3. Remaining allowed overlaps inside this κ mask only

If \(q,q'\) share precisely one right prime, the determinant \(\Delta\) is still nonzero by exact primitivity, so \(z\) is still read from it. There are \(O(D^3)\) prime tuples and the outside factor remains \(O(J^2/D^4)\). The trivial \(O(B)\) \(k_0\) count gives ratio \(O_*(a^2H^2/(BD))\), strict at \(-.181180\); no use of the four-distinct rational correlation is licensed here.

If \(q=q'\), the κ mask implies \(h\equiv h'\bmod |z|\); the true aperture \(H\ll_*|z|\) forces \(h=h'\). There are \(O(D^2)\) prime tuples (bounded arrangements per actual product), \(O_*(H)\) h choices, and one may count all \(O(B)\) choices each of \(z,k_0\). The ratio is \(O_*(a^2H/D^2)\), strict at \(-.191215\). This is the literal same-denominator term of the **square of the distinct-prime Gram**, not its already-paid same-prime \(j\) constituent.

Every overlap above is within the same κ-diagonal projector on the expanded square. The genuine signed \(\kappa\ne\kappa'\) terms keep \(e_z(\sigma(\kappa'-\kappa)L_0)\); neither its inverse dependence nor \(z\)'s free count can be canceled by the present argument.

[short-clock criterion]: first-box-uncut-h1-short-clock-norm-criterion.md
