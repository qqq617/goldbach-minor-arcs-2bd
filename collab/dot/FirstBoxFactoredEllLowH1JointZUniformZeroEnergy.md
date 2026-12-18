# Joint-z primitive left Fourier norm: uniform zero term without a wrap restriction

This sharpens the [joint-z geometric left square](FirstBoxFactoredEllLowH1JointZPrimitiveLeftNorm.md) by replacing its zero-frequency argument. Keep exactly the same original \(h=1\) flat-unit centered source, original high \(J_0\), signed dominant \(|c|\asymp C=C_*:=bS^2K/B\), all original right prime units and the actual four-prime product m. The new bound for the primitive additive left coefficient **divided by \(J_0\)** is
\[
                  \sum_{m,c}|\mathscr L(c,m)|^2
                       \ll_* C S^4 J_0(B+J_0).             \tag{1}
\]
It covers every nonempty effective \(B\gg1\) of this low h=1 source up to \(B\le A^{.2903}\), and yields natural \(C S^4 B J_0\) already at \(B\ge A^{.0280}\). No GRH is used in this left-square estimate; the original three right digit factors are not present in its norm. In particular even the natural bound (1) at lower B is **not** a weighted cancellation result.

The exact primitive Möbius projector, v- and y-Gauss factors, the complete \(\nu=0\) pedestal cancellation, and the original \(e_d\) phase prior to c reciprocity are unchanged from that note. Its low B extension is literal: the genuine \(v\) dyad is at \(B\) (not W); the caps in \(x/(SA_*)\) and \(c/C_*\) have normalized arguments bounded at the actual \(A_*=bS^2/B\) and \(C_*=K A_*\). The physical high-\(J_0\) source and original y aliases do not depend on B. The actual \(\nu\) width \(J_0 a/T\) is unchanged, while z has actual width \(W/(fB)\) with both signs. The previous \(B\ge A^{.1600}\) was used solely to discard an estimated wrapped zero-frequency error, not to make any preceding exact Fourier identities valid.

## 1. Uniform pair count on the zero Fourier class

Retain the tags \(T=fj_v m_0 H,\ w=T d,\ a\mid T,\ s=(z,m_0),\ z=s u_z,\ b_1=(g_1,d)=(g_1,d')\), where \(g_1\) is the genuine c-unit opening tag. The exact \(\ell=0\) Fourier relation after dividing the common \(b_1\) and removing the true units \(A',s,g_1/b_1\) is
\[
       \frac{\nu\,\overline{u_z}\bmod d_1}{d_1}
       =\frac{\nu'\,\overline{u_z'}\bmod d_1'}{d_1'}
                      \pmod 1,\qquad d_1=d/b_1,\ d_1'=d'/b_1 .
\]
Thus each u_z is inverted only at its own effective denominator; the distinct effective denominators may share arbitrary factors. Let \(R=W/(Tb_1), V=J_0a/T, U=W/(fBs)\), up to the original smooth dyadic/tail factors. Both denominators are positive and \(\asymp R\), \(\nu,\nu'\) are true signed nonzero with magnitude \(O_*(V)\), and \(u_z,u_z'\) are true signed nonzero of magnitude \(O_*(U)\) with their own unit gates. Include the unique residue of modulus 1 if it arises. We claim uniformly, without any comparison between \(VU\) and R,
\[
   \#\{\text{these zero-frequency pairs}\}\ll_* R V U+V^2 U^2.    \tag{2}
\]
Indeed write \(d_1=\gamma D,\ d_1'=\gamma D'\), \(\gamma=(d_1,d_1'),(D,D')=1\). Clear the effective denominators and reduce modulo \(D,D'\): the corresponding unit inverses force \(D\mid\nu,\ D'\mid\nu'\). So \(\nu=D n,\nu'=D'n'\) with true nonzero signed \(n,n'\) of length \(M_\gamma\ll_* V\gamma/R\), and the remaining relation is
\[
                         n u_z'\equiv n' u_z\pmod\gamma .
\]
Here both u's are genuine units modulo the common \(\gamma\), so multiplication by their product is legal. For fixed \(\gamma,D,D'\), count the **ordinary nonzero signed products** \(t=n u_z',t'=n'u_z\). Each of their factorizations has divisor-level multiplicity. Products have effective length \(O_*(M_\gamma U)\), and at given t at most \(O_*(1+M_\gamma U/\gamma)\) possible t′ in the same class, with both endpoint signs. This counts the exact equal products and every nontrivial wrapped pair, without assuming that they are literal equalities. If \(M_\gamma\) or U is too short for any actual integer, the count is empty. Thus the count at fixed \(D,D'\) is
\[
                    \ll_* M_\gamma U+(M_\gamma U)^2/\gamma.
\]
There are \(O((R/\gamma)^2)\) actual choices of the two denominator cofactors. Summing \(\gamma\le O(R)\) with \(\sum 1/\gamma\ll_*\!1\) now gives (2). No factor of U from conditioning on a prescribed second \(u_z'\) was paid.

## 2. Restore the exact positive norm

As in the preceding proof, the c completion prefactor is \(C/(fg_1)\), the level multiplicity is \(O(S^4)\), and the true normalized coefficient each side at fixed s is at most \(O_*((B/W) f s/(m_0 a))\). Insert (2):
* \(RVU\) gives the unchanged leading term \(C S^4 B J_0\,s/(m_0^2 a T^2 g_1 b_1)\).
* \(V^2U^2\) gives \(C S^4 J_0^2/(f m_0^2 T^2 g_1)\), with **no** extra \(WJ_0/B^2\).

Sum \(g_1,b_1\) as before using \(g_D\mid b_1,\ g_D\mid g_1\) and the actual divisor/harmonic bounds. All remaining Minkowski factors are as before: \(a\mid T,\ s\mid m_0\), \(T=fj_vm_0H\), and f is grouped by divisor Cauchy at the fixed true c. The two diagonals therefore give \(O_*(C S^4 B J_0+C S^4 J_0^2)\). The earlier nonzero-\(\ell\) bound did not use a restriction on B: at \([d,d']\) it counts m linearly with \((\ell,[d,d'])\), and the truly recovered off scale is \(S^4(WJ_0)^2\). Its ratio to \(C S^4 B J_0\) has the same fixed .142085 saving because \(C B=bS^2K\). This proves (1). Since \(\log_A J_0\le .027835\) up to the unchanged subpower from \(J_0\le F/G\), the extra \(J_0\) term is bounded by B already at the stated .0280 threshold. The conclusion is explicitly the original left-only positive variance and gives no corresponding bound on a signed right-weighted subterm.
