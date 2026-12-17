# Short local shifts in the weighted ell-dual energy

This is an error estimate in a **weighted quadratic energy** for the actual regular both-active factored ell-dual of 4c12e45d and the exact residue shift of 89999ff9. It is not a mask on the original signed linear sum. It keeps \(p\) composite, the true \(p/\delta\) axis, both signed \(g\)-slots, and the fixed actual prime and b-cap families. The remaining wide shifted covariance is open.

## 1. Weighted energy and the exact shifted correlation

Write \(j=dp\), \(e_*=p/\delta\), \(L=FS\), and \(P\asymp j/L\). Use the same common real modes and exact additive tag shift as in 89999ff9:
\[
 v=\nu+s j/\delta,\qquad s\bmod\delta,\qquad
 H_p(v)=\sum_{(g,p)=1} a_g e_p(-v\bar g).
\]
The \(g\)'s are on the actual signed short dyad, \(|a_g|\ll A^\epsilon\), and there are \(O(G)\) of them. The joint arch and the true unit gates have already been separated there; in particular \(g\) remains a unit at composite \(p\). Use the same \(\mathcal G_j(v)\) of the distinct right pair, and write it as
\(\sum_{x\bmod j} F_j(x)e_j(vx)\),
where \(F_j\) is the true unit-padded function
\[
 F_j(x)=
 1_{(x,j)=1}
  \left(T_1(j,A\bar x)\overline{T_2(j,A\bar x)}
             -T_{\rm diag}(j,A\bar x)\right).
\]
The two hat families are the fixed original right modes; the same true prime in the two slots is subtracted in \(T_{\rm diag}\). Define \(F_j^\circ=F_j-j^{-1}\sum_x F_j(x)\) on **all** residues, including the originally padded nonunits. This is an additive Haar subtraction. It changes only \(v=0\bmod j\), excluded by the actual both-active condition \(d\nmid\nu,\ e_*\nmid\nu\), so it does not change the weighted energy. Denote
\[
 {\cal C}_j(a)=\sum_{x\bmod j}F^\circ_j(x)\overline{F^\circ_j(x+a)},\quad
 {\cal P}_\delta=\sum_{\substack{d,p\\\delta\mid p}}\|F^\circ_{dp}\|_2^2 .
\]
The weights and actual unit conditions in the \(d,p\) support are as in 89999ff9.

Instead of placing \(H_p\) in the first Cauchy factor, keep \(|H_p(v)|^2\) in the energy. For each \(\delta\) use
\[
 E_\delta=\sum_{\substack{d,p\\\delta\mid p}}\sum_{s\bmod\delta}
 \sum_{\nu\in\mathbb Z} W(\nu/L)\,
 1_{d\nmid\nu,\ e_*\nmid\nu}\,
       |H_p(v)|^2 |\mathcal G_j(v)|^2.
\]
Here \(W\) is a fixed nonnegative smooth decaying envelope. It can be chosen positive with sufficiently many polynomial powers so that the first Cauchy factor, which sums the squared actual ell arch divided by \(W\), is \(O_\epsilon(A^\epsilon NSL)\), uniformly with all retained bounded modes. This uses the true Schwartz ell-Poisson envelope, rather than a sharp truncation in \(\nu\). The normalized linear work before target division is bounded by
\[
    O_\epsilon(A^\epsilon)\sqrt{N/F}\sum_\delta \delta^{-1} E_\delta^{1/2}.
\]
Indeed the prefactor is \(P/(j\delta)\asymp1/(FS\delta)\), and the number of \(d,p,s\) is \(O(NS)\) at fixed \(\delta\), by the actual \(p\)-divisor tag. This establishes the relation only for the whole energy, not for separate frequency or shift terms.

For clarity, the exact shifted identity for \(E_\delta\) is as follows. Expand the two g-slots, put
\[
   h_g=-d(\bar g_1-\bar g_2)\pmod j
\]
using inverses modulo \(p\); any chosen integer representative is a multiple of \(d\). The phase of the term \(x,x'\) is \(e_j(v\lambda)\), \(\lambda=x-x'+h_g\). Summing \(s\bmod \delta\) first gives \(\delta\,1_{\delta\mid\lambda}\). Expand the both-active selector by inclusion-exclusion over \(k\in\{1,d,e_*,de_*\}\) with signs \(\epsilon_k=1,-1,-1,1\) respectively, and Poisson on the whole progression \(\nu\in k\mathbb Z\):
\[
 \sum_{\nu\in k\mathbb Z} W(\nu/L)e_j(\nu\lambda)
 =\frac L k \sum_{h\equiv\lambda\ (j/k)}\widehat W(-Lh/j).
\]
All four \(j/k\) are divisible by \(\delta\), so the previous shift condition is now exactly \(\delta\mid h\). Solving for \(x'\) yields
\[
 E_\delta=\delta L
 \sum_{\substack{d,p\\\delta\mid p}}
 \sum_{g_1,g_2}a_{g_1}\overline{a_{g_2}}
 \sum_{k\in\{1,d,e_*,de_*\}}\frac{\epsilon_k}{k}
 \sum_{\substack{h\in\mathbb Z\\\delta\mid h}}
    \widehat W(-Lh/j)
     \sum_{m\bmod k}{\cal C}_j\!\left(h_g-h+m j/k\right).
\]
The original \(g\)-unit gates and both active axes are unchanged. This representation is also valid when \(p\) is composite; no inverse has been taken across a nonunit.

## 2. Short local shifts as an error in this energy

Let \(H_*=A^{.2190}\). Remove from the displayed shifted energy the union of \(h=0\) or either of the centered local conditions on \(a=h_g-h+m j/k\):
\[
                           |a|_d\le H_*,\qquad |a|_p\le H_*.
\]
Here the notation \(|a|_q\) is the least absolute integer representative modulo \(q\), also for composite \(q\). The Schwartz tail in \(h\) allows \(|h|\ll P A^\eta\) **before** the following counting, uniformly in the actual \(j\)-dependent scale. Indeed \(\widehat W(-Lh/j)\) has arbitrary decay in \(h/P\); even the absolute full sum of correlations is at most a polynomial times \(\|F_j^\circ\|_2^2\) and \(\#g\)-powers. Choose the tail derivatives large and \(\eta>0\) small enough that this geometric range is less than both \(d\) and \(p\) by a fixed factor eventually. Similarly \(\delta\le A^{.10}\ll P\).

For each fixed \(j,g_1,g_2,k\), count \((h,m)\) with **weight \(1/k\)**. The single \(h=0\) has total weight 1. For the local p-short arc:

* If \(k=1\) or \(d\), \(j/k\) is divisible by \(p\). The shift is independent of \(m\) modulo \(p\), and \(h\) runs in steps of \(\delta\) in an interval shorter than \(p\). A translated centered p-arc may wrap, but gives \(O(1+H_*/\delta)\) possible \(h\)'s after allowing its two ends.
* If \(k=e_*\) or \(d e_*\), the step \(j/k\) modulo \(p\) is \(d\delta\) or \(\delta\). Its orbit is the subgroup of step \(\delta\) since \((d,p)=1\). Over \(m\bmod k\) each of the \(e_*=p/\delta\) orbit points occurs once or \(d\) times respectively. Thus for each \(h\) the weighted count is \(O((1+H_*/\delta)/e_*)\); multiply by \(O(P A^\eta/\delta)\) values of \(h\) and use \(P A^\eta/p\ll1\). The argument covers arbitrary prime powers in composite \(p\).

For the local d-short arc:

* If \(k=1\) or \(e_*\), \(j/k\) and \(h_g\) are divisible by \(d\); the centered condition is just the short \(h\)-arc, giving \(O(1+H_*/\delta)\).
* If \(k=d\) or \(de_*\), the step \(j/k=p\) or \(\delta\) is a unit modulo \(d\), with \(m\bmod k\) uniform on the \(d\) residues. For a fixed \(h\) the fraction is \(O((1+H_*)/d)\); after the \(h\)-sum the upper bound is \(O(1+H_*/\delta)\) since \(P A^\eta/d\ll1\).

Thus a disjoint assignment of the indicated union has the same uniform bound. Since
\(|{\cal C}_j(a)|\le\|F_j^\circ\|_2^2\)
by translation and Cauchy, the absolute energy part in this union is
\[
 |E_{\delta,\mathrm{short}}|
       \ll_\epsilon A^\epsilon\,\delta L G^2
                      (1+H_*/\delta)\,{\cal P}_\delta .
\]
Pinned #516(1) on the two fixed cap families, with the genuine same-prime subtraction (as in 89999ff9), gives
\(\sum_\delta{\cal P}_\delta\ll_\epsilon A^\epsilon N S^5K^2\):
additive Haar is an \(L^2\) contraction; repeated \(j=dp\) factorizations and true tags each only have divisor multiplicity. The p-unit support is inside the nonzero \(y\bmod j\) test, so no physical origin is used. No active selector is smuggled into this full energy input. Taking square roots in the weighted Cauchy bound and applying Cauchy across \(\delta\) with weights \(1/\delta+H_*/\delta^2\) gives target ratio
\[
       \ll_\epsilon A^\epsilon \frac{G K}{N}\sqrt{1+\log A+H_*},
                    \qquad \text{target }N^2S^3.
\]
At \(H_*=A^{.2190}\) the exponent is at most \(-.000080\). All tails and arithmetic \(A^\epsilon\) factors are chosen below this strict margin. One may bound the short error in \(E_\delta\) this way and use the remaining signed wide energy plus its absolute error inside its nonnegative square-root; this does not define a new linear lift selector.

## 3. What still has sign

The \(g_1=g_2\) part on the entire \(h\)-line is the **unweighted** short both-active energy multiplied by the diagonal \(g\)-mass. It is not estimated here for wide \(h\). Although the local d-shift is unaffected by \(h_g\), the true p-coordinate shift is \(h_g-h+m j/k\), with the genuine reciprocal g-difference, and its wide part can have either sign. Both wide local shifts and the actual right-prime mixed covariance remain. No cancellation of all wide energy or of the signed linear factored-clock term is asserted.

[Finite shifted projector and local orbit checker](check_first_box_ell_shift_energy.py).
