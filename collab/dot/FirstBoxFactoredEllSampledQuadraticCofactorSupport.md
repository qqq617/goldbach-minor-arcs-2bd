# The true content support widens the nonunit quadratic conductor/cofactor corridor

This is an addendum to 7946b9b1, in the same positive fixed-index Cauchy comparison and with the same exact full-input Gauss-character split. It extends the strict globally quadratic all-level-active signed part to any full smooth \((W,S_0)\) dyad with
\[
                         W S_0^2\ge A^{.084}.
\]
Here \(W\) is the actual complementary primitive conductor scale and \(S_0\) its inducing cofactor scale. The result includes both true unit and nonunit arguments under the exact quadratic component; it is not a transfer to nonquadratic characters or a solution to the whole moving column square.

## 1. Exact physical support at a smaller integer divisor

Fix the three actual level primes \(\mathcal L=t s_1 s_2\) and the original re-pooled \(D_X\)-dyad of 8df79471. Write \(m=r\mathcal L\), r the missing prime. For any actual physical right record \(R=r k'\) the original q divisibility still gives
\[
 B_m=\tilde q\,v v_k k',\qquad \tilde q=qD_X,\qquad
 B_m=r B_{\mathcal L}+u_r \mathcal L,\qquad
 B_{\mathcal L}=\sum_{p\mid\mathcal L}u_p\mathcal L/p .
\]
When the support is restricted by an integer \(a\mid R\) with \(a\ll S_0\) coming from the actual \(a=(g,R)\), \(g\mid s\) in 7946b9b1, one has \(a\mid s\), and \(s\mid Bl\) with \(Bl<\min r_i\) in the retained geometry. Thus \(a\) is an r-unit and an \(\mathcal L\)-unit. In particular \(a\mid R\) forces \(a\mid k'\), and the **original** divisor identity forces \(a\mid B_m\), not merely a modular condition in a chosen spectral frame.

Fix the three true digits at \(\mathcal L\), costing \(O(K^3)\) and no r assumption. Put \(g_a=(a,B_{\mathcal L})\). Then \(g_a\mid u_r\) because \((\mathcal L,a)=1\). Nonempty signed nonzero supports have \(g_a\ll K\) and \(O(K/g_a)\) available \(u_r\)'s even near that endpoint. For each, r lies in the one progression
\[
      (B_\mathcal L/g_a) r\equiv-(u_r/g_a)\mathcal L\pmod{a/g_a}.
\]
The dyadic r-range contains \(O(1+S g_a/a)\) integer representatives, with its true prime and coprimality gates only reducing the positive count. Their product is \(O(K/g_a+SK/a)\ll SK/a\) on this sector (\(a\ll S_0\ll S\)); this includes \(a/g_a=1\) with its whole class. \(B_m\ne0\) at every actual record by its unit reduction at any right prime. Recover all \(\tilde q\) from the divisors of this polynomial-size integer and then each genuine \(D_X\mid\tilde q\) divisor-wise, leaving the actual q caps and divisibility labels in the count. Thus the packed physical output obeys the **pointwise actual support count**
\[
       \#\{R:\ a\mid R,\ R\text{ in the physical pooled support}\}
          \ll_\varepsilon A^\varepsilon S K^4/a .
\]
The count also bounds an enlarged set of a values with \((a,\mathcal L)=1,\ a\ll S_0,\ (a,r)=1\) for the contributing r, whether or not a is explicitly named by g. It does not apply to the synthetic smooth Fricke correction, and is not a uniform sparse statement about some other moving second column.

## 2. Revised positive envelope after the same true w-sign

Use unchanged the full-input Gauss formula in 7946b9b1, including inducing-cofactor overlap. At fixed original same-sign pair, s and g,g′, the primitive quadratic twist has strictly negative numerator as there, and the exact 2-parts, \(\varphi((w,s))\) normalization and both **unrestricted odd residue classes** in the signed GRH w-sum remain unmodified. Nothing is conditioned on a right w-dependent predicate inside that average.

Write \(M_a=\sum_{a\mid R}|\gamma_\mathcal L(R)|\) with the genuine physical support and the s-divisor eligibility unchanged until its positive envelope. In the original s sum the a labels always arise from \(a=(R,g)\), \(g\mid s\), so \(a\mid s\); one may use all the above r-unit a-labels only in bounding this sum positively. The same Cauchy over g,a in 7946b9b1 then gives
\[
 \sum_{s\asymp S_0} A_s^2
   \ll_\varepsilon A^\varepsilon J_*^2 S_0\sum_{a\lesssim S_0} a M_a^2,
 \qquad
       a M_a^2\ll_\varepsilon A^\varepsilon S K^4
                     \|\gamma_\mathcal L\,1_{a\mid R}\|_2^2.
\]
The final a-sum of squared norms is bounded divisor-wise by the actual R's; the key improvement is that the old crude \(a\le S_0\) no longer costs an \(S_0\). Thus the relative square bound after the signed w-average is now
\[
 O_\varepsilon(A^\varepsilon)\min(1,Z^{D_2})\,
                      \frac{J_* K^4}{S^2\sqrt W\,S_0}.
\]
The synthetic-column absolute estimate and the separate mixed Cauchy use exactly the full-stratum estimates of 7946b9b1 at the same \(s,w,\chi,\xi\). In particular no support bound for the genuine physical column is used on the synthetic side or in place of the required physical absolute majorant for the mixed term.

Finally in the original positive fixed-index Cauchy comparison, after triangle on the exact signed geometric sector, the leading physical cost relative to \(C^2(SK)^2\) is bounded by
\[
 O_\varepsilon(A^\varepsilon) \frac{PS}{N^2\sqrt b}
       \frac{J_* K^2}{S W^{1/4}S_0^{1/2}},
 \qquad
   2h-z-\tfrac14\log_A W-\tfrac12\log_A S_0
                  \le .015420-\tfrac14(.084)=-.005580 .
\]
All exact normalizations and the synthetic/mixed smaller bounds are unchanged. Whole smooth dyads in this corridor can replace the overlapping old W-only quadratic-wide estimate; no simultaneous signed mask with the complementary nonquadratic cohort is asserted. Below this joint corridor the previously paid clean quadratic statements persist on their own support, but the nonunit remainder and the nonquadratic core remain open.

[Finite support and corner checker](check_first_box_ell_sampled_quadratic_cofactor_support.py).
