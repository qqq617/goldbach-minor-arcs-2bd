# The true nonzero opposite-cusp remainder of the sampled fourth

This is a strictly scoped reduction of the sufficient **positive sampled fourth** in 6846b484. It pays the actual diagonal, repeated-right part, and the whole n=0 term after h-Poisson. It leaves an unsolved smooth-integer-d family of genuine opposite-cusp sums with **four distinct** right primes and **nonzero n**. It is not a bound for that family, a transfer to the previous wide-h covariance, or a spectral Voronoi estimate.

## 1. A new positive enlargement of the sampled right square

Fix \(b\le A^{.0054}\) in the bridge, \((A,b)=1\), \(C=NS,\ L=FS\), and one pair of its separated frozen right modes. Write \(c=dq\asymp C/b\), \(d\asymp N\), \(q\asymp S/b\), and \(Y_d=-A/(b h)\), \(0<|h|\ll PA^\eta\), \(h\) a d-unit. The original sample has prime \(d\parallel c\) and unit \(Y\bmod c\). Use a symmetric nonnegative smooth majorant \(W_h(h/P_*)\) with \(P_*=PA^{O(\eta)}\), and similarly smooth nonnegative majorants at N and S/b for the d and q slots. In an **entirely nonnegative square**, replace prime d by integers in its original dyadic range (with smooth enlargement), and \((d,q)=1\) by unrestricted shared primes. Keep \((d,Ab)=1,\ (q,A)=1\), the actual h-unit gate, and \(r\nmid b d q\) in every right slot. The caps may be chosen with d strictly less than every right prime because \(S/N\) has a fixed power gap. No earlier signed sector is enlarged.

For each actual \(d,q,h\), choose \(Y_0\equiv-A/(b h)\pmod d\) and enlarge positively to **all** \(Y=Y_0+d t\bmod d q,\ t\bmod q\). This is valid also when \((d,q)>1\): the steps are distinct and give precisely the fiber modulo d. They satisfy \((Y,d)=1\) and in particular never introduce \(Y=0\bmod d q\). We may now estimate the same diagonal-subtracted product by the two separate fourth powers of the original cap families plus twice the same-right squared part. By elementary one-digit Poisson at any actual nonzero \(Y\bmod c\),
\[
          \max_r|T_{i,r}(c,Y)|\ll K,\qquad
          \sum_r|T_{i,r}(c,Y)|\ll_\epsilon A^\epsilon S.
\]
For the second inequality, effective lifts \(z\equiv\pm Y\bar r\bmod c\) with \(|z|\ll(c/K)A^\eta\) satisfy \(r z=\pm Y+c\,u\) with \(|u|\ll(S/K)A^\eta+1\); the divisor integer is nonzero, the lift is fixed per recovered prime, and the uniform Schwartz tails are harmless. This proof does not require \(Y\) to be a c-unit. Thus the same-right squared part is \(O_\epsilon(A^\epsilon(SK)^2)\) per position.

For each fourth power split into the real and imaginary single-family tables; their right digit caps are still the genuine compact nonzero caps or their reflected conjugates. Put \(z_r\) for the real slot, \(B_2=\sum_r z_r^2\), and \(\mathcal E_4=\sum_{r_1,r_2,r_3,r_4\ {\rm distinct}}\prod_i z_{r_i}\) in ordered positions. The exact Newton inequalities of #515 apply: \((\sum z_r)^4\le 2\mathcal E_4+86 B_2^2\) and \(|\mathcal E_4|\le5(\sum z_r)^4+21B_2^2\). The inherited pointwise bounds give \(B_2^2\ll_\epsilon A^\epsilon(SK)^2\) on this entire enlargement. Hence **all repeated-right payment**, including the separate actual diagonal, costs
\[
 \ll_\epsilon A^\epsilon \frac{P}{N}\frac{C^2}{b^2}(SK)^2
\]
using the actual \(O_\epsilon(A^\epsilon N P(S/b)^2)\) positions. This simpler pointwise payment does not require assigning arbitrary cancellation to any signed repeat class.

## 2. Complete t and then h, with the original denominator units

For a distinct-four term write \(m=\prod_{i=1}^4 r_i\) and \(B_m=\sum_i u_i m/r_i\), where \(u_i\) denotes the signed nonzero original digit, \(|u_i|\ll K<\min_i r_i\), with the signs of the chosen real-slot caps incorporated. Its phase is \(e_{dq}(-B_m Y\bar m)\). The integer \(B_m\) is nonzero: at \(r_i\) only \(u_i m/r_i\) survives, a unit. Summing the complete t fiber gives
\[
 \sum_{t\bmod q} e_{dq}(-B_m(Y_0+d t)\bar m)
 =q\,1_{q\mid B_m}\,e_d(A k\,\overline{b m h}),
 \qquad k=B_m/q\quad(q\mid B_m).
\]
The t-geometric progression uses only the true \((q,m)=1\), and the reduction of \(e_{dq}(-q kY_0\bar m)\) to d is exact even if d and q share primes. All sign conventions for the reflected cap are included in the signed \(B_m\). There is no additional reciprocity real phase. In particular k is a nonzero integer, and each q divides \(B_m\) exactly, not modulo a shorter conductor.

With \(\widehat W_h(x)=\int W_h(y)e(-xy)\,dy\), the exact h completion is
\[
 \sum_{h\in\mathbb Z}^{(h,d)=1} W_h(h/P_*) e_d(A k\,\overline{b m h})
   =\frac{P_*}{d}\sum_{n\in\mathbb Z}
       \widehat W_h(nP_*/d)\,S_d(n,A k\overline{b m}).
\]
It keeps all actual h-units at the composite modulus d. The true n=0 weight, including the prescribed remaining real modes, is handled jointly below; only after exact Poisson is the other aperture \(|n|\ll_\epsilon A^\epsilon N/P\) effective.

For orientation, at level \(M=bm\) take the standard cusp-0 scaling \(\sigma_0=\left(\begin{smallmatrix}0&-1/\sqrt M\\\sqrt M&0\end{smallmatrix}\right)\). For \(\gamma=\left(\begin{smallmatrix}\alpha&\beta\\M\zeta&d\end{smallmatrix}\right)\in\Gamma_0(M)\), the lower-left of \(\gamma\sigma_0\) is \(d\sqrt M\), with \(\beta\zeta\equiv-\bar M\pmod d\); the corresponding terms are \(e_d(n\beta-k' \zeta)\). This gives exactly \(S_d(n,k'\bar M)\), \(k'=A k\), at the genuine opposite cusp. No squarefreeness of b is needed for this geometry; m consists of four distinct right primes and is coprime to b. The \((d,A)=1\) gate remains outside the geometric kernel and has **not** been absorbed into a spectral estimate. Numerators n, k keep both signs.

## 3. Joint zero mode and the unsolved remainder

At n=0 do not separately bound signed Ramanujan terms. Instead replace the h-Poisson by its **entire** d-unit average:
\[
 \frac{P_*}{d}\widehat W_h(0)
   \sum_{h_0\bmod d}^{*}\sum_{t\bmod q}
       \mathcal E_4(dq,Y_0(h_0)+d t)
 =\frac{P_*}{d}\widehat W_h(0)
   \sum_{\substack{Y\bmod d q\\(Y,d)=1}}\mathcal E_4(dq,Y).
\]
The map \(h_0\mapsto-A/(b h_0)\) permutes all d-units by the exactly retained \((d,A b)=1\). Each resulting fiber has q points even for repeated factors of d and q; the prime and composite cases are thus identical here. In particular the average omits the global Y=0 exactly. No p-unit or primitive c-unit assumption is claimed for Y. The signed n=0 subterm is therefore bounded by \(P_* /N\) times the full nonzero-class fourth bound and \(B_2^2\) via the second Newton inequality. Use pinned [#516(1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/516-simultaneous-multiples-in-the-fourth-moment.md) at \(c\asymp C/b\) with original \(H_{\rm test}=K,\ M_{\rm test}=S\); \(SK\ll C/b\ll S^3\) has slack. The fixed deletion \(r\mid b\) is a fixed subset at b, and only bounded divisor multiplicity is paid in replacing witnesses d,q by c. Thus n=0 costs
\[
 \ll_\epsilon A^\epsilon\frac{P}{N}
       \left(1+\frac{bS}{N}\right)\frac{C^2}{b^2}(SK)^2.
\]
The worst relative exponent even against the tighter \(C^2(SK)^2/b^2\) is \(-.012000\): the second factor has combined exponent \(\log_A b+q_*-2z\), and \(\log_A b\le.0054\). Repeat/diagonal terms have worst \(-.027340\). These are both strictly below the required \(-.0054\) sample loss.

Consequently it would suffice to bound the signed surviving sum, for the genuine frozen families, with the factors
\[
 w_d(d/N)w_q(qb/S)\ \frac{qP_*}{d}\widehat W_h(nP_*/d)\,
 1_{q\mid B_m}\ S_d(n,A(B_m/q)\overline{b m}),
 \qquad n\ne0,\quad r_1,r_2,r_3,r_4\ {\rm distinct},
\]
by \(O_\epsilon(A^{-.0054+\epsilon}C^2(SK)^2)\), retaining all indicated digit weights and true d, q and right-prime unit gates. This follows from the exact reduction **if** that signed opposite-cusp bound is proved. Neither termwise Weil nor a formal cusp switch with an untracked relative Atkin–Lehner sign proves it.

[Finite fiber, Poisson front, cusp convention and corner checker](check_first_box_ell_sampled_cusp.py).
