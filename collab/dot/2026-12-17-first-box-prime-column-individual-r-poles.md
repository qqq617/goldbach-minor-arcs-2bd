# True six-survive trace: delete an individual modular-\(r\) row pole

Use the original true-prime sixth comparison of 064dfb78, with \(c=ur\), \(u,d_X\asymp N\) true left primes, \(p,q,r\asymp S\) true right primes, and actual row \(X=A g_X\overline{d_X}\bmod c\), \(u-d_X=\ell_X g_X>0\). Keep original units and \(p\ne r\) at every right column, caps \(\psi_p(a/H)\) in one genuine common mode, and the usual arbitrary-power tail removal. Here \(C=NS,\ F=N/P,\ \ell_X\asymp P\), \(g_X\ll F\), and the six digit slots have \(0<|a|\ll_{\log}H\). For a row vertex between right primes \(p,q\), the individual pole coefficient in the true prime \(r\)-coordinate vanishes exactly when \(aq-bp\equiv0\bmod r\). Any nonempty set of these actual row-vertex vanishing gates is affordable at the same signed norm on the exact fully centered, rational-surviving sample. This is not a statement about a modular \(u\)-gate or cancellation in the *sum* of the pole coefficients.

## 1. PSD refinement and exact pole phase

Refine rows to \((X,s_r)\), \(s_r=a\bar p\bmod r\), keeping every atom and its actual coefficient once. Write the refined matrix as \(K^{(r)}\), and \(G^{(r)}=(K^{(r)})^*K^{(r)}\) on the actual right prime space. There is at most one \(a\) in each row/column cell because \(H\ll r\); the additional \(s_r=0\) slots are empty. Equality of its two row labels across a \(p,q\) edge is exactly \(aq-bp\equiv0\bmod r\). We show
\[
       \sum_c\|K_c^{(r)}\|_{S_6}^6
                  \ll C^4 A^{-.002295+\epsilon}.
 \tag{1}
\]
On a \(p\ne q\) edge write \(aq-bp=r k\); \(k\ne0\) because \(p,q\) are distinct primes and the original digits are nonzero and smaller than both. The phase (up to the choice of conjugate orientation) is
\[
    e_{ur}\bigl(A g_X \bar d_X\,(a/p-b/q)\bigr)
           =e_u(-A k\,\overline{\ell_X p q}).
 \tag{2}
\]
Here \(u-d_X=\ell_X g_X\) gives \(g_X\bar d_X\equiv-\overline{\ell_X}\pmod u\), and the explicit factor \(r\) has canceled the \(r\) in the modulus. All inverses are original units. The row counts and any fixed normalized mode weights at fixed \(u,p,q\) depend on \(\ell_X,g_X,d_X\), not on \(r\); row unit conditions involving \(r\) are automatic by the disjoint scales, while \(r\) is still genuinely restricted to be a prime different from \(p,q\) and a unit at \(A\).

Define
\[
       F_{u,pq}(k)=\sum_X e_u(-A k\,\overline{\ell_X p q})
\]
with the original row multiplicities (a fixed uniformly bounded row weight could also be kept). Then \(G_{pq}^{(r)}(r)=\sum_k M(r,k)F_{u,pq}(k)\) where \(M\) is the same digit coefficient \(\psi_p(a/H)\overline{\psi_q(b/H)}\) on \(aq-bp=r k\), or its conjugate orientation. For fixed \(r,k,p,q\), at most one digit pair exists, since two pairs would have \(p\mid a-a'\), \(q\mid b-b'\), and the actual digit differences are shorter than those primes. In particular \(|M(r,k)|\ll A^\epsilon\). The \(k\)-window is \(O_{\log}(H)\), and Parseval over \(u\) yields
\[
      \sum_{|k|\ll_{\log}H}|F_{u,pq}(k)|^2
           \ll A^\epsilon F N^2 .
 \tag{3}
\]
Indeed distinct \(\ell_X\)'s in the true interval \(P\ll u\) are distinct modulo \(u\), each \(\ell_X\) has \(O(F)\) actual \(g_X\)-rows, and the total number of actual rows at fixed \(u\) is \(O(A^\epsilon N)\). No replacement by a complete row set has been made.

## 2. Rank two in the digit lattice

For each actual \(r,p,q\), use the full **centered containing box** of the two digit caps in the lattice
\[
                        a q-b p\equiv0\pmod r
\]
of determinant \(r\). Its size is \(O_{\log}(H)\) per side, common for the classification. In rank two (the box contains two independent lattice points), the successive-minima count gives at most \(A^\epsilon H^2/S\) pairs; hence this row bound for the rank-two-restricted matrix \(|M(r,k)|\). For fixed \(k\) and \(p,q\), the pairs \((a,r)\) instead lie in the centered box of sizes \(O_{\log}(H),O(S)\) in \(q a-k r\equiv0\bmod p\), determinant \(p\). Their number is at most \(A^\epsilon H\): in rank two use area divided by determinant, and in rank one a retained \((a,r)\) is a multiple of its primitive generator on the line, with multiplier of absolute value at most \(O_{\log}(H)<r\) from \(a\ne0\); true prime \(r\) forces that multiplier to be \(\pm1\). These estimates do not replace any signed \(M\) by an integer-prime interpolation; they are upper counts on its actual support.

Thus Schur on this restricted \(M\), followed by (3), gives at fixed \(u,p,q\)
\[
   \sum_{r\ {\rm true}}|G^{(r)}_{pq,\mathrm{rk\,2}}(r)|^2
                       \ll A^\epsilon F N^2H^3/S .
 \tag{4}
\]
At a fixed true level, the off-diagonal rank-two matrix in \(p,q\) has row/column sums at most \(A^\epsilon N H^2\), using its pointwise bound \(A^\epsilon N H^2/S\). Summing (4) over \(u,p,q\), and bounding Schatten-three mass by operator norm times squared Frobenius norm, yields \(A^\epsilon C^4 F H^5/S^3\), with exact worst exponent \(-.109145\).

## 3. Rank one: finish the signed multiplier sum before an absolute bound

In rank one, let \((a_0,b_0)\) be a primitive generator of the lattice on the line in the centered digit box. Its nonzero coordinates have maximal size \(L\) on a dyadic scale, and every retained digit pair is a signed multiple \(j(a_0,b_0)\). No individual zero coordinate can occur when a nonzero pair satisfies the congruence, since \(p,q\) are units at \(r\) and the other short coordinate is smaller than \(r\). Successive minima (second minimum outside the containing box) give \(L\ll_{\log}S/H=V\). Put
\[
        k_0=(a_0q-b_0p)/r,\qquad k=j k_0,\qquad J=H/L .
\]
Then \(k_0\) is nonzero by true distinct \(p,q\) and \(0<|a_0|,|b_0|<\min(p,q)\); moreover \(|k_0|\ll L\ll u\). In particular \(A k_0\overline{p q}\) is a unit at the true \(u\).

At fixed actual row label \(\ell\), sum over \(j\ne0\) first in (2). The product of caps on \(j a_0,j b_0\) is smooth on scale \(J\) with fixed log-power derivative bounds, so summation or Poisson (restoring and subtracting \(j=0\)) gives a rapidly decaying Fourier peak \(O_{\log}(J(1+J\|\lambda\bar\ell/u\|)^{-B})\), plus \(O_{\log}(1)\) for that missing zero, where \(\lambda=-A k_0\overline{p q}\) is a unit. Uniformly in this unit and in an arc of length \(1/J\), inverse points of \(\ell\asymp P\) occupy the arc at most \(A^\epsilon(1+P/\sqrt J)\). This is exactly the first-coordinate-short hyperbola argument of f7e1698b, now at modulus \(u\): \(\ell y\equiv\lambda\bmod u\), first interval at \(O(P)\), and second width \(u/J\), so one-dimensional Dirichlet at \(\sqrt J\) on the second center reduces to \(O(1+P/\sqrt J)\) nonzero integer lifts each with divisor-many factorizations. The exact multiplier is nonzero \(<u\). Sum the decay by \(1/J\)-arcs and retain the actual weight of at most \(O(F)\) original \(g\)'s per \(\ell\). As \(P\gg\sqrt J\), the whole signed edge satisfies
\[
             |G^{(r)}_{pq,\mathrm{rk\,1},L}(r)|
                     \ll A^\epsilon N \sqrt{H/L}.
 \tag{5}
\]
The subtraction \(O(A^\epsilon N)\) is included. The argument did not insert any artificial \(g\) row or make an \(r\)-dependent cap uniform.

At fixed \(c,p\), a primitive direction in this dyad determines \(q\bmod r\); there are \(O(L^2)\) directions and \(O(1)\) true \(q\) representatives per residue. The same holds with \(p,q\) exchanged. By (5), operator norm for this dyad is \(\ll A^\epsilon N\sqrt H L^{3/2}\), and squared Frobenius norm per level is \(\ll A^\epsilon S N^2H L\). Therefore its global Schatten-three mass, normalized by \(C^4\), is
\[
        \ll A^\epsilon H^{3/2}L^{5/2}/S^2
               \ll A^\epsilon \sqrt S/H.
 \tag{6}
\]
The worst exact exponent \(\sigma/2-h\) is \(-.002295\). Take the triangle in the combined level \(\ell^3\) of the Schatten-three norms over the logarithmically many dyads. Rank-zero boxes contribute nothing. Finally the right diagonal \(p=q\) has \(a=b\) because \(|a-b|<r\), so is \(\ll A^\epsilon NH\); its global cube mass relative to \(C^4\) is \(H^3/S^2\), worst \(-.142165\). Combining the diagonal with (4)–(6) by the same norm triangle proves (1); no sign of a rank-one off-diagonal cube was presumed.

## 4. Exact combination with all existing rational fields and local centers

Let the selectable row refinements be \(s_d=a/p\bmod d_X\) and \(s_r=a/p\bmod r\); let the selectable right-column refinement be \(t_p=a g_X/d_X\bmod p\). For any subset at an endpoint, use coordinates consisting of the **actual** original identifier and precisely its selected residue labels. Each original digit goes into exactly one such cell. Thus the eight rectangular types are obtained from the four row spaces \(X,(X,s_d),(X,s_r),(X,s_d,s_r)\) and two column spaces \(p,(p,t_p)\). Each used local label is nonzero. The unrefined type has mass \(M_6\); types using only \(s_d,t_p\), including the double, are already small by ec084227. Type \(s_r\) alone has (1).

For \(s_r,t_p\) together with no \(s_d\), any \((X,s_r)\) row has \(O_{\log}(H)\) atoms, since each \(a\) pins \(p\bmod r\) and the genuine \(p\)-window has \(O(1)\) replicates there. Each \((p,t_p)\) column has \(O_{\log}(F H)\) atoms by fixing \(g_X,a\) and pinning \(d_X\bmod p\), giving at most \(O(1)\) actual true \(d_X\)'s and a determined \(\ell_X\). Thus Schur and squared Frobenius atom mass give relative \(F^2H^5/C^2\), worst \(-.361325\). If both \(s_d,s_r\) are used at a row, two atoms in that refined row imply \(d_X r\mid a p'-a'p\). Since \(|a p'-a'p|\ll_{\log}HS\ll d_X r\), this is equality; true prime \(p,p'\) and short nonzero digits force \(a=a',p=p'\). Thus row atom degree is at most one, and an original \(p\) column has at most \(A^\epsilon NH\) atoms. This bounds either row-double type, with or without \(t_p\) (the latter is the triple-refined type), by the same \(H^3/S^2\) saving after Schur and Frobenius. None of these bounds assumes uniformity on arbitrary subsets of digit positions in a signed expansion.

At each chosen row modular \(r\) equality vertex select \(s_r\) there. The original rational-survivor inequalities on \(s_d,t_p\) can be expanded by exact finite inclusion–exclusion, adding their own refinement precisely in the equality terms. The exact original \(d,\ell,p\) distinctness is retained via the three independent role-color selectors of ec084227, whose projections act only on the original identifiers on each chosen rectangular space. If the six local colors are already centered as in 506b5302, expand their scalar terms. At a scalar \(d_X\) vertex already using \(s_r\), insert the same chirp-normalized \((J_{d_X}-I_{d_X})/(d_X-1)\) on \(s_d\), tensor the identity on \(s_r\), and keep the proper conjugate orientation and all original-row blocks. At right \(p\) use its previous scalar block. These are all true contractions, including empty label slots, and leave the required \(r\)-equalities intact. Every mixed trace now has at least one factor with \(s_r\) and one of the small masses just proved. Schatten Hölder across its six factors and true levels, then Young with any chosen small coefficient of \(M_6\), pays it. Exact finite inclusion–exclusion over the three selected row-pole events pays the whole union at \(C^4\) with a fixed saving plus the chosen small coefficient of \(M_6\). No completion of a signed prime tuple, and no switch to a different level sample, was used.

[Exact residue-phase, primitive line and selector audit](check-first-box-prime-column-individual-r-poles.py).
