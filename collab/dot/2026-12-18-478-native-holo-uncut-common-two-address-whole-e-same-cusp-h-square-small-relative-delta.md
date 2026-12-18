# #478 independent-u square: the small nonzero relative lower-left entry

In the exact centered expansion (3) of [the independent-u h-square](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-h-square-u-inside.md), keep the actual two geometric moduli at \(u_1,u_2\asymp U_0=U/X\), original \(U^{-2}\), original prime weights (two independent \(t_2^{(a)}\)), and whole centered \(1_{s\mid M_1}-1/s\). This annex estimates the genuine remaining all-nonzero piece
\[
       0<|\Delta|\le B_*,\qquad M_0M_1\ne0.
\]
One can omit the already paid large \((u_1,u_2)\) pairs, but need not do so for this bound. This is a signed component of the sufficient square, not a mask on the original linear sum. It does not estimate the generic \(|\Delta|\asymp S U_0^2\) regime.

Put \(g_0=(u_1,u_2)\), \(v_a=u_a/g_0\), \(a_a=(A,v_a)\). Equation (2) of the parent gives \(g_0\mid\Delta\) and
\[
 \frac{\Delta}{g_0}\equiv v_2 J_1\pmod{v_1},\qquad
 \frac{\Delta}{g_0}\equiv -v_1 J_2\pmod{v_2}.
\]
Thus for every actual nonzero \(\Delta\), each \(J_a\bmod v_a\) is fixed, even if \(J_a\) is a nonunit. On a passing source the actual \((J_a,v_a)=(A,v_a)=a_a\), since \(H_0^{(a)}J_a\equiv A\pmod{u_a}\) and \(H_0^{(a)}\) is a \(u_a\)-unit. Dividing this congruence modulo \(v_a\) by \(a_a\) fixes \(H_0^{(a)}\) in one class modulo \(v_a/a_a\) (including modulus 1). Its true length \(O_*(G U_0)\) gives \(O_*(G g_0 a_a)\) choices; the integer endpoint term is included because \(G\ge1,\ g_0,a_a\ge1\) and \(v_a\asymp U_0/g_0\).

Then choose \(k_1,k_2\) (\(O_*(G^2)\)), the shared \(t_1\) (\(O(S)\)), and each actual \(J_a\) in its genuine \(u_a t_1\) class (\(O_*(1)\)). Both independent \(t_2\) read back only from their actual nonzero \(N_1^{(a)}\), with weights unchanged. The value of j is forced by exact \(\Delta=u_2J_1-u_1J_2+j u_1u_2\); if no such integer j is present the term vanishes. Both \(M_i\ne0\), so read r and the positive s arm at divisor cost, while in the actual conditional mean the sum of eligible bounded s weights times \(1/s\) is \(O_*(1)\). These are permissible absolute estimates **after** the exact centering; no negative mean is replaced with an independent unsigned square. The source arch and \(\hat\psi_0(j/S)\) are bounded as in the parent.

There are \(O(B_*/g_0)\) nonzero multiples of \(g_0\) in the signed \(\Delta\) cap, with no \(+1\); the range is empty for \(B_*<g_0\). The resulting count at fixed u pair is
\[
       O_*(B_* G^4 S\,g_0 a_1a_2).
\]
For fixed \(g_0\) and positive divisor \(a_a\mid A\), the actual \(v_a\) are positive multiples of \(a_a\) with \(v_a\ll U_0/g_0\); the count is \(O(U_0/(g_0a_a))\) with no endpoint inflation (if the upper endpoint is below \(a_a\), it is empty). Thus, even on dropping their coprimality for this upper bound,
\[
 \sum_{u_1,u_2\asymp U_0}g_0a_1a_2
 \ll \tau(A)^2 U_0^2\sum_{1\le g_0\ll U_0}g_0^{-1}
 \ll_* U_0^2.
\]
This uses actual \(a_a=(A,v_a)\), not an assumption that \(A\) is invertible modulo either u. Multiplying by the parent's exact comparison factor \(\min(1,X)^2/(S G^4 U_0^2 U^2)\) gives squared size
\[
          O_*\left(\min(1,X)^2\,B_*/U^2\right).
\]
In particular \(B_*=A^{-.002000}U_0^2\) gives \(A^{-.002000+o(1)}\) squared, since \(\min(1,X)U_0/U\le1\). The native bound after the square root has margin .001000 before the common subpower losses. No previous mask is carried into this square, and no sign cancellation on the complementary \(\Delta\) range follows.

[Finite unit/nonunit residue and weighted-gcd check](check_478_uncut_common_two_address_whole_e_same_cusp_h_square_small_relative_delta.py).
