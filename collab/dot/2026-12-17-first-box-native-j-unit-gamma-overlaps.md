# Native first-box J, \(R=1\): the two real overlaps in the unit-at-\(P_0\) lift

This is a continuation of [the pre-Cauchy digit deletion](2026-12-17-first-box-native-j-pre-cauchy-digit.md), **not** of the independent \(R=P_0\) reciprocal ridge. Work in the same original first-box profile and common real modes, with both signs of the original digits, the same exact arithmetic gates, and \(b=j_0P_0\) up to log-size profile factors. After removing \(P_0\mid a\) at the original linear stage, the exterior Cauchy and the true complete b-lift may be used with \(P_0\nmid\gamma\), where \(\gamma=a\bar v\bmod b\). The two first-side factors are \(v=e_1s,w=e_2t\) with \(e_i=j_iP_i\asymp B\) and \(s,t\asymp V_b=S/B\) the true long primes. The harmless profile can shorten \(j_i\) but cannot remove \(P_i\) or the long prime. The exact \(v,w\) unit gates modulo \(cb\) are retained, in particular \(P_i\ne P_0\). Small-part nonunits of \(\gamma\) are **not** deleted.

Use \(\mathscr D=C_0NS^2\) for \(W/B\), where \(W\) is J's positive complete-lift norm. After expanding that norm and summing lifts, a pair has coefficient \(b/B\) times the common digit product and the lock
\[
 b\mid a_1w-a_2v,\quad P_0\nmid a_1a_2,\quad
 e_c\!\left(\frac{a_1w-a_2v}{b}\,x_0\overline{vw}\right).
\]
This formula includes the linear digit removal exactly: after the lock, the two p-adic unit tests at \(P_0\) agree. The following signed pieces form a **disjoint** deletion: first all \(s=t\), then \(s\ne t\) with \(P_1=P_2\). No mask or closure is claimed on \(s\ne t,\ P_1\ne P_2\).

## 1. Same true long prime: two Poissons and a small integer representative

Fix the true outer \(c,x_0,b\), a unit long prime \(s=t\), and a true pair of short labels \(e_1,e_2\). Put
\[
 X=x_0\bar s\bmod c,\quad g_0=(e_1,e_2),\quad
 e_i=g_0q_i,\quad Q=g_0q_1q_2,\quad (q_1,q_2)=1.
\]
Since \((b,e_1e_2s)=1\), both \(s\) and \(g_0\) cancel from the lift lock. Equivalently,
\[
 a_1q_2-a_2q_1=b k,\qquad
 e_c\!\left(\frac{a_1w-a_2v}{b}\,x_0\overline{vw}\right)
   =e_c(kX\bar Q).
\]
Fix k, including zero. The first digit is in one class \(a_1=a_0\bmod q_1\), \(q_2a_0\equiv b k\bmod q_1\), and \(a_2=(q_2a_1-b k)/q_1\). As \(P_0\mid b\) and \(q_1q_2\) is a unit modulo \(P_0\), \(P_0\nmid a_1\) iff \(P_0\nmid a_2\). Impose this by full \(a_0\bmod q_1\) progression minus the unique refinement of that class with \(a_1\equiv0\bmod P_0\), a progression modulo \(q_1P_0\). This is an exact difference; \(a_i=0\) cancels without assigning it an original digit coefficient.

Here use the **actual smooth digit modes** in [peer I's Poisson/real-mode preparation and J's same common table](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c411030b2e8a706735ab48b469fc799908d690cc/collab/dot/2026-12-16-first-box-handoff.md#L4872-L4886), not an arbitrary sequence of bounded digit coefficients. In one common mode write the two signed hats as functions of \(a_i/H\), possibly with the original position-independent right parameter \(v/S,w/S\), with uniform normalized derivative bounds and compact support or arbitrarily decaying tails. The earlier nonzero cut is restored to this actual smooth hat only inside the difference of progressions above; the only new digit mask is \(P_0\nmid a_i\). Fees from summing the common real modes are as in J. At fixed \(e_1,e_2,b\), if \(z=a_1/H\) and \(\xi=k/(H/g_0)\), the second normalized argument is
\[
 a_2/H=(q_2/q_1)z-(b/(q_1g_0))\xi.
\]
Both ratios are in fixed scale ranges (allowing the original log-size profiles); the same derivative and Schwartz estimates are uniform in these labels. The local weights \((v,Acb)=1\), dyadic right tags and actual short product comparisons do not act on \(z,\xi\).

Poisson in the two progressions leaves their zero dual frequencies
\[
 (1-1/P_0)\frac{H}{q_1}\Phi\!\left(\frac{k}{H/g_0}\right),\qquad
 \Phi(\xi)=\int \psi_1(z)\overline{\psi_2((q_2/q_1)z-(b/(q_1g_0))\xi)}\,dz.
\]
The two hats may have the different original common modes. Nonzero duals are \(O_M(A^{-M})\) after all polynomially many labels, because \(H/(q_1P_0)\gg_* H/B^2\) has a fixed positive exponent; one chooses enough derivatives after fixing the common-mode budget. The k-hat has the uniform Schwartz Fourier tail following from the same displayed ratios. The second Poisson, in k summed over all integers, has front size
\[
 (H/q_1)(H/g_0)\asymp_* H^2/B,
\]
and can be truncated with arbitrarily small total error to integers \(y\) satisfying
\[
 Q y\equiv X\bmod c,\qquad |y|\lesssim_* c\,g_0 A^\epsilon/H.
\]
The physical equality is stronger: \(|Qy|\ll c B^2 A^\epsilon/H<c/2\), and hence \(Qy=X_{\rm cen}\) for the centered integer representative. Because \(X\) is a unit, \(X_{\rm cen}\ne0\); \(Q\) is a positive divisor of its absolute value. For each fixed c and true \(X\) there are divisor-many Q and divisor-many ordered \((e_1,e_2)\) for each Q, since \(Q=\operatorname{lcm}(e_1,e_2)\) and both divide Q. The proof used the true reduced Q and never divides a zero integer. The remaining k-Poisson amplitudes are therefore \(\ll_*H^2/B\) in total at fixed \(c,x_0,b,s\). This pays the full same-long-prime piece, with zero k included, at relative
\[
 \frac{B\,V_b(H^2/B)}{S^2}=\frac{H^2}{B S}.
\]

## 2. Shared true short prime, only on \(s\ne t\): I(7) and the pre-character moment

Fix the common true prime \(P_1=P_2\) in a dyad of size \(R_1\). Set \(v=P_1v_0,w=P_1w_0\), \(V=S/R_1\) for the remaining lengths, and \(X=x_0\overline{P_1}\bmod c\); the true \((c,X)\) sample stays injective at fixed \(P_1\), since \(P_1\) is a unit at c and x0 can be recovered. The small tails \(j_1,j_2\) may differ. No smooth Poisson at the digits is used in this part. The original \((v,w,b)=1\) gates imply \((P_1,b)=1\) and hence exclude the actual coincidence \(P_1=P_0\). Thus
\[
 b\mid a_1w_0-a_2v_0,\qquad
 e_c\!\left(\frac{a_1w-a_2v}{b}\,x_0\overline{vw}\right)
   =e_c\!\left(\frac{a_1 w_0-a_2 v_0}{b}\,X\overline{v_0 w_0}\right).
\]
This part uses the **distinct general coefficient collision argument I(7)** in [peer I §§3–5](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/c411030b2e8a706735ab48b469fc799908d690cc/collab/dot/2026-12-16-first-box-handoff.md#L4898-L4965), not the preceding small representative proof. The right coefficient at this fixed \(P_1\) is common as needed by I after the original Fourier modes and before varying left \(c,X\). It contains \(P_0(b)\nmid a_1a_2\), \(s\ne t\), \(v_0,w_0\) admissibility, b divisor gates, and the bounded \(b/B\). The exact point where these variable gates are harmless is the **first expansion/bound of each coefficient norm** in I(7): at each fixed reduced \((d_0,Q,k)\), the squared absolute value of the sum of bounded records is bounded by the count of ordered pairs of admissible records (times their uniform small-power bounds). One may then count all larger unrestricted record pairs. Both the rank-two occupancy argument and the rank-one common-b-divisor argument are counts in that larger set; they require no cancellation or product factorization of record weights across b and do not replace a left-dependent table. The projective moment is applied to the true resulting coefficient array, not to arbitrary submasks of a prior signed estimate.

In detail put \(\alpha=(v_0,a_1)\), \(\beta=(w_0,a_2)\); after reducing these pairs write their denominators as \(R s_1,R t_1\), \((s_1,t_1)=1\). For nonzero \(\Delta=(a_1/\alpha)t_1-(a_2/\beta)s_1\), use \(d_0=(R,\Delta/b)\), \(Q=(R/d_0)s_1t_1,\ k=\Delta/(bd_0)\). The common factors \((c,\alpha\beta d_0)=1\) can be removed only in the corresponding nonnegative squared bound for the fixed right profile; \((c,Q)=1\) stays in the additive table. The extra \((c,P_1)=1\) has the same status (and is automatic on true levels). I(7) with \(BH/V\ll1\) and the **pre-character** [#578 §1](../codex/578-rational-differences-in-primitive-characters.md) therefore give
\[
 \sum_{c\asymp C_0}\sum_{X\bmod c}^{*}|L_{P_1,c}(X)|^2
      \ll_* (C_0^2+V^3 H/B)\,V^2 H^2 .
\]
As in I, Cauchy in the \(d_0\)-dyad uses the factor already in I(7), and \(\alpha,\beta\) combine harmonically. There is no additional factor for e1/e2 tails and no application of a multiplicative-character-only inequality to an additive table.

For a zero rational difference at fixed \(P_1,b\), the number of tuples is \(\ll_* V H\): with \(D=(v_0,w_0)\), the nonzero equal digits are common multiples of \(v_0/D,w_0/D\); the count at fixed D is \(O(VH/D)\), summed harmonically. This also remains valid on the imposed distinct-long subset.

Use Cauchy on the at most \(\ll_* C_0 N\) actual \((c,X)\) points. The frame gives \(V^3H/B\ll C_0^2\). Summing the at most \(O_*(R_1)\) choices of \(P_1\) on this dyad, \(R_1V=S\), then summing dyads, bounds the relative nonzero piece by \((H/S)\sqrt{C_0/N}\) and the relative zero piece by \(B H/S\). This proves the shared-short piece with no transfer from the \(R=P_0\) ridge.

## 3. Exact extrema and scope

In the same 64-corner frame as [the pre-Cauchy digit cut](2026-12-17-first-box-native-j-pre-cauchy-digit.md), the two relative shared-short exponents are at most
\[
 (H/S)\sqrt{C_0/N}:\ -.0273575,\qquad BH/S:\ -.11495.
\]
The two compatibility exponents are \(BH/V:\ -.05245\) and \(V^3H/(B C_0^2):\ -.08922\), including the largest true short tail. For the same-long piece, \(H^2/(B S)\) has exponent at most \(-.054715\), and the common Poisson gap \(B^2/H\) is at most \(-.05974\). These are relative \(W/B\) bounds, not the same exponents for the linear original error. The true joint remainder has both \(s\ne t\) and \(P_1\ne P_2\), with the original signed caps and \(\gamma\) unit at \(P_0\); it is not paid.

[Finite arithmetic and frame checker](check_first_box_native_j_unit_gamma_overlaps.py) verifies both lift charts, gcd profiles, the second Poisson integer support geometry and 64 exact rational corners. The analytic estimates are not formalized.
