# Physical pooled-prime critical variance on the still-signed active core

**Scope.** The exact continued integral primitive short-clock coordinates of the [published pivot], **restricted to the literal primitive interior described below**: genuine \(p_2,r=p_4\) hits, both p,q centered, nonzero b and shifted b, nonzero \(U_d\), and \((pq,U_d)=1\) on the corresponding centered rows. All original weight and other retained cuts are left inside \(C\); the comparison is before any signed Fourier or spectral selector. No bound on the complement of this interior or new removal of physical gates is asserted. The result is an independent **critical, not power-saving** positive comparison. It identifies a particular signed centered discrepancy needed to improve it. No stage of the full Goldbach problem or genuine Γ trace is claimed solved.

## 1. Positivity and the actual weights

At a fixed signed \((v,z)\), with \((v,z)=1\), fix the actual common p,q colors first. In each d row \(d=a g'\ne0\), put \(U_d=v-dz\), \(b_0=\sigma A\,\bar z\bmod |v|\), and write the two true clock carriers \(b_i\equiv b_0\bmod |v|\), \(i=1,2\). Its tested companion carrier is
\[
                  n_d(b_i)=(U_d b_i+\sigma A d)/v .
\]
Both are exact physical integers. The original real weight is evaluated at \(u_i=(\sigma A-b_i z)/v\) and \(s=(b_1-b_2)/v\), with the true b,b' dyads and original smooth joint constraints. No assumption of two independent smooth carrier caps is used in this critical estimate. For any two supported lifts of the same residue at fixed v,z one has
\[
      b_i^*-b_i=v t_i,\qquad t_i=(u_i-u_i^*)/z,\qquad |t_i|\ll_*J.
\]
This last bound uses the actual \(\ll_*BJ\) two physical u caps and \(|z|\asymp_*B\), even if v is at its lower trim. Similarly there are only \(O_*(J)\) actual lifts before further AP tests.

Let \(C_{v,z}(d,p,q;b_1,b_2)\) be the **exact joint coefficient** after summing the true \(p_2\mid b_1,\ r\mid b_2\) labels with their original weights, real caps, and any retained unit tests. The coefficients may still depend jointly on both b's and all displayed labels; no smoothness of the prime-divisor part is asserted. Each \(b_i\) is nonzero, so the true prime choices in each color are divisor-level, and \(C=O_*(1)\). Taking fixed disjoint color pools costs only the known bounded random-color expectation, and preserves the exact common p,q choices. This representation retains the actual selected prime divisor values in C; it does not introduce a divisor average.

With \(\Pi_p(x)=1_{p\mid x}-1/p\), write
\[
 L_{p,q}(v,z)=\sum_d\sum_{b_1,b_2}
 C_{v,z}(d,p,q;b_1,b_2)\Pi_p(n_d(b_1))\Pi_q(n_d(b_2)).
\]
The **same unselected p,q** persist across the two copies after Cauchy; the \(p_2,r\) labels in C are *not* required to match across copies. Indeed
\[
 \left|\sum_{v,z,p,q} L_{p,q}(v,z)\right|^2
   \ll_* NB D^2\,\mathscr V,\qquad
 \mathscr V=\sum_{v,z,p,q}|L_{p,q}(v,z)|^2.                    \tag{1}
\]
The outer factor uses exactly the true v,z windows and p,q dyads. In particular this is not Cauchy in a common four-prime tuple. All allowed b signs and d signs remain. The claim below is \(\mathscr V\ll_*NB G^2J^4/D^2\), hence critical linear \(AGJ=NB GJ^2\).

## 2. Physical exact carrier and the critical count

Expand (1) with \(d,d'\), \(b_i^*=b_i+v t_i\). The new variable \(U_{d'}=v-d'z\) has the same primitive-unit schedule. At the first clock the exact integer identity is
\[
 U_d n_{d'}(b_1^*)-U_{d'}n_d(b_1)
       = U_d U_{d'} t_1+\sigma A(d'-d)=:\mathcal C_{t_1}.
                                                               \tag{2}
\]
For the second clock use the same formula with \(t_2\). It follows just by the two simultaneous v identities; in particular both \(\sigma\) and \(d'-d\) signs are literal. On a p both-hit term p divides \(\mathcal C_{t_1}\). Conversely for p-unit \(U_d,U_{d'}\), this is exactly the condition that the two b-lift root classes for the first clock agree. The q statement is identical.

First take \(d\ne d'\) and nonzero carrier in each applicable both-hit term. For each fixed \(t_1\) in its true J interval and left row, recover p as a prime divisor of the nonzero \(\mathcal C_{t_1}\) before selecting \(b_1\). The integer is of polynomial height (it is \(O_*(N^2J+A F)\)), so this has divisor-size multiplicity. The remaining p hit forces one actual lifted residue, since \(n_d(b_0+v i)\) has slope \(U_d\), a true p-unit. The number of eligible \(b_1\)'s is \(O_*(1+J/D)=O_*(J/D)\). Recover the true \(p_2,p_2^*\) marks independently from the resulting genuine nonzero \(b_1,b_1^*\); there are divisor-many, not two independent prime dyads. The total first-clock count is \(O_*(J^2/D)\).

The mixed and harmonic pieces have the **same** critical bound without using (2). With one p hit, take its own slope \(U_d\) or \(U_{d'}\) on the actual b lift and its \(O(J/D)\) positions; the other slot's literal \(1/p\) compensates the p count. With neither hit, \(O(D)\) p choices and \(1/p^2\) multiply the \(O(J^2)\) true b,t list, again giving \(O_*(J^2/D)\). The literal signs are positive for the both-hit and double-harmonic pieces and negative for either single harmonic; they have not been used for this upper bound. Apply the same count to the second clock at common q. Discarding the remaining coupled real caps after taking absolute values can only enlarge these counts. Thus this part of \(\mathscr V\) has the stated \(NB G^2J^4/D^2\) bound.

Handle the exact zero carrier separately, without bounding its whole left row by four free lift widths. If \(d\ne d'\) and a both-hit \(\mathcal C_t=0\), then \(t\ne0\) and both nonzero \(U_d,U_{d'}\) divide \(\sigma A(d'-d)\). At each fixed d,d' there are only divisor-many such signed pairs, and each fixes the single possible left pair by \(z=(U_d-U_{d'})/(d'-d)\) and \(v=U_d+d z\). Only actual integer rows and the primitive support count. At that row the actual zero t is **unique**, since \(U_dU_{d'}\ne0\). Therefore the selected clock has at most J freely lifted b's (its second lift is fixed by t), and the other clock at most \(J^2\); even allowing \(D^2\) p,q choices gives \(O_*(G^2D^2J^3)\) for this entire variance part. Its relative size is \(D^4/(NBJ)=D^4/A\), strictly negative in exponent. The intersection of first and second zero cases has only two free b lifts; bounding the union this way does not require subtracting an uncontrolled intersection. Any mixed piece can simply use its preceding nonzero-independent count, or the same cheaper fixed-t bound if it is included in the named union.

When \(d=d'\), a nonzero t in a both-hit piece forces p to divide t by (2) and the actual U-unit. Each p then has \(O(J/D)\) nonzero t and \(O(J/D)\) b lifts. Summing p gives \(O(J^2/D)\). At t=0 the two b's coincide: since \(J\gg D\), summing p after one root gives \(O(J)\le O(J^2/D)\). This is exact even for differently weighted copies of the prime-divisor slot. The mixed and double harmonics are counted as before. Thus the whole diagonal is \(O_*(NB G J^4/D^2)\), already a genuine strict \(1/G\) variance part. Combining all cases proves the critical statement of §1. No sign saving is deduced from it.

## 3. The precise centered discrepancy that remains

In integer lift coordinate \(b=b_0+v i\), let \(\alpha_{p,d}\) be the true root class of \(n_d(b)\) modulo p. The exact first-clock kernel in the offdiagonal variance is
\[
 \begin{split}
 K_p(i,t;d,d')={}&1_{p\mid\mathcal C_t}\,1_{i=\alpha_{p,d}\,(\mathrm{mod}\ p)}
 -\frac{1_{i=\alpha_{p,d}\,(\mathrm{mod}\ p)}
          +1_{i=\alpha_{p,d'}-t\,(\mathrm{mod}\ p)}}p+\frac1{p^2}.
 \end{split}                                                   \tag{3}
\]
The q factor is identical on the second lift and its own true t. Its complete i mean, with t fixed, is exactly
\((1_{p\mid\mathcal C_t}-1/p)/p\); this in turn has zero complete t mean since \(U_dU_{d'}\) is a p-unit on the respective two genuine slots. Those two formal means by themselves give **no bound** with the arithmetic coefficient. The true signed comparison needs a strict saving over \(NB G^2 J^4/D^2\) for the offdiagonal sum of
\[
 C_{v,z}(d,p,q;b_1,b_2)\,
 \overline{C_{v,z}(d',p,q;b_1+v t_1,b_2+v t_2)}
       K_p(i_1,t_1;d,d')K_q(i_2,t_2;d,d').
\]
In particular the two p₂ prime factors from the two first-clock points are independent true prime **divisors of the resulting b values** in C; a smooth mean on the returned b progression cannot replace this divisor-pair covariance. This is the exact centered target, and only its critical absolute bound has been proved here. It is not a spectral estimate at any other level.

[published pivot]: first-box-short-clock-pivot-uniform-mode.md

[Finite integer, center, and zero-carrier checker](check_first_box_short_clock_physical_pooled_prime_critical.js). The checker tests the exact identities, not the retained signed estimate.
