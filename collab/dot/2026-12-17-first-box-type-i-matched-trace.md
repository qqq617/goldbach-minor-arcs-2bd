# Type I: matched pair sums or products in the pure dominant-prime trace

Status: on the existing dominant-prime \(Q\) levels with spectator \(B\le A^{.110}\), pay the genuine signed Frobenius-trace sector where a pairing of four u/Q-distinct, Q-unit scales has either equal pair sums or equal pair products modulo \(Q\). This includes nonsingular cubic examples. Right and left repetitions, singular curves, and the universal offset are the earlier exact deletions. Nothing here bounds the generic unmatched trace or changes the comparison on other levels.

### 1. Exact pair identity and pure trace kernel

At an odd prime \(p=Q\), for unit \(m,n,x\), set \(P=mn\), \(S=m+n\), and \(D_{S,P}(t)=\chi((t-S)^2-4P)\), with \(\chi(0)=0\). Then
\[
 K_p(mx)K_p(nx)=1_{m=n}+p^{-1/2}\sum_{t\in\mathbb F_p} D_{S,P}(t) K_p(tx).       \tag{1}
\]
Open both normalized Kloosterman sums in \(a,b\ne0\). The \(a+b=0\) terms give exactly \(1_{m=n}-1/p\) since \(x\) is a unit. Otherwise \(v=a+b\ne0,\ r=a/v\ne0,1\); the second index is \(t=m/r+n/(1-r)\), with \(r\)-root count \(1+D_{S,P}(t)\) for \(t\ne0\). At \(t=0\) it is \(D_{S,P}(0)\) from the linear equation (also when \(m=n\)), not \(1+D_{S,P}(0)\). The \(r=0,1\) roots never occur since \(m,n\) are units. Sum \(v\) to get the displayed Kloosterman factor. The all-t constant sum of \(K_p(tx)\) is zero for unit x, and the missing \(K_p(0)/\sqrt p=-1/p\) exactly cancels the first \(-1/p\). No use at \(x=0\) is required.

Group the true four Q-distinct scale slots as \((12)(34)\) for the moment (any pairing works; the finite Kloosterman factors are real). With \((S,P)=(m_1+m_2,m_1m_2)\) and \((S',P')=(m_3+m_4,m_3m_4)\), their exact complete-right unit mean is
\[
 \frac{\sum_t D_{S,P}(t)D_{S',P'}(t)-1-3/p-1/p^2}{p-1}.
\]
For verification the exact Kloosterman Gram over right units is
\[
 \sum_{x\ne0}K_p(tx)K_p(t'x)
   =p1_{t=t'\ne0}-1_{t,t'\ne0}+1_{t=t'=0}-1/p .
\]
Use (1), \(\sum_t D_{S,P}(t)=-1\) since \(P\ne0\), and \(D_{S,P}(0)=1\) since the two roots are distinct. Compare with (1) of f6db182e: writing \(\widetilde t=p+1-\#C_{\mathbf m}(\mathbb F_p)\) on all Q-distinct scales (including singular temporarily), the **pure** trace kernel is
\[
        \frac{\widetilde t}{p-1}
        =-\frac{1+\sum_t D_{S,P}(t)D_{S',P'}(t)}{p-1}.                \tag{2}
\]
This handles the constant and exact unit measure without invoking a previous offset estimate under a new mask. On nonsingular curves \(\widetilde t\) is the Frobenius trace; at singular Q-distinct curves it has \(O(1)\) size. The sign convention for the right contribution is immaterial to the absolute bound on the aggregate.

### 2. Transport norm for genuinely matched pairs

**Matched sums \(S=S'\).** At fixed S, allow \(P\ne0\) with internal discriminant \(S^2-4P\ne0\). The matrix \(A_S(t,P)=\chi((t-S)^2-4P)\) is convolution by \(\chi\) in the P-variable up to the dilation by 4, followed by a pullback of multiplicity at most two under \(t\mapsto(t-S)^2\). Additive Fourier of \(\chi\) has magnitude \(\sqrt p\) at every nonzero frequency and zero at zero, so \(\|A_S\|_{2\to2}\le\sqrt{2p}\). Thus (2), the normalized Gram plus a rank-one constant, has \(O(1)\) operator norm on the product coordinates; setting the same-product diagonal to zero only subtracts a diagonal matrix with uniformly bounded entries. At fixed S, Q-all-distinct is exactly the two internal root distinctions and \(P\ne P'\): a shared root forces the other root equal since the sums coincide.

An independent Mellin check gives the same norm as the geometric one. With \(\mathcal L(\lambda)=\sum_w \chi(w(w-1)(w-\lambda))\), 
\[
 \sum_t D_{S,P}(t)D_{S,P'}(t)
    =p1_{P=P'}-1+\chi(P)\mathcal L(P'/P).
\]
Here substitute \(z=(t-S)^2\), with \(1+\chi(z)\) roots, then scale the cubic term by \(4P\). For any multiplicative character \(\eta\), extended by zero at zero even if principal,
\[
 \sum_{\lambda\ne0}\bar\eta(\lambda)\mathcal L(\lambda)
            =\chi(-1)J(\bar\eta,\chi)^2 .
\]
It follows by \(\lambda=w v\) at \(w\ne0\); the two equal Jacobi factors have magnitude \(\sqrt p\) if the three characters are nonprincipal, and magnitude 1 in the two exceptional cases \(\eta=1,\chi\) (respectively \(J(1,\chi)=-1,\ J(\chi,\chi)=-\chi(-1)\)). This derivation only uses P,P′ units. The zero numerator/product slots were already removed by the actual Q-axis comparison in the unchanged true-unit chart.

**Matched products \(P=P'\).** At fixed \(P\ne0\) let \(A_P(t,S)=\chi((t-S)^2-4P)\). This time it is a circulant in \(t-S\). The additive Fourier of its kernel at \(\xi\ne0\) is exactly \(S_p(1,P\xi^2)\), since the root count for \(w=v+P/v\) is \(1+\chi(w^2-4P)\). At \(\xi=0\) it is \(-1\). Consequently \(\|A_P\|\le2\sqrt p\) by Weil and the same pure trace matrix in S has \(O(1)\) norm, after deleting the same-sum diagonal and the independent internal-repeat coordinates with \(S^2-4P=0\). A shared root in the two pairs now forces equality of the other root because P is a unit; hence these projections are exactly the Q-all-distinct restrictions, not an unjustified absolute bound on a partially masked kernel.

### 3. Actual pair energies, true u constraints, and finite overlaps

All estimates here are pointwise at fixed true \(z,x_B\) before using the two positive left measures. Use the actual \(c'_{a,r}\) and \(c'_r\) of f6db182e with the Q factor **removed**, and the two energies
\[
       E'=\sum_{a,r}|c'_{a,r}|^2\ll_*VH,\qquad
       P'_Q=\sum_r|c'_r|^2=\kappa_D^2\mathcal B_Q(X_{uB}).
\]
The first uses exact injection of m into \((m\bmod u,m\bmod Q)\), the second the actual pooled B_Q norm. The right density is \(\varphi(R)/(R\varphi(B))\) after the exact normalized Q average, counted only once.

For any true u-equality intersection, partition the slots by their required equal u-residues, and fix all cross-pair u labels before transporting the pair arrays. In each pair coefficient: original singleton labels sum exactly to \(c'_r\) (with the proper conjugation); a class wholly inside one pair sums over its one u-label, bounded by the product of per-root \(\ell^2(a)\) norms; and cross-pair class labels are kept fixed. There are at most two ordered Q-root pairs \((r_1,r_2)\) for a given \((S,P)\). Hence by Cauchy at each ordered-root coefficient, the summed squared norm over \(S,P\) and the retained cross-pair labels is at most
\[
                    2(P'_Q)^{k} (E')^{2-k},
\]
where \(k\in\{0,1,2\}\) is the number of singleton slots in that pair. To see the \(E'\) factors, independently sum each retained class label after squaring. If the two slots have the same retained cross label, their product of squared weights sums to at most the product of each separate squared sum. If the class is internal, its earlier \(\ell^2\) estimate already gives these factors. No unused cross label is counted on one side: by definition each occurs in both pairs.

For sum matching apply the transported \(O(1)\) operator on P,P′ at fixed S and fixed shared labels; for product matching apply its S,S′ version at fixed P. Cauchy over the remaining invariant and shared labels bounds the full fixed witness by
\[
                  O((P'_Q)^{n_0/2}(E')^{(4-n_0)/2}),              \tag{3}
\]
where \(n_0\) is the number of u-singleton slots. These are signed **complete** local contractions before any absolute value on the aggregate; taking \(|t|\) at each tuple would not give this bound.

For the finite union of six witnesses, sum–sum intersections are impossible for Q-distinct scales at odd p, and a same-pairing sum–product intersection likewise forces repeated scales. Two crossed product matches force an opposite pair \(m_i=-m_j\) (divide the equal products, giving \(\pm\) and exclude equality), hence two opposite pairs. A sum match crossed with a product match also forces opposite pairs: write \(m_1+m_2=m_3+m_4=S\), \(m_1m_3=m_2m_4\); then \(S(S-m_1-m_3)=0\), and \(S\ne0\) implies a repeated scale. Thus any nonempty intersection of distinct witnesses is either empty or has a specified opposite-pair partition. On the latter, the bounded trace kernel and Cauchy in each opposite pair bound the absolute aggregate by (3) (the same u-block projections apply after grouping the q-labels). This treats all higher intersections, and retains the actual complex conjugate slots throughout.

The previous singular root convolution in f6db182e remains valid with an added right-only matched-sum/product condition: after applying its local \(O(1/p)\) bound and grouping same q-labels, that condition can only suppress the nonnegative root envelope. This proves the actual singular intersections of these new masks without subtracting unrelated signed bounds. Thus one can remove either the whole extended \(\widetilde t\) matched sector, or exactly its nonsingular part after subtracting this checked overlap.

### 4. Final normalization and residual

Use the two true positive measures (short \(\ell\) and full unit-u with \(P/u\)) exactly as in f6db182e; their difference is the aggregate of nonzero \(\ell\) modes for these fixed equality masks. From 47661ac7, \(\int (P'_Q)^2\ll_* L_Q\mathfrak B\) on both, and \(E'\ll_*VH\); integrate (3) by Hölder to get ratio \(L_Q^{n_0/4}\) at the same right target. The worst is \(n_0=4\), hence after original \(W_\rho\) normalization the worst exponent is still \(-.003205\) on the .110 frame. U-all-distinct is imposed by exact finite inclusion-exclusion of its repeat edges using (3). The signed generic remaining on these prime levels has pairwise distinct u- and Q-scales, a nonsingular cubic, and **no** matching of pair sums or pair products at Q. No generic trace bound is asserted.

Finite checker `python -B collab/dot/check_first_box_type_i_matched_trace.py`: 7,112 exact cyclotomic Kl pair products, 50 Mellin character blocks including exceptions, 606 exact product Fourier cases, 482 cubic/Gram links, and 1,368 opposite-pair overlap checks.
