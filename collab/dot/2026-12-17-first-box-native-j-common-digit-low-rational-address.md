# Native J common-digit map: the positive low-rational-address subspace

Scope: this uses the pure canonical local map \(M_0\) of the separate arch-free note, on the actual common right input. This is not a cutoff inside the signed ordinary-\(y\) comparison. We pay the low-address positive squared norm at one threshold and its signed cross with the full pure map at a slightly smaller threshold. The true high-rational-address map remains open.

For a raw short summand \(e\) in a row \((c=ur,x_0,b=jp,t,\chi)\) and a long prime \(s\asymp V\), let
\[
 \alpha=[x_0\overline{be}]_c,\qquad
 \zeta=[\alpha\bar c]_s.
\]
All original \(e,s\) unit gates, including \((A,s)=1\), stay in place. Say the summand is low if there are integers \(1\le k\le K\), \(|\tau|\le K\) with \(k\zeta\equiv\tau\bmod s\). Let \(M_{0,\mathrm{lo}}\) be the map obtained by inserting this mask on each \(e\)-summand; the mask depends on no digit \(a\) and on no character. The input still has \(\|z\|^2\lesssim VH\), and the variance reference is \(\mathcal D=C_0NS^2\).

## 1. Genuine positive digit enlargement and exact local zero conditions

For this new low-subspace norm, replace the common short digit cutoff by \(w_*(a/H_*)\), \(H_*=C_*VB^2\), with \(C_*\) a sufficiently large absolute constant. Choose \(w_*\) Schwartz, with smooth compactly supported Fourier transform and \(w_*(0)=2\); continuity gives \(|w_*(a/H_*)|\ge1\) on the entire actual digit support for sufficiently large \(A\). The original low map on its input equals the enlarged map on the common input obtained by dividing the original digit cutoff and cap by \(w_*(a/H_*)\) on that support and putting zero off it. The squared input norm is still \(O_*(VH)\): this is an enlargement of the possible columns for an operator-norm upper bound, **not** a replacement of the original input by longer digits. The new weight in the row Gram is \(W_*=|w_*|^2\), whose Fourier transform is compactly supported.

At fixed row pair and \(e,e',s\), the two unchanged tail APs are compatible only if \(t e\equiv t'e'\bmod(j,j')\), and then fix \(a\equiv s A_0\bmod L\), \(L=\operatorname{lcm}(j,j')\). The local additive phase is \(e_s(a(\zeta'-\zeta))\). For \(p\ne p'\), Poisson on \(q_b=Lpp'\) only has an exact-zero Fourier argument: any difference \(h/q_b-(\zeta'-\zeta)/s\) which is nonzero has magnitude at least \(1/(s q_b)\), outside the compact band after dilation by \(H_*\) (uniformly \(s q_b\lesssim VB^2\)). The exact equality forces \(q_b\mid h\), by \((s,q_b)=1\), and is killed by the nonprincipal Gauss factor. Thus the whole distinct-\(p\) Gram block vanishes exactly in this enlarged norm. For \(p=p'\) and \(\chi\ne\chi'\), Poisson on \(L p\) gives the same exact zero via the nonprincipal product character.

For \(p=p'\) and \(\chi=\chi'\), use the exact principal indicator \(1-{\bf1}_{p\mid a}\), the AP mod \(L\) minus the unique \(p\)-divisible AP mod \(L p\). In each Poisson formula only the same zero additive mode can survive, so \(\zeta=\zeta'\) in the canonical interval. The resulting factor is \(H_*\widehat W_*(0)(1-1/p)/L\). The two \((p-1)^{-1/2}\) row factors turn it into \(H_*\widehat W_*(0)/(p L)\), up to bounded \(\sqrt{bb'}/B\) and the unit phase \(\chi(e/e')\). No same-\(p\) off-character entries remain. This addresses different \(c\), shared factors, and identical \(c\) without using signed block monotonicity.

## 2. Simultaneous divisor counts in the actual surviving incidence

Fix one row in the Schur count, its true \(e\), and a particular low pair \((k,\tau)\). There are \(O(K^2)\) such pairs to consider. The first local lock forces
\[
                   s\mid k\alpha-\tau c .
\]
This integer is nonzero: if zero then \(c\mid k\), since \(\alpha\) is a unit and \(k<c\). Thus each \((k,\tau)\) selects divisor-many long primes \(s\), not \(O(V)\). This is the one and only use of this first \(s\)-divisor restriction. The matched address on the other row is the *same* \(\zeta\bmod s\); use the same \(k,\tau\) there, and choose \(a_*= (k\zeta-\tau)/s\in\mathbb Z\).

Fix now \(s,\zeta\), the other true \(u',d_0'\) and actual \(b',e'\). At fixed common \(\delta\) the same nonzero \(u'-d'_0\) determines the unique actual large prime \(\ell'\) if it exists, and then the actual \(g'\). Put \(D'=d'_0 b'e'\), \(\alpha'_u=[Ag'\overline{D'}]_{u'}\). For any possible \(r'\asymp V\), write the *canonical* second representative as \(\alpha'=\alpha'_u+u'm\) with \(0\le m<r'\). Let \(z_u=[\alpha'_u\overline{u'}]_s\), and define
\[
 j_*=(m-\zeta r'+z_u)/s,\quad
 J_\alpha=(\alpha'_u-u'z_u)/s,\quad
 T_0=(sD'J_\alpha-Ag')/u'.
\]
The first, second and third variables are integers respectively by the matched address, the definition of \(z_u\), and the definition of \(\alpha'_u\). Also \(j_*+\zeta r'/s=(m+z_u)/s=O(1)\) since \(r'\asymp s\). The other original congruence \(D'\alpha'\equiv Ag'\bmod r'\) gives
\[
 r'\mid T_0+sD' j_*.
\]
The integer \(J=k j_*+a_* r'\) obeys \(|J|\lesssim K\), because \(J=k(j_*+\zeta r'/s)-\tau r'/s\). Therefore
\[
                   r'\mid k T_0+sD' J .
\]
For every such \(J\), the integer on the right is nonzero even modulo \(s\): it is congruent to \(-k Ag'\overline{u'}\bmod s\); \(s\) is a genuine long prime, \(k,g'\ll s\) are nonzero and \((A u',s)=1\). This supplies divisor-many possible \(r'\) for each of the \(O(K)\) choices of \(J\), with no separate \(r'\)-range count. Thus \(K^3\) bounds the **simultaneous** \((s,r')\) incidence (up to divisor costs) in this order, for the fixed short columns and the fixed prospective \(u',d'_0\). Counting \(r'\) conditionally on \(s\) without the first divisor lock would not give this gain.

The same \(p\) is fixed by the first row. For \(b'=j'p\asymp B\), \(j'\asymp j\). For given \(e',j'\) the compatibility condition on \(t'\) has \(j'/(j,j')\) possibilities, since \(e'\) is a \(j'\)-unit. This cancels \(1/L=(j,j')/(j j')\) to \(1/j\). The sum over the \(O(j)\) possible \(j'\) costs \(O(1)\). The two actual short columns contribute \(O_*(B^2)\); the two other-left labels \(u',d'_0\) contribute \(O(N^2)\); \(x'_0\) is already determined by them and the counted \(r'\). The row absolute sum is therefore \(O_*(N^2 B^2 H_* K^3/p)\). The reverse row count is identical by symmetry. Schur on this exact Gram and the actual short input norm give
\[
 \frac{\|M_{0,\mathrm{lo}}z\|^2}{\mathcal D}
 \ll_* \frac{H H_* K^3}{p V^2}
 \ll_* \frac{HBJ_*K^3}{V}.                                    \tag{C}
\]
All statements here refer to the low map prior to the new digit enlargement; the new enlargement supplied an operator bound for that map.

## 3. Own norm and true original cross are different claims

On the exact native-J frame, \(\log_A(H B J_*/V)\le-.04983\). Hence \(K=A^{.015}\) gives a power-paid **own squared** low norm, with exponent \(-.00483\). This by itself does not remove its signed cross with the original high-address map.

For the smaller \(K=A^{.010}\), (C) gives exponent \(-.01983\). The arch-free note proves the unchanged full pure map has \(\|M_0 z\|^2/\mathcal D\ll_* A^{.0178025}\) on the actual common input. Use the exact identity
\[
 \|M_0z\|^2-\|(M_0-M_{0,\mathrm{lo}})z\|^2
   =2\Re\langle M_0z,M_{0,\mathrm{lo}}z\rangle-\|M_{0,\mathrm{lo}}z\|^2 .
\]
Cauchy gives relative cross exponent \((.0178025-.01983)/2=-.00101375\). With arbitrarily small Fourier and divisor losses this permits deleting the entire smaller low subspace from the original pure squared comparison, including its cross. It does not assert anything about high rational addresses or about cross terms in the previously pruned signed \(y\)-chart. The crude uniform same-\(p\) incidence in the bandlimited enlarged high-address system still lacks a power saving.

Checker: `python -B collab/dot/check_first_box_native_j_common_digit_pure_address.py`.


[Exact common checker](check_first_box_native_j_common_digit_pure_address.py).
