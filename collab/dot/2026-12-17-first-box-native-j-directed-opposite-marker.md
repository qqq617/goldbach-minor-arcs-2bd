# Native first-box J, \(R=1\): one directed opposite-short Fourier marker

Work only in the [pre-Cauchy unit-at-\(P_0\) \(R=1\) comparison](2026-12-17-first-box-native-j-pre-cauchy-digit.md), after the [real overlaps](2026-12-17-first-box-native-j-unit-gamma-overlaps.md) and the [multiplicative principal projection](2026-12-17-first-box-native-j-unit-gamma-principal.md). The two right slots have true factors \(v=e_1s=P_1v_0\), \(w=e_2t\), with \(s\ne t,\ P_1\ne P_2\), \(e_i=j_iP_i\), and \(v_0=j_1s\). Keep actual \(b=j_0P_0,\ (v w,c b)=1,\ c=ur,\ x_0=A g\overline{d_0}(c)\), the real smooth modes and signed digits as in J. In particular \(P_1,P_2\ne P_0\). For this one directed cut, the marked second side is its Fourier summand with \(P_1\mid y_2\) in the **same** additive \(\gamma\)-table and at the **same** lift representative \(x^{(0)}\equiv0\bmod b\) used for the principal projection. Apply that projection in the unit-at-\(P_0\) \(\gamma\) coordinate with the exact small-part \(\gamma_0\) retained. This is a deletion of a signed mixed term on this particular comparison, not a bound on arbitrary peak-mask intersections. No reflected union is used here.

Use the normalization \(\mathscr D=C_0NS^2\) for \(W/B\), \(C_0=NV_b=NS/B\), \(V_b=S/B\). Throughout \(\ll_*\) permits the same arbitrarily small fixed power and common real-mode losses as in the preceding notes.

## 1. Exact gamma-table transform

For one right label w, let \(X=x_0\bar b\bmod c\) and \(a_0=\gamma w\bmod b\). Put \(a=a_0+b h\) on the original actual smooth signed hat. Poisson in h, with any fixed consistent representative of \(x_0\bar w(c)\), gives
\[
 F_w^\gamma(c,x_0,b)
   =\sum_{a\equiv\gamma w\bmod b}\psi_w(a/H)e_c(aX\bar w)
   =\frac Hb\sum_{\substack{y\in\mathbb Z\\w y\equiv x_0(c)}}
       \widehat\psi_w\!\left(-\frac{Hy}{bc}\right)
       e_b(-\gamma w y\bar c).
\]
Indeed the progression shift contributes \(e(-a_0y/(bc))\); after multiplying the \(a_0\) phase the quotient \((bX\bar w-y)/c\) reduces to \(-y\bar c\bmod b\). Here inverses in each term are at its indicated modulus. The true \(P_0\)-unit class already excludes zero \(a\). In the Fourier table a \(y\) cannot be zero, since \(x_0\) is a c-unit.

Now restrict \(y=P_1z\) in this table. Since \(P_1\) is a unit at \(bc\), the displayed formula is **exactly \(1/P_1\)** of the same \(\gamma\)-table with \(w'=P_1w,\ H'=HP_1\), same smooth cap as a function of normalized digit, right weight of the original \(w\), and actual congruence \(a'\equiv\gamma w'\bmod b\). The identity preserves the true \(P_0\)-unit test on \(a'\) and all small-part \(\gamma_0\); it does not impose that \(\gamma\) be a unit at the small part. All nonzero original weights are kept; real mode tails may be made arbitrarily small in both charts, since the transform uses the full actual smooth hat, not a hard-dual approximation.

For the mixed lifted product, \(v=P_1v_0\) and \(w'=P_1w\). Summing the full allowed \(\gamma\) classes in the unprojected pairing gives exactly
\[
 b\mid a_1w-a'_2v_0,\qquad
 e_c\!\left(\frac{a_1w-a'_2v_0}{b}\,(x_0\overline{P_1})\,
                                \overline{v_0w}\right),
\]
with weight \(b/B\) in \(W/B\), and the separate factor \(1/P_1\). The digit gates \(P_0\nmid a_i\) remain inside the bounded record weight. In particular this step can keep both exact inequalities \(s\ne t,\ P_1\ne P_2\) as raw right-label restrictions.

## 2. Unequal rectangular I(7) before the multiplicative-principal subtraction

For clarity, the general unequal input used here is: denominator lengths \(V_1,V_2\), digit lengths \(H_1,H_2\le V_1,V_2\), with comparable \(H_i/V_i\), and actual lift length B. Fix all common modes and outer labels of the coefficient table, not the left sample. In the product coefficient any exact original right-label/divisibility gate and arbitrary bounded record weights may be retained. Define as in [peer I §§3–5](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c411030b2e8a706735ab48b469fc799908d690cc/collab/dot/2026-12-16-first-box-handoff.md#L4898-L4965)
\[
 \alpha=(v_1,a_1),\ \beta=(v_2,a_2),\
 v_1/\alpha=R s_1,\ v_2/\beta=R t_1,\ (s_1,t_1)=1,\quad
 i=a_1/\alpha,\ j=a_2/\beta.
\]
Then \(s_1\asymp V_1/(\alpha R)\), \(t_1\asymp V_2/(\beta R)\), and for \(\Delta=i t_1-j s_1\ne0\),
\[
 b\mid\Delta,\quad d_*=(R,\Delta/b),\
 k=\Delta/(b d_*),\quad Q=(R/d_*)s_1t_1,\quad (k,Q)=1.
\]
The c-unit gate is exactly \((c,Q)=1\) with the further \((c,\alpha\beta d_*)=1\) on the fixed outer profile. The further gate is dropped only in its own nonnegative norm after common tables have been formed.

At fixed \((R/d_*,s_1,t_1,d_*,k)\), the records are determined by lattice points \((i,b)\) with \(i t_1\equiv b d_* k\bmod s_1\), covolume \(s_1\); the rectangle has sides \(\ll H_1/\alpha,B\), and \(j=(i t_1-b d_* k)/s_1\) satisfies its original \(H_2/\beta\) cap. In a fibre with two independent directions the record count is \(\ll B H_1R/V_1\), by the scaled shortest-vector/parallel-lines argument of I(7) in that rectangle. Across \((d_*,k)\) for the fixed right triple, the number of first records is \(\ll_*H_1H_2/(\alpha\beta)\) because \((i,j)\) fixes the nonzero \(\Delta\), and \(b,d_*\) are its divisors. Thus two-direction collisions cost their product. For collinear pairs, write \(b_i=b_*m_i\) with \(b_*=(b_1,b_2)\). Then \(i_i=m_i I,\ j_i=m_i J\), with \(I t_1-J s_1=b_*d_*k\ne0\). At size \(b_*\asymp T\), \((I,J)\) have lengths \(H_1T/(\alpha B),H_2T/(\beta B)\); the \(O((B/T)^2)\) possible \((m_1,m_2)\) cancel these reductions, while \(b_*,d_*\) are divisors of the nonzero integer. The cost is \(\ll_*H_1H_2/(\alpha\beta)\).

At fixed \(R\asymp\mathcal R,d_*\asymp D\), the number of triples \((R/d_*,s_1,t_1)\) is \(\ll_* V_1 V_2/(\alpha\beta\mathcal R D)\), with the same summed divisor and factorial weights justified in I(7). The absolute-value coefficient-pair bound thus yields the \(D\)-weighted collision energy
\[
 \ll_* \frac{V_1 V_2 H_1 H_2}{\alpha^2\beta^2}
             \left(\mathcal R^{-1}+\frac{B H_1}{V_1}\right).
\]
It is valid **also if \(BH_1/V_1>1\)**; the second term was not omitted. Positivity here is only the squared norm of coefficients, expanded and bounded by record-pair counts; no cancellation across b is assumed. On the zero rational difference, for fixed b there are \(\ll_* V_2H_1\) tuples: with \(D'=(v_1,v_2)\), the equal digits have \(O(H_1D'/V_1)\) nonzero common multiples and there are \(O(V_1V_2/(D')^2)\) denominators.

Use pre-character [#578 §1](../codex/578-rational-differences-in-primitive-characters.md) with \(Q\ll V_1V_2,\ |k|/Q\ll H_1/(B V_1)\). Sum the \(d_*\)-dyadic positive norms and \(\alpha,\beta\) harmonically as in I. For fixed \(P_1\asymp R_1\) in the directed marker put
\[
 V_1=S/R_1,\quad V_2=S,\quad H_1=H,\quad H_2=H R_1 .
\]
The nonzero table has squared norm
\[
 \ll_* \big(C_0^2+V_1 S^2 H/B\big)\, V_1 S H(H R_1)
\]
because \(BH/V_1\ll1\) here. After the \(1/P_1\) factor its energy factor in the norm is \(V_1 H\). The left map \(x_0\mapsto x_0\bar P_1\) is injective at fixed \(P_1\) and c, with at most \(C_0N\) total true positions; multiplication by this unit does not need \(P_1\nmid g\). Use Cauchy there, then sum the \(O_*(R_1)\) possible \(P_1\)'s and dyads. Since \(R_1 V_1=S\), the relative nonzero estimate is
\[
 \frac H S\sqrt{\frac{C_0^2+V_1S^2H/B}{C_0 N}}\ll_* A^{-.0121375}.
\]
The same \(1/P_1\) and \(P_1\)-sum applied to zero differences, followed by summing b, gives \(BH/S\ll_*A^{-.11495}\). No arbitrary mask on a prior signed bound was used.

## 3. Principal intersection and the actual distinct-long restriction

Let \(\mathcal P\) be the principal projection at \(P_0\) from the earlier note, at the specified lift and each true \(\gamma_0\). The nonprincipal marker is the unprojected marker minus its principal pairing, by orthogonality. First allow all \(s,t\), but keep \(P_2\ne P_1\) as a true exclusion from the second table at fixed \(P_1\). Cauchy in the principal cross uses two positive grouped norms: the first table grouped by its actual \(P_1\), and the transformed second table with the factor \(1/P_1\) at each group. The first is bounded by contraction from the whole same-short grouped unit-\(\gamma\) norm (include its same-long intersection), with relative exponent at most \(-.0273575\).

For the second grouped norm redo the [principal calculation](2026-12-17-first-box-native-j-unit-gamma-principal.md) with original right \(w=e_2t\), digit length \(HP_1\), factor \(1/P_1\), and sample \(x=x_0/(bP_1)\). The tail congruence now has \(a'\equiv\gamma_0 P_1 e_2 t\bmod j_0\), so after fixing the original unit e2 residue the extra fixed \(P_1\) is just part of the common t twist. The \(P_2=P_1\) exclusion removes at most one prime on each e2-tail, harmless in the uniform GRH prime sum. Both \(P_2=P_0\) and \(P_0\mid a'\) are still the two genuine mask corrections. The earlier sample multiplicity is unchanged for each fixed \(P_1,j_0\): multiply \(x\) by the known unit \(P_1\) to recover \(x_0/b\bmod c\), including the divisor-many case \(P_0\mid g\) already proved by recovering \(d_0\) and then a divisor of \(u-d_0\). The still-valid inequality \(HP_1<\min(u,r)\) has exponent margin .012315 and handles the c-principal average. The positive second norm is summed over \(P_1\) with \(1/P_1^2\); since the earlier bound scales linearly in the digit length, this cancels the new \(P_1\) and the number of such primes on a dyad. In the mean-at-c bound it instead leaves a harmless extra \(R_1\) after summation.

The increased core capacity is \(C_0^2+V_b^3 HP_1\), giving at most \(\tfrac12(3\log_A V_b+\log_A(HP_1)-2\log_A C_0)_+\) extra in the previous relative bound. The exact frame maxima, including the original \(J_*^5\) cost of the actual small-tail GRH modes, are: second principal core \(-.0003475\); fixed \(P_2=P_0\) correction \(-.0654675\); \(P_0\mid a'\) and its intersection \(-.0819475,-.0042775\) for the two capacities. The c-principal bound stays \(<-.682\). The half-sum of the first and second relative exponents gives a strict bound for the cross. No projection bound on the signed \(s\ne t\) subset follows just from this Cauchy inequality.

To get the actual \(s\ne t\) principal pairing, subtract its **same-long intersection** explicitly. Fix the true \(c,x_0,b,\gamma_0,s\), and at each \(P_1\) put \(X_*=x_0/(b s P_1)\bmod c\). The first partial sum in the principal cross has denominators \(j_1\), length H; the transformed second has denominators \(e_2\), length \(HP_1\). On each side retain \(a_i\equiv\gamma_0\) times its actual full denominator modulo \(j_0\), and impose \(P_0\nmid a_i\) by a \(j_0\)-progression minus its unique refinement modulo \(b=j_0P_0\) with \(P_0\mid a_i\). Poisson on the first progression of step \(L\in\{j_0,b\}\) gives \(|y|\ll c L A^\epsilon/H\), \(j_1 y\equiv L X_*(c)\); on the second step \(L'\) gives \(|y'|\ll c L' A^\epsilon/(H P_1)\), \(e_2 y'\equiv L' X_*(c)\). All steps are c-units, tails uniformly arbitrary-small under the actual smooth modes, exactly as for the preceding same-long proof. In these ranges \(j_1 y\) and \(e_2 y'\) are the centered nonzero integers, and
\[
     P_1 j_1 y=\operatorname{center}\!\left(\frac{L x_0}{b s}\bmod c\right)
             \ne0
\]
as an integer, since \(|P_1j_1 y|\ll c B^2 A^\epsilon/H<c/2\). This gives divisor-many \(P_1,j_1\) at each fixed true \(c,x_0,b,s,L\); then \(e_2\) is a divisor of the second centered nonzero representative. Each surviving product has amplitude \(\ll_* H^2/(L L')\) after the \(1/P_1\) prefactor. Summing the true \(\gamma_0\)'s and b with weight \(b/(B(P_0-1))\) therefore costs \(\ll_*H^2\) at fixed \(c,x_0,s\). Its relative weight \(V_b H^2/S^2=H^2/(B S)\) has exponent at most \(-.054715\). This is the required same-long subtraction within the actual principal cross, not projection contraction on a signed subgroup.

Consequently the directed marker \(P_1\mid y_2\) is paid on the actual both-distinct, nonprincipal-at-\(P_0\) term in this \(R=1\) comparison, under Dirichlet GRH for the principal-intersection step. The reflected marker, double intersection and all unmarked signs are not part of this single-marker assertion.

[Finite phases, CRT progression, integer-support and exact frame checks](check_first_box_native_j_directed_opposite_marker.py). No analytic estimate is formalized.
