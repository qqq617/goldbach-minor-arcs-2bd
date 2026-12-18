# Joint effective-conductor loss on every true shifted ell frequency

This exact linear reduction uses the original factored ell comparison of 89999ff9, the true frequency-gcd reduction of b32d8c5f, and the unit-local conductor decomposition of 0394d7f9. It does not use the distinct sparse unit-character selector, the high-response selector, or the quadratic shift energy. The auxiliary \(p\) is genuinely composite or prime, \(d\) a true prime, \(j=dp\), \((d,p)=1\), \((A,j)=1\). The signed true tag \(\delta\mid p\), its \(\delta\) shifts \(v=\nu+s j/\delta\), and the actual \(\nu\)-arch are unchanged. On every genuine both-active \(v\), after the exact gcd reduction and the complete multiplicative projection on the resulting **unit** frequency, the full d-principal term and all effective losses \(a m\ge A^{.0054}\) are strictly paid. The residual is d-nonprincipal and has actual p-side character conductor greater than \(p/A^{.0054}\) in this reduced spectral expansion. No conclusion is given on that residual.

## 1. Exact right reduction and retained unit frequency

Keep \(R=rr'\), \(B=b_r r'-b'_{r'}r\ne0\) at the genuine distinct right primes and nonzero supported digits. Set \(a=(v,p)\) and split \(a=a_0a_1\) as in b32d8c5f, \(a_0\) containing the full prime powers of \(p\) which divide \(v\), \(a_1\) the partial powers. Write
\[
              j_0=j/a=d f_0,\qquad f_0=p/a,\qquad w=v/a.
\]
The d-axis is already removed, so \(w\) is a unit modulo \(j_0\). The other both-active gate becomes exactly \(f_{\delta}:=p/\delta\nmid a\), since \(f_\delta\mid p\). On each actual a-sector, it can be held fixed; no exact residue class of w is dropped from the signed expression. The local factor is zero unless \(a_1\mid B\), and otherwise
\[
      S_j(v,-AB\overline R)
      =a_1 c_{a_0}(B)\,
             S_{j_0}\big(w,-A(B/a_1)\overline{a_0R}\big).
\]
This uses only the prime-power stationary last-digit zero and exact unit lift of b32d8c5f.

On the complete group of unit \(w\) modulo \(j_0\), split the right coefficient between the d-principal and d-nonprincipal characters, and between its p-side exact primitive-inducing conductors. Every possibly nonzero p-side conductor is \(f=f_0/m\) for some squarefree unitary \(m\mid f_0\), by the same unit Gauss restriction of 0394d7f9. Crucially \(m\) can share primes with \(a_1\); it cannot share primes with \(a_0\). Put \(q=j_0/m\), and take the full m-coordinate unit mean followed by the primitive-character projection at \(f\) and the d-nonprincipal projection at \(d\). Here \((q,m)=1\). Before the latter two contractive projections, the mean factor and remaining Kloosterman are
\[
 a_1 c_{a_0}(B)\frac{\mu(m)}{\varphi(m)}c_m(B/a_1)\,
 S_q\big(w\bar m,-A(B/a_1)\overline{a_0 m R}\big).
\]
This is exact via CRT and \(m\)-unit averaging. The two active projections commute with the \(w\bar m\bmod q\) scaling and are contractions only on the complete unit norm at \(q\). Splitting \(w\)'s unit array at fixed \(a\) and evaluating it back on the original \(v\)-sample is a linear identity; no sampled contraction is asserted.

## 2. Exact joint lift with possibly nonunit intermediate coefficients

Expand \(c_{a_0}(B)\) by \(t_0\mid a_0,t_0\mid B\) and \(c_m(B/a_1)\) by \(t_1\mid m,t_1\mid B/a_1\). The preexisting restriction \(a_1\mid B\) and the second tag together amount to \(a_1t_1\mid B\). Do not replace this by an lcm when \(t_1\) shares a prime with \(a_1\). At \(x\bmod q\) a unit, put \(Y_0=A\overline{a_0 m x}\bmod q\) and \(c_1=a_1 t_1 q\mid j\). Then
\[
 1_{a_1t_1\mid B}\, e_q(-Y_0(B/a_1)\bar R)
    =\frac1{a_1t_1}
        \sum_{k_1\bmod a_1t_1} e_{c_1}(-(t_1Y_0+qk_1)B\bar R).
\]
Indeed the \(qk_1\) part enforces \(a_1t_1\mid B\), and on that true support the remaining phase is independent of the chosen lift of \(Y_0\). As \(x,k_1\) vary, \(Y_1=t_1Y_0+qk_1\) is a bijection to \(Y_1\bmod c_1\) with \((Y_1,q)=1\), since \(t_1\) is a unit at \(q\). It need **not** be a unit at \(c_1\). For each \(e=(Y_1,c_1)\), exact reduction gives \(e\mid a_1t_1\), \((e,q)=1\), and \(Y_2=Y_1/e\) traverses all units at \(c_1/e\) bijectively. This includes prime powers \(e\) where allowed.

Expand \(1_{t_0\mid B}\) by a full additive projector \(t_0^{-1}\sum_{\kappa\bmod t_0}e_{t_0}(\kappa B\bar R)\); let its primitive denominator be \(t'_0\mid t_0\). Since \(a_0\) is coprime to \(c_1\), the remaining CRT lift of \(Y_2\) and the exact unit numerator \(\kappa_0\bmod t'_0\) is a bijection to the units at
\[
          c=(c_1/e)t'_0=j/b,\qquad
          b=\frac{a_0 m e}{t_1 t'_0}.
\]
The sign on the \(t'_0\) coordinate is negative when writing the combined phase as \(e_c(-Y B\bar R)\): \(Y\equiv t'_0Y_2\pmod{c_1/e}\), \(Y\equiv-(c_1/e)\kappa_0\pmod{t'_0}\). One has \(b\mid a m\) because \(a m/b=a_1 t_1 t'_0/e\) is integral, even when \(m\) shares primes with \(a_1\). The only right exclusion after reducing is \(r\nmid c,\ r\nmid b\), exactly equivalent to \(r\nmid j\). This is a fixed prime deletion at fixed \(b\).

All these operations are on the original weighted distinct right sum. Let \(D_b(c)\) denote the c-unit \(Y\)-square of the two right tables' product minus their true equal-right-prime part, with the fixed exclusion \(r\mid b\) as in b32d8c5f. Jensen over \(a_1t_0t_1\) terms gives the physical squared norm at \(x\bmod q\) at most
\[
            (a_1t_0t_1)^{-1}\sum_{e,\ t'_0\mid t_0}D_b(c).
\]
Here \(e\) ranges over the exact gcd reductions above, and the diagonal removal is performed before Jensen. Formulae remain valid at each fixed pair of common real modes because the two separated smooth right cap families never depend on \(w,a,m,t_0,t_1,e\) or lifted \(Y\), apart from the stated level gate.

## 3. All large joint losses in the signed linear comparison

The true shifted \((\nu,s)\) labels inject into \(v\bmod j\), after negligibly discarding the Schwartz \(\nu\)-tails of 89999ff9. On \(a\mid v\), this gives injection into \(w\bmod j_0\) by dividing representatives, and on exact \(a=(v,p)\) with d-active \(w\) is a unit. For the second square only, complete that unit group at \(j_0\), giving exactly \(\varphi(m)\) copies of each unit class modulo \(q\). After the primitive and d-nonprincipal contractions, extend the positive \(q\)-square to all additive \(q\)-residues and apply Parseval. The original squared scalar, the group multiplicity, and Jensen combine to the factor
\[
   \left(\frac{a_1 t_0 t_1}{\varphi(m)}\right)^2
       \varphi(m)\,q\,(a_1t_0t_1)^{-1}
      =\frac{q a_1t_0t_1}{\varphi(m)}
      \ll_\epsilon A^\epsilon j/m .
\]
This uses \(t_0\le a_0,\ t_1\le m,\ q=j/(a m)\). The complete unit lift is distinct from the exact frequency injection; different \(w\)'s projecting to \(q\) are not erroneously treated as distinct there.

For the first mass at fixed \(a,a_0,m,\delta\), the actual \(p\) is a multiple of \(\operatorname{lcm}(a m,\delta)\) (as \(m\mid p/a\)). Even if \(a_0\) can depend on \(p\), fix it before Cauchy. There are at most \(O(C_* (a m,\delta)/(a m\delta))\) pairs \(d,p\), \(C_*=NS\). As in the true large-gcd argument, the actual \(g\)-packet on \(v=a w\) is periodic mod \(p/a\) with squared mass per shifted interval
\(A^\epsilon LG/a\,(1+Ga/S)\)
by exact reduced-modulus Parseval and at most \(1+G/(p/a)\) repetitions of inverse g-residues. The shortening \(L/a\) still covers \(O(F)\) periods and includes the interval endpoints. Multiply by \(\delta\) shifts. Hence the first square is
\[
           \ll_\epsilon A^\epsilon C_*LG\,
                \frac{(a m,\delta)}{a^2m}(1+Ga/S).
\]
The first norm only enlarges the true gcd selector to \(a\mid v\); the signed local formula was used before any such enlargement. Actual lcm endpoints are covered since every nonempty lcm divides \(p\asymp S\).

Use the true \(P/(j\delta)\asymp1/(L\delta)\), and combine the second square at fixed \(e,t'_0\) with the first square. Put \(\lambda=a m\). Before target normalization, the bound is the sum over these divisor labels of
\[
 \ll_\epsilon A^\epsilon\sqrt{NG/F}\sqrt{C_*}\,
 \frac{\sqrt{(\lambda,\delta)}\sqrt{1+G\lambda/S}}{\delta\lambda}\,
             \left(\sum_{\text{actual }d,p}D_b(j/b)\right)^{1/2}.
\]
We used \(1+Ga/S\le1+G\lambda/S\); all tag signs were only taken absolutely after the exact linear decomposition. At fixed \(b\), regroup \(b\mid\lambda,\ \lambda\ge D_0=A^{.0054}\). Each \(\lambda\) has divisor-many sublabels, and at fixed \(b,c\) all original choices \(a,a_0,m,\delta,t_0,t_1,e,t'_0,d,p\) are divisor multiplicity from \(j=b c\). The first-weight square sum at fixed \(b\) is
\[
 \ll_\epsilon A^\epsilon\left(\frac1{b\max(D_0,b)}+\frac{G}{Sb}\right),
\]
using \(\sum_\delta (\lambda,\delta)/\delta^2\ll_\epsilon A^\epsilon\). The #522 primitive input at \(c\asymp C_*/b\) with fixed \(r\mid b\) deletion gives
\(\sum_c D_b(c)\ll_\epsilon A^\epsilon (SK)^2 C_*^2(b^{-2}+\gamma)\), \(\gamma=SK/N^2\). Therefore the same b-endpoint summation as b32d8c5f gives normalized cost
\[
 \ll_\epsilon A^\epsilon\frac K{\sqrt S}\sqrt{G/F}
       (D_0^{-1/2}+\sqrt{\gamma}(1+\log A)+\sqrt{G/S}+\sqrt{G\gamma}).
\]
Its four exact upper exponent bounds are \(-.0000575,-.0609475,-.1335825,-.047080\). Thus **all** genuine joint large \(\lambda=a m\) modes, including those for which neither \(a\) nor \(m\) individually reaches the threshold, are strictly paid on this independent linear route.

## 4. Full d-principal term, for every actual a

Use the first reduction without projecting any f-coordinate, and average the d-coordinate directly. Its exact mean is \(-c_d(B/a_1)/(d-1)=-c_d(B)/(d-1)\) because \(a_1\) is a unit at d, and is written as \(1/(d-1)-[d/(d-1)]1_{d\mid B}\). At fixed distinct true right primes and digits, \(B\ne0\); hence the two branches each cost at most divisor-many d after the \(1/N\) factor or the divisor condition. Keep \(|a_1c_{a_0}(B)|\le a\). The \(p/a\)-factor in the right Kloosterman has first index a unit and thus costs \(O_\epsilon(A^\epsilon\sqrt{S/a})\), including the convention at modulus 1. At fixed \(a,\delta\), use the genuine \(\operatorname{lcm}(a,\delta)\)-multiple p-count, the \(\delta\) shifts, and cap \(\ll L/a\) per shift after restricting to \(a\mid v\), with \(L/a\gg F\). Multiply by the true prefactor and bound the g-packet absolutely by \(A^\epsilon G\). The ratio against \(N^2S^3\) is at most
\[
 A^\epsilon\,\frac{G K^2\sqrt S}{N^2}
     \sum_{a\ll S}a^{-3/2}\sum_{\delta\le A^{.10}}\frac{(a,\delta)}{\delta}
       \ll_\epsilon A^\epsilon\,\frac{G K^2\sqrt S}{N^2}.
\]
For the last inequality first sum over divisors of \(a\) inside the harmonic \(\delta\)-sum. The exponent is at most \(-.0968025\). This explicitly replaces the d-principal proof limited to unit v; it does not require removing large-a terms beforehand. The linear decomposition can thus remove d-principal first, then the large effective \(\lambda\) within the d-nonprincipal term, as claimed.

[Exact joint lift, shared-prime and normalization checker](check_first_box_ell_joint_conductor.py).
