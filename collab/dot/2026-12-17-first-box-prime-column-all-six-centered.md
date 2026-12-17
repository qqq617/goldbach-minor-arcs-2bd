# True prime-column sixth trace: fully centered six surviving local kernels

Start with the actual six-survive residual after ec084227, in the same true original-prime sixth norm. The vertices are actual row roles \(X_i=A g_i\bar d_i\bmod c\) and right prime roles \(p_j\), with \(c=ur\) and the original pairwise-distinct \(d,\ell,p\) requirements. All local rational differences are nonzero in their respective prime fields. This note pays every term with at least one local principal scalar in the exact CRT centering. The full all-active centered cycle remains unestimated.

## 1. Exact atomic phase and local residue orientations

For an original digit atom at \((X,p)\), \(a\ne0,\ |a|\ll_{\log}H\), write
\[
 s=a\bar p\bmod d_X,\qquad t=a g_X\bar d_X\bmod p .
\]
The left and right residues are exactly those of the left and right refinements in ec084227. Because the actual \(c,d_X,p\) are pairwise coprime in both denominators, reciprocity and CRT give
\[
 e_c(A g_X a\,\overline{d_X p})
   =e\!\left(\frac{A g_X a}{c\,d_X p}\right)
      D_{X,c}(s)D_{p,c}(t),\quad
 D_{X,c}(s)=e_{d_X}(-A g_X\bar c\,s),\quad
 D_{p,c}(t)=e_p(-A\bar c\,t).
 \tag{1}
\]
A conjugated atom has the whole conjugated product. In particular the actual smooth cap and the **real reciprocal factor** are untouched throughout the following allocation to vertices. At a right vertex the local two-atom phase is \(D_{p,c}(t_1)\overline{D_{p,c}(t_2)}\), from \(K\) followed by \(K^*\). At a left vertex it is \(\overline{D_{X,c}(s_1)}D_{X,c}(s_2)\), from \(K^*\) followed by \(K\). The residue differences at distinct endpoint primes are precisely the local rational conductor predicates, as in ec084227; the all-six-survive event is the six simultaneous inequalities of adjacent residue labels.

At a local prime \(m\), extend to all \(m\) residue slots (including the unused zero slot). For \(x\ne0\bmod m\), set
\[
     \mathcal E_m(x)=e_m(x)+\frac1{m-1},\qquad
     e_m(x)=\mathcal E_m(x)-\frac1{m-1}.
 \tag{2}
\]
The first function is exactly centered on the nonzero residues. The unit chirp coefficient at that vertex from (1) maps nonzero residue differences bijectively to nonzero \(x\); thus (2) is applied only in its stated domain. No value of the centered function at zero is used.

## 2. The principal replacement is a true block contraction

If a right vertex \(p\) is chosen for a scalar replacement \(\pm 1/(p-1)\) keeping the true unequal-label predicate, require the refined column at its two incident factors and insert the \(p\times p\) block
\[
 T_{p,c}=\frac{\pm1}{p-1}D_{p,c}^*(J_p-I_p)D_{p,c}.
 \tag{3}
\]
Here \(D\) means the diagonal unitary of the given chirp, and \(J_p\) is the all-ones matrix. Its \((t_1,t_2)\) coefficient exactly cancels the two touching chirps in the \(K\,T_{p,c}\,K^*\) product, leaving the chosen scalar times \(1_{t_1\ne t_2}\). At a left vertex \(X\) use instead the \(d_X\times d_X\) block
\[
 T_{X,c}=\frac{\pm1}{d_X-1}D_{X,c}(J_{d_X}-I_{d_X})D_{X,c}^*,
 \tag{4}
\]
between \(K^*\) and \(K\), since its incident atomic chirps have the opposite orientation. Both formulas are block diagonal over original vertex labels, sized by their actual local primes. Their norms are at most 1 since the eigenvalues of \(J_m-I_m\) are \(m-1\) (constant direction) and \(-1\) (mean zero). Including the zero slot causes no atomic term because the original short nonzero digits and unit coefficients cannot produce that label. Equivalently one can restrict the operators to the occupied slots by contraction. These insertions are at literal original vertices and do not mix primes or sample rows.

At vertices using the original exponential while retaining survival, expand \(1_{s_1\ne s_2}=1-1_{s_1=s_2}\) (or its right analogue). The unrestricted case uses its original unrefined vertex; the equality case uses the already-defined refined vertex with the identity there. This is a finite exact inclusion–exclusion on those vertices, not an assumption that unequal labels may be disregarded in a signed term. At a scalar vertex no such expansion is necessary because (3) or (4) already incorporates its full unequal-label condition.

## 3. Pay every scalar-containing term at the original norm

Expand the product in (2) inside the actual all-six-survive term. For every term with at least one selected scalar vertex, expand the remaining \(\mathcal E_m=e_m+1/(m-1)\) further. Each resulting term has at least one scalar vertex, and each other vertex has the original exponential with its original survival gate. Apply §2 to obtain exact mixed traces of the six matrices \(K,K^L,K^R,K^{LR}\) (and adjoints) in their original spaces, with the contraction blocks inserted at designated vertices. The actual no-repeat row \(d,\ell\) and right \(p\) masks are retained by the same three independent role-color selectors of ec084227, using contractive projections on the *original identifier* in every space. They commute with each scalar block because that block acts only inside its original identifier. This gives precisely the original signed scalar-containing subterm; there is no right-prime or row enlargement.

Each such trace contains at least one factor incident to a selected scalar vertex, hence a nontrivial refinement with small global Schatten-six mass from ec084227 and 00f5ca74. The Hölder estimate for the mixed six trace is unchanged by (3)–(4). Hölder over levels, then Young, pay the finite union by \(\eta M_6+O_\eta(C^4 A^{-\delta})\), choosing the small constants before the finite sum. The original all-six-survive core can therefore be replaced by the **fully centered** product of the six \(\mathcal E_m\)'s on nonzero local differences.

This identity does not bound that product. For example, the complete local circulant on all \(m\) slots with entries \((e_m(k(s-t))+1/(m-1))1_{s\ne t}\), \(k\) a unit, has eigenvalue \(m(m-2)/(m-1)\) on the actual chirp at frequency \(k\), eigenvalue \(0\) on constants, and eigenvalue \(-m/(m-1)\) on every other frequency. This is a genuinely large active chirp; (3)–(4) do not bound its interaction across levels. No all-active, modular-axis, or fixed-parameter frozen-lemma closure is asserted.

[Reciprocal phase, insertion orientation and spectrum audit](check-first-box-prime-column-all-six-centered.py).
