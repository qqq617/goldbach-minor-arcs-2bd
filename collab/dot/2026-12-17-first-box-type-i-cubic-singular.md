# Type I: singular right cubic in the genuinely distinct prime trace

Status: in the true-unit low-\(bD\rho^2\) comparison, on levels with a dominant **prime** right factor \(Q\) and spectator \(B=R_0/Q\le A^{.110}\), remove the singular plane-cubic piece of the Q-all-distinct complete local fourth. This is a paid signed aggregate on the **same** true u-all-distinct sample by explicit finite intersection accounting. It isolates a nonsingular elliptic-curve trace as the generic dominant-prime obstruction, not an estimate for that remaining trace. On levels lacking such a dominant prime it does not change the prior whole-\(R_0\) scope. No frozen conclusion.

### 1. Exact local fourth trace as the cubic count

At odd prime \(p=Q\) take four nonzero, pairwise distinct scales \(m_1,\ldots,m_4\bmod p\). These are the true scales of the low Selberg chart. The \(Q\mid m\) axis may be split off beforehand in the positive comparison as in 1a258a32; Kloosterman values are real, so the choice of conjugate slots changes only the external coefficient products. A common unit output dilation is harmless. Define
\[
   \mathscr C_p(\mathbf m)=p^{-1}\sum_{x\ne0}\prod_i K_p(m_i x).
\]
Opening \(K_p\) and temporarily including \(x=0\) gives \(p^{-2}\sum_{a_i\ne0,\ \sum m_i/a_i=0}e_p(\sum a_i)\). The removed \(x=0\) term is exactly \(p^{-3}\). Normalize \(a_i=y v_i\) with \(y=a_4\ne0,\ v_4=1\). The number \(N\) of torus records \(v_1,v_2,v_3\ne0\) with \(\sum_i m_i/v_i=0\) is \(p^2-3p+3\): substitute \(w_i=m_i/v_i\) for the first three coordinates and use additive orthogonality for their nonzero sum constraint. If \(N_0\) also has \(\sum_i v_i=0\), the scaling sum is \(pN_0-N\). Thus this is exactly the plane cubic
\[
 C_{\mathbf m}:\qquad
       \sum_i v_i=0,\qquad
       \sum_i m_i\!\prod_{j\ne i}v_j=0
             \quad\text{in }\mathbb P^{3}_{\mathbb F_p}.
\]
Its boundary consists of precisely the six projective vertices at which two coordinates vanish (if one vanishes, the equation forces another; three cannot vanish on the plane). Therefore \(N_0=\#C_{\mathbf m}(\mathbb F_p)-6\) and
\[
 \boxed{\displaystyle
    \mathscr C_p(\mathbf m)=
       \frac{\#C_{\mathbf m}(\mathbb F_p)-p-3}{p}
                         -\frac3{p^2}-\frac1{p^3}.}                \tag{1}
\]
The genuine right unit mean uses \(1/(p-1)\) rather than \(1/p\), hence is \(p/(p-1)\) times (1). This factor is accounted for in applying the bound, not dropped as an exact identity.

### 2. Geometric singular sector, and the root support

All six boundary points are smooth: at the vertex \(v_i=v_j=0\) the linear term of the cubic in those two independent local coordinates is \(v_kv_l(m_i v_j+m_j v_i)\ne0\). Over the algebraic closure an irreducibility failure of a plane cubic gives a line component. None of the four boundary coordinate lines is such a component, since for example \(v_i=0\) restricts to the nonzero polynomial \(m_i\prod_{j\ne i}v_j\). Any other line component meets all four coordinate lines at boundary vertices. Two vertices sharing a zero coordinate already span its coordinate line, which is impossible. Thus the component must join two complementary vertices, e.g. \(v_1=v_2=0\) and \(v_3=v_4=0\), and is the line \(v_1+v_2=v_3+v_4=0\). On its dense unit part the equation is \((m_1-m_2)/v_1+(m_3-m_4)/v_3=0\); it vanishes identically only if both paired scales are equal. Pairwise distinct scales therefore make the cubic geometrically irreducible.

At an interior point, differentiating \(\sum_i m_i/v_i\) along the plane gives singularity iff all \(m_i/v_i^2\) are equal. This is equivalent over the algebraic closure to a relation \(\sum_i w_i=0\) with all \(w_i^2=m_i\). Such roots lie in \(\mathbb F_{p^2}\); split their sum into the two square classes using the basis \(1,\sqrt\eta\) for a nonsquare \(\eta\). A mixed split of sizes 1 and 3 cannot vanish. A split 2 and 2 forces the two members of each class to be negatives, giving two repeated scales, also excluded. Consequently singularity on the genuine distinct sector implies a **single common square class** \(\eta\in\{1,\eta_{\rm ns}\}\) and
\[
                        m_i=\eta w_i^2,\qquad
             w_i\in\mathbb F_p^\times,\quad w_1+w_2+w_3+w_4=0 .    \tag{2}
\]
The cubic can have at most one singular point over the algebraic closure: the line between two such points would have total intersection multiplicity at least four, impossible without a component. Hence the singular point is defined over \(\mathbb F_p\). Projection from this point to the projective pencil of lines is rational; all but its at most two tangent directions have one unique further rational intersection (the known double root leaves one linear factor). Therefore a singular geometrically irreducible cubic here has \(\#C=p+O(1)\). By (1) its local complete unit mean is \(O(p^{-1})\), uniformly. For a nonsingular cubic (1) is, of course, a multiple of the nontrivial elliptic Frobenius trace plus its explicit \(O(p^{-1})\) correction; it is not assumed small enough.

### 3. Exact aggregation of the paid piece, with true u-repeat intersections

In the chart \(R_0=Q B\) of 47661ac7, keep \(z,x_B\) fixed and group all coefficients **with the Q Kloosterman factor removed**. Thus let
\[
 c'_{a,r}(z,x_B)=\kappa_D\!\!\sum_{\substack{m\equiv a\;(u)\\m\equiv r\;(Q)}}
              a_m K_{uB}(m X_{uB}\bar Q^2),\qquad
 c'_r=\sum_a c'_{a,r}.
\]
The two-coordinate record \(m\bmod uQ\) is injective on the actual support, since \(J_D/(uQ)\ll1\). Normalized Weil gives
\[
       E'=\sum_{a,r}|c'_{a,r}|^2\ll_*VH,\qquad
       P'_Q=\sum_r|c'_r|^2=\kappa_D^2\mathcal B_Q(X_{uB}).
\]
The true measure on \(x_B\) is \(\varphi(R)/(R\varphi(B))\), obtained by summing the genuine \(x_Q\)-units once and using their normalized mean. It is at most \(1/B\), with **no** repeated right-density factor.

Expand the Q-distinct singular mask first, using (1) at the completed Q unit coordinate. Keep an arbitrary *exact u-equality intersection* (for use in inclusion-exclusion of true U-distinct), specified by a partition of the four u-slots. At fixed right residues \(r_i\), each singleton u-block sums exactly to \(c'_{r_i}\) or its conjugate. For any block of size \(d\ge2\), Hölder \(d\) on the common u-index followed by \(\ell^d\le \ell^2\) bounds the modulus by the product, over its slots, of \((\sum_a|c'_{a,r_i}|^2)^{1/2}\). This is a calculation on the actual grouped coefficients; no signed inequality for a more restrictive mask is assumed. Thus the four resulting nonnegative single-variable envelopes \(F_i(r_i)\) have \(\ell^2(r_i)\) norms respectively \(\sqrt{P'_Q}\) for the \(n_0\) singleton slots, and \(\sqrt{E'}\) otherwise.

Take the absolute majorant for the local mean using (2). For either common square class, mapping \(F_i(r)\) to \(F_i(\eta w^2){\bf1}_{w\ne0}\) increases its squared norm by at most 2. The number of possible roots only *majorizes* the singular indicator; no arbitrary extension of a signed trace is being claimed. The root relation's weighted sum is bounded by \(p\prod_i\|F_i(\eta w^2)\|_2\), by Young's inequality on two convolutions followed by Cauchy. This exactly offsets the local \(O(1/p)\) from (1). Thus at fixed \(z,x_B\), after true Q averaging the witness intersection has absolute bound
\[
                  \ll_* (P'_Q)^{n_0/2}(E')^{(4-n_0)/2}.
\]
No U-repetition case is \(n_0=4\); every finite U-equality incidence has its actual singleton count. Pairwise Q-distinct was used before the bounded local formula, and can then only suppress these positive root envelopes. This is disjoint from the already-paid Q-repeat sector.

As in 1a258a32, the aggregate nonzero \(\ell\) modes of this fixed mask are precisely the actual short smooth \(\ell\) sample minus its complete unit-u \(j=0\) part weighted by \(P/u\). Apply the preceding positive bound to each. The batched right comparison 47661ac7 gives \(\int(P'_Q)^2\ll_*L_Q\mathfrak B\) on either measure, where \(\mathfrak B=NP(V/\rho)(VH)^2\); pointwise \(E'\ll VH\) and the measure mass \(O_*(NP V/\rho)\) give right ratio \(\ll_* L_Q^{n_0/4}\) by Hölder. Finite exact inclusion-exclusion over u-repeat edges therefore proves the same bound on the **actual u-all-distinct singular term**. With \(L_Q\ge1\) the worst right ratio is \(L_Q\), so after original Cauchy the worst exponent is the same \(-.003205\) of the pooled .110 comparison. No partial positivity of the signed output is used.

The remaining actual u/Q-distinct bulk on dominant-prime levels now involves the **nonsingular** elliptic trace in (1). This note does not give cancellation in that trace. Outside the canonical dominant cutoff it makes no claim beyond the previous whole-\(R_0\) results.

Finite checker `python -B collab/dot/check_first_box_type_i_cubic_singular.py`: 784 distinct-scale cubic instances, 20 singular cases, 88,672 torus incidences, and 4,704 boundary records, with exact root classification and integer count normalization.
