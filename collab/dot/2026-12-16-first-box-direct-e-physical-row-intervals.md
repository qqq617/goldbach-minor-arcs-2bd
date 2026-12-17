# Direct E: short right-frequency intervals adaptive to a physical left row

Use the actual original direct E sample of [574](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/574-removing-repeated-sample-columns.md), scales of 534. Left physical row \(x_u=-A\bar\ell\bmod u\), right physical column \(y_r=A g\overline{u-\ell g}\bmod r\). Here \(u,r\) are the original primes, \(P F=N\), \(c=ur\asymp C=NS\), \((ur,A)=1\), and \(d=u-\ell g\) is nonzero with \(|d|<r\). Allow arbitrary bounded actual sample weights on any subset (and the optional global column deletion of 574). Let \(U_c\) be the same actual complex centered right matrix or any matrix satisfying the known complete estimate \(\sum_c\|U_c\|_{\rm F}^2\lesssim C^2(SH)^2\). No new projection of its samples is assumed. All norms count physical positions, with the unit sets optionally filled by zeros.

## 1. Physical row separation, and the true deletion cost

For fixed \(u,\ell\), two different true \(g,g'\) have right columns separated modulo \(r\) by \(j\) only when
\[
 r\mid A u(g-g')-j(u-\ell g)(u-\ell g').
\]
If \(|j|\le\Delta<u\), this is a nonzero integer: at \(j=0\) the assertion is immediate; otherwise reduce modulo \(u\), where \(g,g',\ell,j\) are units. That test uses the actual scaled column \(A g/d\); \(A\) is permitted in the bound on the height. Given \(u,\ell,g,g',j\), at most divisor-level true \(r\) are possible. Delete every endpoint of such a same-row pair. The total deleted mass is
\[
 \sum_c\|E_c-E_c^{\rm sep}\|_{\rm F}^2
       \ll A^\epsilon \Delta N P F^2
       = A^\epsilon\Delta N^2F.
\]
There is no extra summation over \(r\), and the two left labels must be the **same** \(\ell\). On one real physical row the original \(g\)-map is injective, by the same difference formula at \(j=0\) modulo \(r\). The contribution of the deleted part to the direct pairing \(\sum_c\langle U_c,E_c\rangle/\mathcal D\), \(\mathcal D=N^2 S^3\), has squared bound
\[
      \ll A^\epsilon\,\Delta F H^2/S^2 .                 \tag{1}
\]
Indeed this is \(C^2(SH)^2\cdot\Delta N^2F/\mathcal D^2\). At \(\Delta=A^{.26}\), the exact worst joint exponent in (1) is \(-.007165\). No positive change of the signed pairing is made; this is an absolute Cauchy error.

The same proof permits the reciprocal right coordinate \(A/y_r=u/g-\ell\) on the true units. For fixed \(u,g,g'\) the gap condition in this coordinate is \(r\mid u(g'-g)-jgg'\); it is independent of \(\ell\). One can delete such \(g\) labels at a level for all its left rows, with the same \(P\) multiplier in the count. A finite union of the two kinds of physical deletions is valid. Define the right permutation at the physical nonunit by sending \(0\) to \(0\); the actual sample never hits this point.

## 2. Row-adaptive interval projections on the same signed pairing

On each physical left row \(x_u=-A\bar\ell\) choose a possibly different cyclic interval \(I_{u,r,\ell}\subset\mathbb F_r\), its length at most \(K\). The choice may depend on all available tables on that row. Project \(U_c\) on that row into the additive right frequencies of \(I_{u,r,\ell}\), in either of the two right coordinates from §1, chosen consistently with the deletion there. A projection into a fixed set on a given row is orthogonal on the full \(r\) coordinates; the direct sum of these independent row projections is still contractive in Frobenius norm. In particular zero-filling and a pre-existing unit-centered \(U_c\) present no difficulty: the projected matrix need not itself be centered or remain supported on units, but it is paired with the same \(E\).

For a separated weighted row \(e=E_c^{\rm sep}(x,\cdot)\), the interval Gram gives
\[
 \frac1r\sum_{b\in I}|\widehat e(b)|^2\ll
       \left(\frac Kr+\frac{1+\log r}{\Delta}\right)\sum_y|e(y)|^2 .
\]
For an elementary proof, expand the square and bound each off-diagonal geometric sum by \(\min(K,O(r/|y-y'|_r))\). In a separated cyclic configuration the \(j\)-th nearest nonzero displacement has size \(\gg j\Delta\). Schur (or \(2|e(y)e(y')|\le |e(y)|^2+|e(y')|^2\)) gives the displayed bound. This remains uniform in the position of \(I\). The row-restricted projection of \(U\) may be moved onto \(E\) by orthogonality; sum these row estimates and use \(\sum_c\|E_c\|_{\rm F}^2\ll CN\). Thus the selected pairing on \(E^{\rm sep}\), normalized by \(\mathcal D\), has squared upper bound
\[
 \ll A^\epsilon \frac{H^2}{S}
                  \left(\frac KS+\frac{1+\log S}{\Delta}\right). \tag{2}
\]
For the same pairing on original \(E\), add (1) in squared form at constant cost, using contractivity on the deleted part. In particular \(K=A^{.2948}\) and \(\Delta=A^{.26}\) are allowable: the exact mixed corner exponent for the term \(H^2K/S^2\) is \(-.000100\), not obtained by taking unrelated maxima. Choose all auxiliary power losses smaller than the strict margins.

The claim is an arbitrary **one interval per real physical row**; it is not one interval per left Fourier frequency, and does not place the actual bulk of \(U\) inside any such family. A union of \(M\) intervals admits the explicit version with total \(K\) and \(M(1+\log S)/\Delta\) in place of the second term, if needed. No inference is made on cross-correlations across a dense partition of all right frequencies or on D8. The retained dense direct-E pairing is unresolved.

[Exact gap and endpoint checks with finite numerical interval checks](check-direct-E-physical-row-intervals.py).
