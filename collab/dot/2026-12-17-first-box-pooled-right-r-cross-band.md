# First box: exact r-contrast residue bands in the pooled four-right covariance

Work in the actual full signed, different-\(j\), four-distinct-right term of [68e915da](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/68e915da), with its homogeneous reference \(W_*=N^2S^5 F^2\), \(F=N/P\). Nothing here is a claim about the original single-pair \(\eta,\mu\) masks. This comparison uses the original nonzero digits, with no high-pass change and no all-\(a\) extension. It removes an actual Fourier contrast between the two groups.

## 1. Exact shift and four-color selector

Write the outer tuple as \(\omega=(h,d',\ell,r,j,k)\), \(j\ne k,\ h\ne0\), \(d=d'-h\ell\), \(u_1=d'+j\ell,u_2=d'+k\ell\), \(c_i=r u_i\). All true primality, support and unit gates are those of 68e915da. For \(i=1,2\) with \(v_i=j,k\), the two physical raw residues are
\[
 x_i^+=A(v_i+h)\bar d,\qquad x_i^-=Av_i\bar d'\pmod{c_i}.
\]
They reduce to \(-A/\ell\pmod{u_i}\) and differ by \(u_i A h/(d d')\pmod{c_i}\), which is nonzero since \(h,A,d,d'\) are units at \(r\). For each group define its rational pair contrast \(m_i=a_i/p_i-b_i/q_i\); its reduction mod \(r\) is used below. For any choice \(\tau_\omega\in\mathbb F_r\), independent of the four right labels and digits, use
\[
 1_{m_1-m_2=\tau_\omega\ (r)}
 =\frac1r\sum_{z\bmod r}e_r\big(z(m_1-m_2-\tau_\omega)\big).
\]
Under this identity add \(u_i z\) to both raw residues of group \(i\). Indeed \(e_{c_i}(a u_i z/p)=e_r(za/p)\), and both conjugations have exactly the indicated signs.

To enforce four genuine distinct right primes, color every right prime independently and uniformly by one of four assigned colors; multiply the expectation of the specified ordered assignment by \(4^4\). A repeated prime has probability zero and a distinct four-tuple probability \(4^{-4}\). For each fixed coloring the two translated group products factor exactly into their two original prime tables on the real levels, with the same nonzero digit hats as 68e915da. The original bounded outer weights are independent of these color choices. Cauchy over \((\omega,z)\) therefore bounds the chosen-residue signed sum by \((E_1 E_2)^{1/2}\), where each \(E_i\) is the corresponding sum of squared two-table products with measure \(1/r\) in \(z\). We may preserve an outer shell separately before this step. All applications of [516 (1)](https://github.com/qqq617/goldbach-minor-arcs-2bd/blob/5cde371d12f8a39f4681a1241292b40035bdb077/collab/codex/516-simultaneous-multiples-in-the-fourth-moment.md) are uniform in the fixed coloring (insert its prime-label indicator in the original coefficient of the mode).

## 2. Projective estimate on each shell and physical zero

Put \(K_0=H^2/(NS)\). After the \(z\)-shift, the two arguments never vanish simultaneously. Either can vanish only if \(u_i\mid A\), and then for at most one \(z\) per position. The only actual treatment of such a zero is \(|T(c_i,0)|\ll A^\epsilon S H\) and \(|T(c_i,x\ne0)|\ll A^\epsilon S\) from 68e915da. The omission of \(a=0\) in the original table is not an assumption that its physical value at zero vanishes. For fixed \(u_i\) the outer tuples number at most \(O(A^\epsilon S P F^3)=O(A^\epsilon NS F^2)\): choose \(r,\ell,h,j,k\) and then recover \(d'\). As \(u_i\mid A\) is divisor-level and the \(z\) mean contributes \(1/r\ll1/S\), the entire squared-product mass at a physical zero in either slot of group \(i\) is \(O(A^\epsilon W_* K_0)\).

For nonzero simultaneous arguments in group \(i\), let \(T_i=(A,u_i)\). On the block of fixed \(T_i\), bound the squared product by the mean of its two fourth powers. For either orientation, fixed \(c_i,x\) determine \(u_i\) up to the divisor-level choice of \(r\mid c_i\). The unchanged relation \(x\equiv-A/\ell\pmod{u_i}\) implies
\[
 \ell\equiv -(A/T_i)\overline{x/T_i}\pmod{u_i/T_i}.
\]
Integer representatives \(x/T_i\) are legitimate and their residue is a unit on this reduced modulus. Thus \(\ell\) has \(O(1+P T_i/N)\) choices in its original interval. Once \(h,j,k,\ell,u_i,r\) are fixed, \(d'\) and the shifted \(z\) are uniquely recovered for the specified slot. Multiplicity is \(O(A^\epsilon F^3(1+T_i/F))\). Use \(r^{-1}\ll S^{-1}\) and the nonzero fourth moment \(O(A^\epsilon N S^5 H^2)\) at \(c_i\asymp NS\) as in 68e915da. This gives
\[
 E_i^{\rm nz}/W_* \ll A^\epsilon(F+T_i)K_0.  \tag{1}
\]
The same estimate with \(B\) in place of \(T_i\) applies to the *whole* range \(T_i\le B\) without summing the number of possible \(T_i\), since \(T_i\) is fixed by \(c_i,r\) in the multiplicity calculation. For \(T_i>B\) there are \(O(A^\epsilon N/B)\) choices of \(u_i\) when \(B\ll N\); use the tuple count per \(u_i\) above and the nonzero pointwise product cap \(S^4\) after squaring. With \(B=K_0^{-1/2}=\sqrt{NS}/H\) these estimates give, for either group over all outer tuples,
\[
 E_i^{\rm nz}\ll A^\epsilon W_*\sqrt{K_0}.
 \tag{2}
\]
Here \(F K_0\ll\sqrt{K_0}\) at the exact corners. Without the refinement below this already pays any outer-assigned set of at most \(A^{.140}\) residues, since \(\max \log_A\sqrt{K_0}=-.1423825\).

## 3. Joint divisor blocks give the .187 band

For a fixed pair \(T_1,T_2\) (divisors of \(A\)), put \(D_0=(T_1,T_2)\). Since \(u_2-u_1=(k-j)\ell\) and \(\ell\) is a unit at both levels, \(D_0\mid k-j\). The nonzero difference has size \(O(F)\), so \(D_0\ll F\). Thus \(j,k\) have \(O(F^2/D_0)\) choices; for fixed \(h,j,k,\ell,r\), the two congruences for \(d'\) give \(O(1+N D_0/(T_1T_2))\) choices by integer CRT. This is an upper bound that retains all original gates; no smoothing or widening of the signed term in \(d'\) is needed. Hence the fraction of outer tuples on the block, compared to \(N^2 S F^2=N P S F^3\), is
\[
  O\!\left(\frac1{T_1T_2}+\frac1{N D_0}\right).
\]
Together with the pointwise bound on nonzero arguments this is a second estimate for each \(E_i^{\rm nz}/W_*\) in the block, to be used in conjunction with (1). For the contribution with no physical zero in either group, Cauchy over \((\omega,z)\) on each divisor block therefore yields:
* If \(T_1,T_2\ge F\), the relative bound is
\(\min(K_0\sqrt{T_1T_2},(T_1T_2)^{-1}+N^{-1})\ll K_0^{2/3}+N^{-1}\).
* If \(T_1\le F<T_2\) (or conversely), it is
\[
 \ll (F K_0\min(K_0 T_2,O(1/T_2)))^{1/2}
 \ll F^{1/2}K_0^{3/4}.
\]
Here \(1/(N D_0)\ll1/T_2\) since a divisor of \(u_i\asymp N\) is \(O(N)\).
* If both are at most \(F\), it is \(O(F K_0)\).

There are divisor-level many pairs \(T_1,T_2\). Terms with at least one physical zero instead are bounded separately by Cauchy using \(E_i^{0}\ll A^\epsilon W_*K_0\) and (2) for the other group's nonzero part (or the same origin bound for that other part). Their relative bound is \(O(A^\epsilon K_0^{3/4})\), which also covers the double-origin intersection. No signed comparison across overlapping physical supports is required.

Consequently, for every single prescribed residue the signed contribution is at most
\[
 A^\epsilon W_*\left(K_0^{2/3}+N^{-1}
                 +F^{1/2}K_0^{3/4}+F K_0+K_0^{3/4}\right)
 \ll A^\epsilon W_*\,A^{-.189843333\ldots}.
\]
The component worst exponents respectively are \(-.189843333\ldots\), \(-.28995\), \(-.19970625\), \(-.25703\), and \(-.21357375\). Enumerate an arbitrary prescribed set \(\Gamma_\omega\subset\mathbb F_r\) of at most \(A^{.187}\) residues into at most that many indexed single-residue selectors; absent entries contribute zero in the outside weight. Apply the uniform bound to each. This pays the actual signed \((m_1-m_2)\bmod r\in\Gamma_\omega\) sector with strict fixed margin \(0.002843333\ldots\) before \(A^\epsilon\). For example, the band of centered residues \(|m_1-m_2|\le \tfrac12 A^{.187}-1\) is legal. Larger bands remain open.

## 4. Exact CRT form, not a further bound

For the entire same covariance, let \(D=(u_1,u_2)\mid k-j\) and \(L=u_1u_2/D\). In the following display \(m_i=a_i/p_i-b_i/q_i\) are the **rational representatives**, with denominator inverted in the applicable modulus. The remainders of the two \(r\)-local phases after pulling the common factors
\[
 e_r\!\left(\frac{Ah}{dd'}(a_1/p_1-a_2/p_2)
              +\frac{A}{\ell d'}(m_1-m_2)\right)
\]
combine with the two \(u_i\) phases by
\[
 e_{r u_1}(-A m_1/\ell)e_{r u_2}(A m_2/\ell)
 =e_{rL}\!\left(-\frac A\ell \left(\frac{u_2}{D}m_1-\frac{u_1}{D}m_2\right)\right)
 =e_{r u_2}(-A(m_1-m_2)/\ell)\,
    e_{rL}(-A(k-j)m_1/D).
\]
Here \((k-j)/D\) is the indicated integer quotient, not a modular inverse. The equality uses \((u_2-u_1)/D=(k-j)\ell/D\); all rational prime denominators and \(\ell\) are units in the appropriate moduli. The estimate above uses only the \(\mathbb F_r\) difference selector, not a bound for this entire CRT expression. It is independent of any selector defined after Poisson in the original digit variables.

[Finite phase, selectors and power checks](check-first-box-pooled-right-r-cross-band.py).
