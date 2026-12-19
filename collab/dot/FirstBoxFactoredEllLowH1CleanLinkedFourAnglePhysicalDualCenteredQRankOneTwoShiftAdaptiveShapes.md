# Adaptive two-shift shapes with an arbitrary shortest left phase

This is an extension of the **same** two-shift comparator of [TwoShiftHighDirection](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneTwoShiftHighDirection.md), with the same original linear short/high split of [ShortDirectionsLinear](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneShortDirectionsLinear.md). It covers its zero-share and exactly-one-share unequal-angle high-direction pieces on the actual adaptive shortest-vector condition below, including nontrivial left phases. Shared equal-angle, at least two shared roles and same-direction pieces had already been paid in this exact comparator. There is no transfer of an earlier unshifted spectral shape or a short-direction covariance norm. The genuine remaining adaptive complement is explicitly outside the theorem.

## 1. Common chart, actual content, and all original unit tags

Let $s=0$ for zero share and $s=1$ for a single shared prime $p_0$ with unequal genuine angles. Set $p_0=1$ when $s=0$. Write $U_0,V_0$ for the actual **unshared** right products (four primes each if $s=0$, three each if $s=1$), $P=U_0V_0$, $N=p_0 P$, $Q=p_0 U_0$. Use the exact zero-share chart of TwoShiftHighDirection and the exact six-slope chart of [TwoShiftUnequalShare](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualCenteredQRankOneTwoShiftUnequalShare.md). In both charts the slope lattice is
\[
      \Lambda_P=\{(R,X')\in\mathbb Z^2:R+c Z X'\equiv0\bmod P\},
\]
scaled by $(A_{\rm sc}/N,T/N)$, with real covolume $A_{\rm sc}T/(p_0N)$. In the unequal case the shared p-index map is exactly (1) of TwoShiftUnequalShare, with both individual nonzero linear Fourier masks; shared p is not a slope prime. All constants and genuine indexed horizontal copies of output-unit IE, even those with the same geometric coset, are as in those exact comparisons.

Choose the actual shortest primitive lattice vector $b=(R_b,X_b)$ and a reduced basis. Put $D=1/\lambda_2$ and $G_b=(X_b,d)$. This note imposes just the true arithmetic census condition
\[
                         D^2\le d G_b .
     \tag{1}
\]
In particular $D\le d$ since $G_b\le d$. It includes **every left phase** when $\lambda_2\ge d^{-1/2}$, as well as the original phase-trivial $\lambda_2\ge1/d$ range when $d\mid X_b$. Keep the original high-direction input and actual $\nu$-unit sector from the parent; no nontriviality or triviality hypothesis on $e_d(A_0X_b\bar N)$ is made. The census and shape selectors are on original tuple pairs and the fixed original frame, before either shift.

Write $k=\gcd(R_b,X_b)>0$ as ambient content and $b=k(R_*,X_*)$. Lattice primitivity implies $k\mid P$ squarefree. Indeed if a common divisor is prime to P, or a common p-prime in P occurs to order at least two, dividing out that prime preserves every slope congruence and shortens b. At all primes of $P/k$ the reduced vector is consequently a slope vector with $X_*$ a unit. At p dividing k the X-unit on the b-line is constant; do not open it as a moving AP. The shared-p linear masks in the unequal chart are handled exactly as there: any constant mask is retained, and the nonconstant masks give one class each, with a simultaneous intersection either empty or the same class. Thus the Fourier-unit IE progression has a squarefree distinct-prime modulus
\[
 g=g_U g_V g_p,\quad
 g_U\mid U_0/k_U,\quad g_V\mid V_0/k_V,\quad
 g_p\in\{1,p_0\},
\]
where $k=k_Uk_V$ is split by the actual unique products. At $s=0$ take $g_p=1$. No repeated p period or covered content gate is counted as a moving unit at any place.

Shortest caps give $|R_b|\ll_* TD/p_0$ and $|X_b|\ll_* A_{\rm sc}D/p_0$. The latter is nonzero: otherwise $R_b$ is a nonzero P-multiple, impossible by the cap and $D\le d\ll_*A^{.290050}$. Since right primes in k are prime to d, $k\mid X_b/G_b$. The bound
\[
 |X_b/G_b|\ll_* A_{\rm sc}D/(p_0G_b)
       \ll_* E\sqrt d/p_0\ll_*A^{.744305}/p_0
\]
shows that j=$\omega(k)\le2$ for zero share, and $j\le1$ for one share. For every right prime outside k the true integer carrier $R_*+c zX_*$ is nonzero: otherwise all slope angles outside k would coincide as genuine signed integers, since $X_*$ is a unit at those primes and the exact effective caps are $o(p)$. The original distinct three p-angles in each tuple forbid this; after deleting the shared role if present and at most j content roles, at least one tuple still has two genuine unequal remaining p-angles. This also excludes $R_*=0$. The original arbitrary-order tails are paid before these integer uniqueness assertions. Thus outside k, at fixed b and actual angle its prime is recovered divisor-many; at fixed b and prime the signed angle is unique. At the content roles and the shared p keep their actual angle volumes and free true prime menus.

At fixed $p_0,k,G_b$ and $\lambda_2$ dyad the b census is
\[
              O_*\!\left({A_{\rm sc}T\over p_0^2 k^2}
                              {D^2\over G_b}\right).
\]
This uses $G_b\mid X_*$, both true nonzero coordinate endpoints, and the two shortest caps. Sum the right p menu if $s=1$ and actual content-prime menus, fixed in their finite role assignments. Sum actual $G_b\mid d$ and positive scaled dyads with ordinary subpower loss. Consequently the census relative to $A_{\rm sc}T P_\theta^2$ is at most
\[
                O_*\!\left({D^2\over G_b} S^{-(s+j)}\right).
\]
The signed AP Poisson carries a transverse factor $1+\lambda_2$ for arbitrary $\lambda_2$ (including $\lambda_2>1$): the number of transverse lines is $O_*(1+\lambda_2^{-1})$ and the prefactor is the scaled covolume. Its cost normalizes to $O_*((1+\lambda_2)(1/g+\lambda_1))$ trivially, or $O_*((1+\lambda_2)/g)$ on a small-$g$ true near encounter. The crucial compensation is exact:
\[
       (1+\lambda_2)D^2/G_b
       =D^2/G_b+D/G_b\le 2d
\]
by (1) and $D\le d$. In particular no small transverse minimum has been silently required. Also $\lambda_1\ll_*A_{\rm sc}T D/(p_0N)\ll_* A^{-.759070}$.

## 2. The actual arbitrary-phase affine near box

After choosing the second address as origin, write $(l,v)$ for the two actual signed shifts, normalized by the original $U_{\rm sh}\asymp T$ and $V_{\rm sh}\asymp A_{\rm sc}$. For the b-line step $g$, the common left phase is $e_d(A_0 g X_b\bar N)$ and the first right phase is linear in the stepped b. Since $b=k b_*$, that right phase has factor k before reciprocity at either product. Cancel the actual right factors $k_V g_V$ in the opposing inverse and $k_Ug_Ug_p$ in the first modulus. This gives exact right phase
\[
            e_{\mathcal Q}(\Psi_*(l,v)\overline{V_1}),\qquad
 \mathcal Q=Q/(k_U g_Ug_p),\quad V_1=V_0/(k_Vg_V),
\]
where $\Psi_*$ at unshared first primes is $lX_*+vR_*$, and at the optional still-present shared p it is the true CRT local linear expression from (1) of TwoShiftUnequalShare. The output class phases are still constant on each original horizontal copy and do not change this progression phase. There is no replacement of a high unit with a density prior to line Poisson.

Let $t=s+j+\omega(g)$. If $t\ge3$, use the direct bound of §1 to obtain raw $d(S^{-3}+\lambda_1)$, strict. If $t\le2$, the genuine line-Poisson encounter window is $\ll_*g\lambda_1\ll_*A^{-.1586}$. Represent the left phase step by the fixed real fraction $\theta_d$ modulo 1. The exact right residue can have a near encounter only if there is an integer y with
\[
  \mathcal Q\mid\Psi_*(l,v)-V_1y,\qquad
                 |y-y_c|\ll_*Y,\qquad
    y_c=-\mathcal Q\theta_d,\quad Y=\mathcal Q g\lambda_1=(Q g_V/k_U)\lambda_1 .
\]
The real center is kept; it is **not** replaced by 0 when the actual shortest left phase is nontrivial. This assertion is from exact AP Poisson and its shifted transform; outside the soft near window the appropriate stronger original derivative orders give arbitrary-power decay. Now use absolute bounds on surviving contributions and, if shared p is still present, relax solely its one congruence. With $U_1=U_0/(k_Ug_U)$ the necessary condition is
\[
             U_1\mid X_* l+R_* v-V_1 y,\qquad |y-y_c|\ll_*Y. \tag{2}
\]
The n=0/1/2 raw baseline after true counts and the genuine line factor is $O_*(d S^{-t})$. The organic proportions satisfy
\[
  {Y\over U_1}\le_*p_0g\lambda_1\ll_*A^{-.1586},\quad
  {Y\over U_{\rm sh}}\ll_*{g_V D A_{\rm sc}\over k_U S^4},\quad
  {Y\over V_{\rm sh}}\ll_*{g_V D\over k_U X}.
\]
In particular loss of the one p congruence in (2) is only a p factor in the natural volume, canceled by the actual $S^{-s}$ in the baseline. None of these proportional counts is assumed uniform for a rank-one affine box.

## 3. Affine difference ranks and true original witnesses

For fixed v the possible $(l,y)$ in (2) are in an affine translate of the homogeneous lattice of determinant $U_1$. Use the centered enlarged **difference** rectangle for the two scaled minima. Rank two gives the true uniform translated count $O_*(U_{\rm sh}Y/U_1)$ at each v. Rank zero gives at most one point per v and raw $d/U_{\rm sh}$ suffices. In rank one let $(l_0,y_0)$ be its genuine primitive line vector and $M_1=\max(|l_0|,U_{\rm sh}|y_0|/Y)\ll_*U_{\rm sh}$. The affine fiber has at most $O_*(U_{\rm sh}/M_1)$ points. Its vertical case is empty since $Y\ll_*U_1$ and $V_1$ is a unit there. If $y_0=0$, one has $U_1\mid l_0$, so raw $d S^{-t}/U_1\ll_*d/S^4$ pays. In
\[
                         l_0 X_*=V_1 y_0+U_1 k_0
\]
a $k_0=0$ similarly forces $V_1\mid l_0$, also strict. The bounds use the true $X_*$ units outside k and the actual shared/content/g product factors in t.

Now $z=l_0 y-y_0 l$ lies in a true **affine** box centered at $l_0 y_c$ of scale $B=Y M_1$. Its necessary congruence is $U_1\mid l_0 R_*v-V_1 z$. For this second box likewise classify the differences of its actual points, not rank about the artificial origin. If there are two independent differences, the homogeneous scaled second minimum is bounded and the translated count is $O_*(V_{\rm sh}B/U_1)$. Combined with $1/M_1$ it gives the natural proportion $Y/U_1$, hence raw $\ll_*d\lambda_1$. If there is one possible point only, or if all differences are vertical (so the actual v is constant), use the entire single affine v fiber. It has fraction $\ll_*1/(V_{\rm sh}M_1)\le_*Y/(U_{\rm sh}V_{\rm sh})$ since $y_0\ne0$. This term is at most $dD/S^4\ll_*d^2/S^4$. No term is lost when the single actual v is **nonzero**.

If all differences are horizontal, the actual z is constant (not necessarily zero) and the v addresses lie in one affine class of spacing $U_1/\gcd(l_0R_*,U_1)$ if nonempty. Its additive endpoint contributes the single-v case just paid. The other contribution is bounded after the h-fiber factor by $\gcd(R_*,U_1)/U_1$. At most two actual right primes in this gcd can have the exact zero angle. With at most one the original raw census is $\ll_*d/S^3$; with two designate one of the at most two zero roles, restoring its omitted angular volume to save $L_q\gg_*A^{.075155}$. The raw bound in the latter case is $d/(S^2 L_q)\le_*A^{-.384885}$. This accounting holds for both actual shared shapes and every content/IE allocation, since $S^t U_1\gg_*S^4$ (each omitted first-side prime was counted in t). It does not assume a horizontal affine row passes through the origin.

Otherwise the actual differences span a nonzero line with primitive vector $(v_0,z_0)$ both nonzero. Its true number of affine points is absorbed by $O_*(\min(V_{\rm sh}/|v_0|,B/|z_0|))$ because at least two actual points occur. As before, composite lag density is bounded by $\min(1/(M_1|v_0|),Y/(V_{\rm sh}|z_0|))$. For $t=0,1,2$ put $\Theta_t=A^{.6630},A^{.3630},A^{.0650}$. If either $M_1|v_0|$ or $(V_{\rm sh}/Y)|z_0|$ exceeds $\Theta_t$, the genuine total $d S^{-t}/\Theta_t$ is strict (peak $-.372840$). Otherwise
\[
                  l_0 R_* v_0=V_1 z_0+U_1 w_0
\]
is an exact signed relation for the difference vector. Together with the first line relation it constructs the same synthetic witnesses $(a_r z_0,y_0v_0)$ and $(a_r w_0,k_0v_0)$ modulo $U_1,V_1$ respectively. In particular their congruences are homogeneous even though the actual physical lag hits were affine. The elementary bounds are
\[
\begin{split}
 |y_0v_0|&\ll_*\frac{g_V D A_{\rm sc}\Theta_t}{k_U S^4},
 &|k_0v_0|&\ll_*\frac{g_U D A_{\rm sc}\Theta_t}{k_V S^4},\\
 |z_0|&\ll_*\frac{g_V D\Theta_t}{k_U X},
 &|w_0|&\ll_*\frac{g_U D\Theta_t}{k_V X}.
\end{split}
\]
The nonzero second coordinates are retained. The content factors exactly cancel in the determinant ratio against the actual true respective direction, since $U_1=U_0/(k_Ug_U)$, $V_1=V_0/(k_Vg_V)$ and $f A_{\rm sc}/E=a_r$. Those determinant ratios are $\ll_*g_U g_V D a_r\Theta_t/S^{4-s}$. With $D\le d$, the shift thresholds above, and $a_r\le f\le A^{.1700}$, they have worst power at most $-.074110$ (zero share) or $-.074420$ (single share). So both synthetic vectors are genuine integer multiples of the actual primitive directions. Their sizes force the short split of ShortDirectionsLinear exactly as before: zero-share unrefined caps have powers $.674525,.354580$ and the actual f-unit division by $a_r$ gives $.504525,.220580$; the unequal-share caps are at most $.374325,.054380$ already. Thus this last bad difference line cannot occur in the high complement.

All other affine components give maximum raw $-.372840$ and the same original linear margin $-.0058675$, preserving the original short input bound, common width boxes and summable $b^{-2}g_{\rm left}^{-2}$ scale weights. This pays the exact adaptive shapes (1) including nontrivial phases, in the **same** two-shift comparator. The actual remaining zero-share and unequal-one-share complement has $\lambda_2^{-2}>d(X_b,d)$; it is not paid. No claim about all rank-one main pieces or the whole first box follows.