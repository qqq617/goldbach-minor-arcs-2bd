# #478 independent-u square: true relative two-mark selectors in the nonzero sector

Work in the exact signed j expansion (3) of [the independent-u natural h-square](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-h-square-u-inside.md). Keep the actual two \(u_a\asymp U_0=U/X\), shared r,s,t1, independent true \(t_2^{(a)}\), exact old source gate and prime weights, and the genuine conditional \(1_{s\mid M_1}-1/s\). Throughout take \(\Delta M_0 M_1\ne0\); no previously paid zero term is reused. We bound genuine selectors that can occur at bulk \(|\Delta|\), not the general distinct small-gcd signed term.

The first mark is **either** \(r\mid\Delta\), **or** \(t_1\mid j\) with \(r\nmid\Delta\). Under either first mark we pay the union of the next conditions:
1. \(s\mid\Delta\);
2. \(t_2^{(1)}\mid\Delta\) or \(t_2^{(2)}\mid\Delta\);
3. \(s\mid M_0\), an independent other digit-carrier mark.

The second marks may be ordered as written (within 2, choose the first passing copy), retaining exclusion of earlier options in both signs of the selected centered contribution. Every bound below also works after extra deletions inside its absolute counting argument. No artificial completion substitutes for either \(t_2\) coefficient.

## 1. Two exact first-mark orders before either short k

At fixed positive \(u_1,u_2\), put \(H_i^{(a)}=H_0^{(a)}+i u_a k_a\), \(J_a\equiv A\overline{H_0^{(a)}}\pmod{u_a t_1}\), where the original \(H_0^{(a)}\) is a unit at both factors. Thus only \(O_*(1)\) choices per actual \(J_a\) in length \(O_*(S U_0)\). Both \(M_0\) and \(\Delta\) are independent of the k's. All counts use the literal sign
\[
 \Delta=u_2J_1-u_1J_2+j u_1u_2,\qquad
 u_1u_2M_i=\Delta H_i^{(1)}H_i^{(2)}
                           -A(u_2H_i^{(2)}-u_1H_i^{(1)}).
\]

If \(r\mid\Delta\), the true \(r\mid M_0\) gives \(u_2 H_0^{(2)}\equiv u_1 H_0^{(1)}\pmod r\), because \(A,u_1,u_2\) are actual r-units. Choose \(H_0^{(1)}\) in its length \(O_*(G U_0)\), then \(t_1,J_1\), r (\(O(S)\)), and \(H_0^{(2)}\) in its one r-class. This last count is \(O_*(GU_0/S)\), with its endpoint included since \(GU_0/S\gg1\) on the bounded-X frame. Choose the actual \(J_2\) as above. Now \(r\mid\Delta\) pins j in one r-class since \(u_1u_2\) are units, hence gives \(O_*(1)\) j choices in \(|j|\ll_*S\). This fixes both \(\Delta\) and \(M_0\) before choosing either k or s. The count so far is \(O_*(G^2 U_0^2 S)\), including the first r and t1 choices.

Alternatively for \(t_1\mid j\), choose the two \(H_0\)'s (\(O_*(G^2U_0^2)\)), shared \(t_1\), both J classes, then j in \(O_*(1)\) ways in the multiples of \(t_1\) (including j=0). Read back r from the nonzero \(M_0\) at divisor cost. This again takes \(O_*(G^2U_0^2 S)\), independently of both k's and s. This second order is stated disjointly with \(r\nmid\Delta\); its bound does not rely on that exclusion.

The \(\hat\psi_0(j/S)\) and the two literal sources remain as in the parent and are bounded after selecting the actual signs and smooth dyads. The first-stage count uses the same Schwartz truncation and fixed power slack. In particular no formal complete orbit in a j-variable beyond its true aperture is used.

## 2. Passing the second marks, with their actual negative means

**The mark \(s\mid\Delta\).** Read s as a divisor of the fixed nonzero \(\Delta\). For the positive \(s\mid M_1\) arm we require \(u_2 H_1^{(2)}\equiv u_1 H_1^{(1)}\pmod s\) because \(A,u_1,u_2\) are actual s-units. Choose \(k_1\) (at most \(O_*(G)\)). This pins \(k_2\) in a unique class by the s-unit coefficient \(u_2^2\), so the true \(O_*(G)\ll s\) range yields \(O_*(1)\) possibilities. The two independent \(t_2^{(a)}\) now read back from their own original nonzero \(N_1^{(a)}\), preserving their weights. For the \(1/s\) mean no \(s\mid M_1\) is imposed and both k's are chosen (\(O_*(G^2)\)), but s is still a divisor of the fixed \(\Delta\) and its exact weight is \(O(1/S)\).

**An original \(t_2^{(a)}\mid\Delta\).** Recover that original prime by the divisors of nonzero \(\Delta\); its actual \(J_a\) is a unit modulo it, so \(N_1^{(a)}=N_0^{(a)}+k_a J_a\equiv0\pmod{t_2^{(a)}}\) pins its k in one class, \(O_*(1)\) values. Choose the other k (\(O_*(G)\)), then read back the other true \(t_2\) from its own nonzero carrier. The positive s now reads back by \(M_1\ne0\), and the negative s-mean costs \(O_*(1)\) over the original s choices with \(1/s\). The restrictions excluding earlier marks can only lower these absolute costs. No equality between the two original \(t_2\)'s is required, and they may coincide if the original tuples permit it.

**The separate mark \(s\mid M_0\).** Read s from the fixed nonzero \(M_0\) before the k's. Use the actual two source matrices \(X_a=[H_0^{(a)},N_0^{(a)};u_a,J_a]\), \(Q_j=[1,j;0,1]\), and \(\Gamma=X_2\operatorname{adj}(X_1 Q_j)\). Then \(\det\Gamma=A^2\), \(\Gamma_{21}=\Delta\), and
\[
 -M_0=\Gamma_{12},\qquad
 -M_1=(Q_{k_2}\Gamma Q_{-k_1})_{12}
     =\Gamma_{12}-k_1\Gamma_{11}+k_2(\Gamma_{22}-k_1\Delta).
\]
At fixed \(k_1\), the coefficient \(\Gamma_{22}-k_1\Delta\) is the lower-right entry of the exact sheared matrix, independent of \(k_2\). If there is any passing \(s\mid M_1\), this coefficient is an s-unit: otherwise the same sheared matrix has zero second column modulo s, contradicting \(\det=A^2\) a unit. Thus a passing positive term pins \(k_2\) in a unique class, \(O_*(1)\) values, with no additional condition on \(\Gamma_{22}\) or \(\Delta\) separately. Both actual \(t_2\)'s are then recovered independently by their nonzero carriers. In the negative mean both k's are free, but s is a divisor of the same fixed \(M_0\); its \(1/s\) gives \(O_*(1/S)\). This branch uses the genuine determinant and includes the nonunit cases of either individual coefficient, if any passing pair exists.

## 3. Normalized result

The positive and neutral-mark counts are \(O_*(G^3 U_0^2 S)\) per u pair. The s-mark negative terms are \(O_*(G^4 U_0^2)\) per u pair after \(1/s\). After at most \(O(U_0^2)\) u-pairs, multiply by the actual
\[
 O_*\left(\frac{\min(1,X)^2}{S G^4 U_0^2 U^2}\right)
\]
from the parent square (two independent \(1/U\)'s, five true prime-average slots, and exact h-Cauchy/Poisson scalar). Since \(\min(1,X)U_0/U\le1\), the squared normalized contribution of this finite union is \(O_*(1/G+1/S)\). The full native exponent is at most \(-.013600\) before arbitrarily small fixed losses. Also \(\log_A(G U/S)=(1+g-3\sigma)/2\ge.2921175\) on the literal frame, so the one r-class count has the advertised integer-endpoint control. The generic bulk \(\Delta M_0 M_1\ne0\) without these marks is not estimated.

[Finite sheared determinant, exact pin, and scale check](check_478_uncut_common_two_address_whole_e_same_cusp_h_square_relative_double_marks.py).
