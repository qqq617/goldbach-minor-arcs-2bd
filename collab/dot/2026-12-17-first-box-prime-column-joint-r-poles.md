# True sixth trace: both orientations of individual modular-\(r\) cancellation

Work in the unchanged true original-prime sixth comparison, with level \(c=ur\), true primes \(u,d_X\asymp N\), \(p,r\asymp S\), \(S/N\) a fixed positive power and \(C=NS\). The true row \(X=A g_X\bar d_X\bmod c\) has \(u-d_X=g_X\ell_X>0\), \(g_X\ll F=N/P\), \(\ell_X\asymp P\). Own units include \(p\ne r\), and \(A\) prime to the actual primes. As usual the true caps have short nonzero integer digits of size \(O_{\log}(H)\) after discarding arbitrary-power tails. 0dba2335 paid each individual \(r\)-pole at a **row** vertex, with the label \(s_r=a/p\bmod r\). Here we prove the corresponding **column** vertex estimate, with label \(t_r=a g_X/d_X\bmod r\), and combine all four label types simultaneously. No modular \(u\) vertex or sum of \(r\)-local phase coefficients is estimated here.

## 1. Column \(r\)-refinement and exact pooled edge

Define \(K^{C,r}(X,(p,t_r))\) by assigning each original atom at \(X,p\) to its exact \(t_r\) label. It gives the positive row Gram \(B^{C,r}=K^{C,r}(K^{C,r})^*\). At a fixed \((X,p,t_r)\) there is at most one digit, and \(t_r=0\) is unused, since \(H\ll r\).

For distinct true \(d_X,d_Y\), set \(D=d_Xd_Y\),
\[
 W=g_Xd_Y a-g_Yd_X b .
\]
It is nonzero for all the short nonzero digits, by reducing a possible equality modulo the prime \(d_X\). Refined equality at this column requires \(W=r k\), and the original phase becomes exactly
\[
                       e_u(A k\overline{D p}).
 \tag{1}
\]
This is a reduction modulo \(u\), not the removal of an arbitrary \(r\) phase from an unrefined atom. Here \(0<|k|\ll_{\log} FNH/S=o(u)\).

For the norm of \(K^{C,r}\) one may use a common digit cap, with bounded column multipliers: expand the given smooth family \(\psi_p(t)\) in smooth Fourier modes in its compact normalized digit coordinate. Each mode is a common digit function times a scalar depending on \(p\) only, with rapid uniform coefficient envelope. That scalar is a diagonal contraction on the refined column spaces after extracting its supremum. The norm triangle over modes loses at most fixed log powers, since each derivative cost is polynomial in the mode and one can use higher orders of decay. We give the estimates for one common cap; no replacement of a signed right weight by integers is taken. A fixed true prime subset may be retained or enlarged only by this positive *column* contraction, with \(p\ne r\) retained.

At fixed \(u,X,Y\), the sum in \(p\) for (1) is therefore \(F_{u,D}(k)=\sum_{p\ {\rm true}}e_u(A k\overline{D p})\), after allowing temporarily \(p=r\) **only in the already reduced phase**. The true pool can omit fixed forbidden primes. Parseval gives
\[
                 \sum_{|k|\ll_{\log} FNH/S}|F_{u,D}(k)|^2
                         \ll A^\epsilon S^2
 \tag{2}
\]
since the true \(p\)'s of any given residue mod \(u\) have at most \(O(S/N)\) members, and the \(k\)-interval is shorter than \(u\). The artificial \(p=r\) term never uses an inverse of \(p\) modulo \(ur\). Its edge correction has absolute size at most \(A^\epsilon H\) per \(r\) (fix one digit and recover the other mod \(r\)), and total absolute sum over true \(r\) at most \(A^\epsilon H^2\) by divisors of each nonzero \(W\). Its squared sum is at most \(A^\epsilon H^3\). This applies to restrictions of that positive upper count, including the rank-two slice used below.

## 2. Rank two

In the centered containing digit box, the lattice \(g_Xd_Y a-g_Yd_X b\equiv0\bmod r\) has determinant \(r\). When it contains two independent lattice vectors it has \(O(A^\epsilon H^2/S)\) valid pairs by successive minima. Let \(M(r,k)\) be the signed digit coefficient for \(W=r k\), restricted to rank two. A fixed \(r,k\) gives at most one digit pair: two pairs would give equal \(W\), and the primitive coefficients after division by \(G_0=(g_X,g_Y)\) each have size at least \(\min(d_X,d_Y)\gg H\), and are coprime. In particular its absolute row sum in \(k\) is \(\ll A^\epsilon H^2/S\).

For fixed \(k\), use \(G_0\mid k\), since true \(r\) is coprime to \(G_0\), and set
\[
  U'=g_Xd_Y/G_0,\qquad V'=g_Yd_X/G_0,\qquad k'=k/G_0 .
\]
Swap digit roles if needed so that \(V'\) is the larger coefficient. The relevant \((a,r)\) form an origin-centered rectangle of sizes \(O_{\log}(H),O(S)\) on the lattice \(U'a-k'r\equiv0\bmod V'\), of determinant \(V'\) because \((U',V')=1\). The other digit is uniquely recovered. Rank two gives \(O_{\log}(HS/V')\ll A^\epsilon HS/N\) pairs; in rank one each legal vector is an integer multiple of the primitive lattice generator on that line, with multiplier \(O_{\log}(H)<r\) due to its nonzero first coordinate \(a\). The true prime \(r\) in the second coordinate forces multiplier \(\pm1\). This supplies the asserted column bound \(\ll A^\epsilon HS/N\) (which exceeds 1). Original \(g,\ell\) and primality gates may only shrink this support upper count.

With (2), Schur thus bounds the true rank-two edge square sum by
\[
   \sum_{r\ {\rm true}}|B^{C,r}_{XY,\mathrm{rk\,2}}(r)|^2
                    \ll A^\epsilon H^3 S^2/N .
\]
The \(H^3\) square mass of the one \(p=r\) correction is harmless. At each level the same actual edge is bounded by \(A^\epsilon H^2\) pointwise (multiply the rank-two digit count by \(\#p\ll S\)), hence its matrix has operator norm \(\ll A^\epsilon N H^2\). Sum the Frobenius squares over actual fixed \(u,X,Y\) and \(r\); there are at most \(A^\epsilon N^3\) choices of fixed \(u,X,Y\). The global Schatten-three cube mass relative to \(C^4\) is then \(\ll A^\epsilon H^5/(NS^2)\), worst exponent \(-.126745\).

## 3. Rank one and the divisor-level average in true \(r\)

In the primal digit lattice rank-one case, its primitive generator \((a_0,b_0)\) has dyadic size \(L\ll_{\log}S/H=V\), by successive minima; retained digits are multiples \(j(a_0,b_0)\), \(j\ne0\), of size \(O_{\log}(H/L)\). Nonzero coordinates and distinct \(d_X,d_Y\) make \(W_0=g_Xd_Y a_0-g_Yd_X b_0\ne0\); the original gate forces \(r\mid W_0\). Write \(k_0=W_0/r\ne0\). Its size \(\ll F N L/S\ll FNH/S=o(u)\) ensures it is a unit at \(u\). At fixed true \(p\), the smooth multiplier sum in \(j\) in (1) has scale \(J=H/L\), with exact zero-digit subtraction \(O_{\log}(1)\); its absolute value is bounded by a decaying peak
\[
       O_{\log}\!\left(J(1+J\|A k_0\overline{D p}/u\|)^{-B}+1\right).
\]
As \(p\asymp S>N\), each residue mod \(u\) has at most \(O(S/N)\) representatives. Completing the *positive* peak upper count over residues, using \(J\ll u\), gives pointwise \(|B^{C,r}_{XY,\mathrm{rk\,1},L}|\ll A^\epsilon S\). This sum uses the actual \(p\ne r\) support; alternatively the reduced \(p=r\) correction is at most \(O_{\log}(J)\ll S\), with no nonunit inverse. All digit and \(g\)-dependence remained fixed inside this single multiplier sum.

The crucial Frobenius count is over the true \(r\)'s **before** the operator bound: at fixed actual \(u,X,Y\) with distinct \(d\)'s, each of \(O(L^2)\) primitive directions gives the nonzero ordinary integer \(W_0\), hence only divisor-many true \(r\). This bounds the rank-one dyad's global squared Frobenius norm by \(O(A^\epsilon N^3 L^2 S^2)\). The uniform operator bound from its pointwise envelope and actual row cardinality is \(O(A^\epsilon NS)\); no product of marginal occupancies is needed. The global Schatten-three cube relative to \(C^4\) is consequently
\[
                  \ll A^\epsilon L^2/S \ll A^\epsilon S/H^2 .
\]
The exact worst exponent \(\sigma-2h\) is \(-.004590\). Take the norm triangle over the logarithmic dyads and the rank-two matrix. These matrices have zero entries on equal-\(d\) rows, and their row/column and Frobenius estimates are for that actual mask.

For equal \(d\), the forgotten part of \(B^{C,r}\) is its PSD pinching to \(d\)-blocks. Its diagonal is bounded by \(A^\epsilon SH\) as the atom-square sum, and the total trace over levels by \(A^\epsilon C^2H\). A block has at most divisor-many rows (choices of \(g\) dividing \(u-d\)); even the uniform \(O(A^\epsilon F)\) bound gives operator norm \(O(A^\epsilon FSH)\). The global cube bound relative to \(C^4\) is \(F^2H^3/N^2\), worst \(-.066425\). Thus norm triangle for the whole \(B^{C,r}\) proves global \(\sum_c\|K_c^{C,r}\|_{S_6}^6\ll C^4 A^{-.004590+\epsilon}\).

## 4. Joint exact selector table

Use any subset of two residue coordinates per side: rows
\(X,\ (X,s_d),\ (X,s_r),\ (X,s_d,s_r)\), and columns
\(p,\ (p,t_p),\ (p,t_r),\ (p,t_p,t_r)\). Here \(s_d=a/p\bmod d_X,\ s_r=a/p\bmod r,\ t_p=a g_X/d_X\bmod p,\ t_r=a g_X/d_X\bmod r\). Coordinates always carry their actual original identifier. The spaces have exactly one local slot for each indicated combination of residues (empty zero slots may be included); for example a double row collection has dimension \(\sum_X d_X r\), and a double column collection \(\sum_p p r\). Each original atom belongs to exactly one cell for each type. The table gives upper bounds on the global Schatten-six mass divided by \(C^4\), with \(A^\epsilon\) suppressed; \(E_L,E_{R},E_{d},E_{p}\) are the four small single refinements stated below.
\[
\begin{array}{c|cccc}
  &p &(p,t_p)&(p,t_r)&(p,t_p,t_r)\\\hline
 X & M_6/C^4&E_p&E_R&H^3/N^2\\
 (X,s_d)&E_d&F^2H^5/N^4&F^2H^5/N^4&H^3/N^2\\
 (X,s_r)&E_L&F^2H^5/C^2&F^2H^5/C^2&H^3/N^2\\
 (X,s_d,s_r)&H^3/S^2&H^3/S^2&H^3/S^2&H^3/S^2
\end{array}
\]
Here \(E_p\le A^{-.055445}\) by 00f5ca74, \(E_d\le A^{-.0213075}\) by ec084227, \(E_L\le A^{-.002295}\) by 0dba2335, and \(E_R\le A^{-.004590}\) by this proof.

For clarity the other bounds in the table are Schur and atom Frobenius counts, not claims of cancellation by themselves. A single refined row \(s_d\) has degree \(O_{\log}(HS/N)\), a single \(s_r\) degree \(O_{\log}(H)\), since each digit pins \(p\) mod that prime. A single refined column \(t_p\) or \(t_r\) has degree \(O_{\log}(F H)\) because fixed \(g_X,a\) pins \(d_X\) modulo a prime larger than all relevant left representatives. A double row has degree at most one: \(d_X r\mid a p'-a'p\) forces equality by \(HS\ll d_X r\), then true prime \(p,p'\) and short nonzero digits force the same atom. Any column here has at most \(A^\epsilon NH\) atoms without this improvement. A double column \(t_p,t_r\) has degree at most divisor-level: equality of its two residue labels means
\[
  p r \mid g_X a d_Y-g_Y b d_X .
\]
True \(p\ne r\) is essential for taking the product. Its absolute value is \(O_{\log}(FHN)\ll p r\), so the ratios \(g_X a/d_X=g_Y b/d_Y\) are equal **as rationals**. Their numerators are nonzero of size \(O_{\log}(FH)\ll d_X,d_Y\), with true prime denominators, so the same ratio fixes \(d_X\) and \(g_X a\). Now \(g_X\mid u-d_X\) leaves divisor-many choices, each determining the atom. With at most \(O(A^\epsilon SH)\) atom degree at any original row and squared Frobenius atom mass \(O(A^\epsilon NSH)\) per level, these facts prove the table. Where both row and column improvements apply either can be used; no count assumes free variation of a true prime replaced by a general integer.

Finally a chosen subset of individual modular-\(r\) row and column equalities is exactly the mixed rectangular trace on its selected \(s_r\) and \(t_r\) spaces. Enforce the original rational surviving differences by exact inclusion–exclusion using \(s_d,t_p\); apply the original distinct-\(d,\ell,p\) predicates with ec084227's exact original-identifier role colors. For fully centered rational kernels use 506b5302's scalar contraction at a selected \(d_X\) or \(p\), tensoring with the identity on any selected \(r\)-residue label at that same original vertex. Thus the required modular-\(r\) equalities are retained, not replaced by new phase masks. Each term in the finite signed deletion has at least one refined modular-\(r\) factor, with small global Schatten-six mass from the table. Global Hölder/Young and exact finite inclusion–exclusion pay any nonempty union of the six individual modular-\(r\) vertex vanishing predicates. The all-nonzero interaction, generic summed pole, and modular \(u\) axes are not estimated in this note.

[Exact right phase and joint rectangular selectors](check-first-box-prime-column-joint-r-poles.py).
