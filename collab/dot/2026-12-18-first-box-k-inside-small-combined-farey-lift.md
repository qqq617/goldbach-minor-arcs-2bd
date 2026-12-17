# A small combined Farey lift in the high-right contracted comparison

This is a true additional strict sector of the positive contraction used in f03c0149 and its left \(t\)-Poisson chart 0e9ade6c. The right frequency has its already declared high multiplier (so every included \(\nu\) is nonzero modulo its own prime). The claim is an absolute bound on a literal part of that opened signed formula and not an estimate for generic wide \(j\) or a transfer into a previously masked comparison.

Use the signed left \(t\)-Poisson kernel of 0e9ade6c, on \(T\asymp NS\):
\[
\frac{T}{u}\widehat w\!\left(T\left(\frac j u-\frac{\nu}{r}
                              +\frac{\nu'}{r'}\right)\right)
 S_u\bigl(j,Ag(\lambda'-\lambda)\bigr).
\]
The two right frequency representatives are \(0<\nu<r,\ 0<\nu'<r'\), and \(\lambda\equiv-b/r\pmod u,\ \lambda'\equiv-b'/r'\pmod u\) with the actual short \(b,b'\) caps and local Kloosterman coefficients. Both signs of all lifts are included. Define the literal integer
\[
                      D=j r r'-u(\nu r'-\nu' r).
\]
The existing smooth argument is exactly \(TD/(u r r')\). The ordinary supported \(D\)-scale is \(S\); it is not the earlier left \(j\) scale or a physical \(m\)-gap.

For \(0<|D|\le D_*\ll \min(u,r,r')\), \(j\) is always a unit modulo \(u\), because \(D\equiv j r r'\pmod u\) and \(D\) is nonzero with magnitude less than \(u\). If \(r=r'\), \(D\) is divisible by \(r\), so there is no such hit. If \(r\ne r'\), the exact two residue identities are
\[
 \nu\equiv -D\,\overline{u r'}\pmod r,\qquad
 \nu'\equiv D\,\overline{u r}\pmod{r'} .
\]
The reduced frequency representatives then fix \(j\) uniquely by the defining integer equation. Thus for fixed \((u,r,r',D)\) there is at most **one whole lifted tuple** \((\nu,\nu',j)\), whether \(j\) is outside the already paid short window or not. In particular the deduction is not an assumed uniform density among the Farey rows. It also gives the true right residues \(u\nu\equiv-D\overline{r'}\pmod r\), \(u\nu'\equiv D\overline r\pmod{r'}\); additional high-projector restrictions only reduce the positive bound below.

The zero \(D=0\) is excluded in this sector. For distinct \(r,r'\) the two residues would force both right frequencies to vanish, impossible here. For \(r=r'\), exact zero implies \(j r=u(\nu-\nu')\), hence \(\nu=\nu'\) and \(j=0\) since the difference is shorter than \(r\); this is in the separately paid \(j=0\).

For every tuple just counted, bound the exact shifted arch by its uniform envelope. Weil at the genuine left prime gives \(O(\sqrt N)\) since \(j\not\equiv0\pmod u\), even when the other argument is zero. The two right coefficient sums over the actual \(b,b'\) have product of absolute envelopes \(O_\epsilon(A^\epsilon K^2/S)\), as in 0e9ade6c. Multiplying by \(T/u\asymp S\), then by \(D_*\) possible signed \(D\), \(O(S^2)\) ordered right pairs, \(O(NF)\) left \((u,g)\), and the original \(F\) positive Cauchy cost, gives the normalized bound
\[
                  O_\epsilon\!\left(A^\epsilon
                    \frac{F K^2 D_*}{\sqrt N S}\right).
\]
This applies unchanged to the actual remaining wide \(j\) part by restricting the positive count. In particular \(D_*=A^{.1119}\) pays with margin \(-.000105\), since \(f+2h_H-z/2-\sigma=2.5z+2\sigma+q_*-2\le-.112005\). This uses no estimate on the signs or distribution of the remaining full-scale \(D\) right covariance.

[Exact arithmetic checker](check_first_box_k_inside_small_combined_farey_lift.py).
