# Retained primal-\(V\): low reciprocal Mellin conductor on the true small-\(R\)-gcd active head

**Scope.** On [active]'s exact physical active-active comparison, keep \(v=dq\) the two genuine \(X,Y\) prime slots, \(p=D_2\) the true prime, \(R=p_XD_1\), \(c=vp\), both ordinary amplifier gates, nonzero digits and \(a\ne b,\ s\ne t\). Work in the actual remaining \((R,AgJ)<A^{.280}\) portion of [R-gcd], \(J=aht-bh's\). On its reciprocal \(R\)-coordinate the multiplicative characters of primitive conductor \(q_0\) in the adaptive packet \(e q_0^3\le A^{.310}\), where \(e=(R/(R,Ag),J)\), give a strict bound. In particular the uniform packet \(q_0\le A^{.010}\) is included; at \(e=1\) the threshold is \(A^{.310/3}\). This is the exact Mellin expansion **after reducing the reciprocal \(R\)-modulus by its actual gcd**. Its higher conductor terms remain open. No smooth replacement of signed \(v,p\), no use of a prior additive conductor projection, and no independent Parseval on the \(R\)-twisted columns are involved.

## 1. Exact modulus, unit Gauss expansion, and original prime factors

Apply reciprocity to the pure physical phase in [active]:
\[
 e_{vp}(AgJ\,\overline{Rst})
 =e_{Rst}(-AgJ\,\overline{vp})\,e(AgJ/(vpRst)).
\]
The real phase belongs to the normalized compact joint test: its scale is \(O_*(GP/F)\). Here \(s,t\) are distinct actual primes and \(J\) is unit at \(st\): for example \(J\equiv aht\pmod s\) and the true nonzero signed digit is shorter than \(s\). The actual prime inputs are coprime to \(A\) and \(g\) is smaller than the prime slots. At fixed \(g,R\) set
\[
 d_0=(R,Ag),\quad e=(R/d_0,J),\quad R'=R/(d_0e),\quad
 B=-AgJ/(d_0 e),\quad M=R' st.
\]
On each **exact** \(e\)-block, \(R'\) is fixed and \(B\) is unit at \(M\). Indeed \((Ag/d_0,R/d_0)=1\) and \(\gcd(J/e,R')=1\) by definition; \(e,d_0\) are units at \(st\). Since \(p_X\nmid Ag\), \(d_0\mid D_1\). The reciprocal phase is exactly \(e_M(B\overline{vp})\), with original \(v,p\) both units at the whole \(Rst\). In particular no characters are made nonprimitive by artificially dividing a nonunit numerator without also dividing the modulus.

For a modulus \(L\) and units \(b,x\), use \(\tau_L(\psi)=\sum_{z(L)}^*\psi(z)e_L(z)\) and
\[
 e_L(b\bar x)
     =\frac1{\varphi(L)}\sum_{\psi\bmod L}
                  \tau_L(\bar\psi)\psi(b)\overline{\psi(x)} .
\]
If \(\psi\) has primitive conductor \(q_0\mid L\), the unit Gauss coefficient is zero unless \(k=L/q_0\) is squarefree and coprime to \(q_0\); in the nonzero case its magnitude is \(\sqrt{q_0}\), also for \(q_0=1\). Indeed sieve unit primes prime to \(q_0\) with Möbius and group by the primitive residue mod \(q_0\); the additive lift sum is zero unless its remaining modulus is exactly \(q_0\). This is valid for nonsquarefree \(L\), and yields a total \(O_*(A^{.155}/\sqrt e)\) Gauss weight over our characters \(\psi\bmod R'\) (divisor-level choices of \(q_0\) in the exact adaptive packet). CRT uses the usual \(b\) rescaling \(\overline{M/L}b\) at each local \(L=R',s,t\).

Write \(\chi=\chi_s\chi_t\) modulo \(st\). At fixed \(e,a,b,g,p_X,D_1,s,t\) and common real modes, the reciprocal expansion at \(R',s,t\) leaves the genuine left product weight \(\overline{\psi\chi}(p d q)\). Its right coefficient uses \(\psi\) on \(J/e\) and \(\chi\) on \(J\), up to factors depending on the fixed outside labels and **not** on \(h,h'\). The exact ordinary active CRT is \(s\equiv t\pmod g\) and \(v=dq\equiv i\pmod m\), \(m=abg\), with unit \(i\equiv p_Xs\pmod{ag}\) and \(i\equiv p_Xt\pmod{bg}\). Detect the one class by
\(\varphi(m)^{-1}\sum_{\eta\bmod m}\bar\eta(i)\eta(dq)\).
Its normalized coefficient mass is one. In particular the characters on the actual prime slots are \(\overline{\psi\chi}\) at \(p\), \(\eta\overline{\psi\chi}\) at \(d,q\): no unweighted signed sum in their product \(c\) is inferred.

### Common factors and the only small-\(G\) mode cost

In the true-factorized comparison the genuine \(d,q\) weights are the individual original \(X,Y\) prime slots of #440(1), independent intervals and their partial-summable log weights; \(p\) is the true \(D_2\) prime of the same separated original #531 mode. The right-factor outer divisor/log envelopes were already consumed by the positive comparison, as in [cusp] §1; no arbitrary prime-dependent sign is newly allowed. The \(D_1\) smooth cutoff and all its unit exclusions are unchanged. Fix \(p_X,D_1,a,b,g,s,t\). The real wave factors from [cusp] §1 are smooth compact in the normalized prime coordinates \(d/X,q/Y,p/D\), the signed digit coordinates, and the **two independent** compact quantities \(\kappa_s=(v-p_Xs)/(gPB),\,\kappa_t=(v-p_Xt)/(gPB)\). Original monotone endpoint blocks and logarithmic tails can be handled by fixed compact modes/partial summation, as in [active]. These modes, with the smooth reciprocal correction above, have arbitrarily many uniformly bounded normalized derivatives after the usual small fixed-power truncation. Hard special-equality exclusions among these genuine prime slots and primes dividing fixed outer labels simply remove a divisor-level number of primes from an otherwise genuine prime sum.

In Fourier separation of the two \(\kappa\) coordinates, the only coupled \(d,q\) factor is
\(e((\tau_s+\tau_t)d q/(gPB))\), because the \(p_Xs,p_Xt\) phases are then outside. In compact normalized \(d/X,q/Y\) coordinates this is \(e(\lambda xy)\) with \(|\lambda|\ll (|\tau_s|+|\tau_t|)\Delta_G\), \(\Delta_G=F/(P G)\). Its two-dimensional Fourier expansion costs \(O(1+|\lambda|)\) in integrated \(\ell^1\): in the \(O((1+|\lambda|)^2)\) central frequency box this follows by Parseval and Cauchy, and both noncentral directions have arbitrary decay by nonstationary integration on the fixed compact support. For example take a large fixed multiple of \(1+|\lambda|\) as each cutoff; when just one index exceeds it, integrate repeatedly in that coordinate, and for the other outside coordinate integrate there as well. This permits summing the larger cutoff rectangles with the same bound. The rapid original \(\kappa\)-mode coefficients absorb fixed powers of \(\tau_s,\tau_t\). We thus use one cost \(O_*(1+\Delta_G)\), not a product of two such costs. These factors give genuinely separate **smooth** prime weights in \(d,q,p\) in each common mode. They never give arbitrary signs depending on a moving prime or alter the true \((c,Rst)=1\) exclusions.

## 2. Weighted actual digit-line bound

At fixed \(g,a,b,e\) let \(T_{s,t}(e)\) be the number of nonzero short signed digit pairs satisfying the required exact \(e=(R/d_0,J)\), or bound it by the larger divisibility \(e\mid J\). Only \(s\ne t,\ s\equiv t\pmod g\) are relevant. We prove
\[
 \sum_{s,t:\ s\ne t,\ g\mid s-t}T_{s,t}(e)
                   \ll_* S^2H^2/(e g).
 \tag{1}
\]
Fix the two digits and put \(d_h=(|ah|,|bh'|)\), \(H_h=\max(|ah|,|bh'|)\). The nonzero \(J=ah t-bh's\) is a multiple of \(\mathrm{lcm}(d_h,e)\) in \(|J|\ll S H_h\), giving \(O(S H_h/\mathrm{lcm}(d_h,e))\) choices with no spurious zero endpoint. For a fixed \(J\) the line in \((s,t)\) has parameter spacing vector \((ah/d_h,bh'/d_h)\). Imposing \(g\mid s-t\) allows at most one parameter class modulo \(g/(g,(ah-bh')/d_h)\). Its endpoint cost is dominated by the other term because \(S/H_h\gg F/P\ge g\) with fixed power margin. Multiplying the line and determinant bounds gives per digit pair
\[
        \ll \frac{S^2(e,d_h)(g,(ah-bh')/d_h)}{e g}.
\]

Here the \(a,b\)-dependent gcds must be summed rather than maximized. Write \(h=d u,\ h'=d w\) with primitive signed \(u,w\), \(d=(|h|,|h'|)\). Since \(a,b\) are distinct primes,
\[
 d_h=d(a,w)(b,u),\quad
 (g,(ah-bh')/d_h)=(g,au-bw)
\]
by \((ab,g)=1\). Bound \((e,d_h)\le(e,d)(a,w)(b,u)\). Expand the last two factors as their exact indicators, bounding coefficients by the respective divisors \(a_w\in\{1,a\}, b_u\in\{1,b\}\). Then \(w=a_w w_1,u=b_u u_1\) have lengths \(V\asymp H/(d a_w), U\asymp H/(d b_u)\) (empty if <1). For each \(\ell\mid g\) the linear congruence \(a b_u u_1-b a_w w_1\equiv0\pmod\ell\) has both coefficients unit, giving \(O(UV/\ell+\min(U,V))\) signed solutions; dropping primitivity only enlarges this count. After multiplying \(a_wb_u\) and the divisor weight at most \(\ell\), and summing \(\ell\mid g\), the envelope is
\(\ll_*H^2/d^2+HPg/d\).
This also includes the exact zero \(a u-b w=0\) cases, without claiming a nonzero endpoint for that congruence. Finally \(\sum_d(e,d)/d^2\ll_*\!1\), \(\sum_{d\le H}(e,d)/d\ll_*\!1\) by divisor summation (the latter absorbs a logarithm), and \(P g\ll F\ll H\). This proves (1), for all weighted bounded common digit modes. Counting actual ordered \(s,t\) by \(O(S^2/g)\) and Cauchy gives
\[
       \sum_{s,t:\ s\ne t,\ g\mid s-t}\sqrt{T_{s,t}(e)}
                         \ll_* S^2H/(g\sqrt e).
 \tag{2}
\]

## 3. Nonprincipal \(st\) and the actual short coefficient

If \(\chi\bmod st\) is nonprincipal, then \(\overline{\psi\chi}\) at \(p\) and \(\eta\overline{\psi\chi}\) at \(d,q\) are all nonprincipal, because \(st\) is coprime to both \(R'\) and \(m\), and the local nonprincipal component at an \(s,t\)-prime survives. Dirichlet GRH on the genuine smooth prime weights therefore bounds their product by \(O_*(\sqrt{D X Y})=O_*(\sqrt C)\), uniformly in the fixed common modes, apart from the just-accounted \((1+\Delta_G)\). This does not apply GRH to a modulus-dependent trace or to a prime sum with remaining digit caps.

For fixed \(\psi\) and one such mode, let
\[
 B_\chi=\sum_{\substack{h,h'\ \mathrm{actual}\\(R/d_0,J)=e}}
                  b_{h,h'}\,\psi(J/e)\chi(J)
\]
with bounded separated digit weights. At fixed \(s,t,a,b\), the exact \(J\) determines both short signed digits (reduce mod \(s\), then solve for \(h'\)), and its support has span \(O_*(PHS)=o(st)\). Thus multiplicative orthogonality at the **whole** unit group of \(st\) gives \(\sum_\chi |B_\chi|^2\ll_*\varphi(st)T_{s,t}(e)\). The \(\psi\)-weight is the same on both copies and has modulus one on the true reduced block. This is one orthogonality on the *joint short coefficient*, not two unrelated Parseval bounds after discarding a coupled \(R'\)-twist. Including \(|\tau_s\tau_t|\le\sqrt{st}\) and the \(1/\varphi(st)\) factor gives an absolute \(\chi\)-\(L^1\) bound \(O_*(S\sqrt{T_{s,t}(e)})\). The left prime estimate is uniform in \(\chi,\psi,\eta\), so using it here does not remove a prime-dependent sign from a column assumed smooth.

Summing (2) at fixed \(g,a,b,p_X,D_1,d_0,e\) gives
\[
 \ll_* (1+\Delta_G)
    \frac{A^{.155}S^3H\sqrt C}{R'\,g e}.
\]
Count actual \(p_X,D_1\), with \(d_0\mid D_1\), at \(O_*(XD/d_0)\) on the true windows. The \(d_0\) and \(e\) lists are divisor-level (\(d_0\mid Ag\) at fixed \(g\)), and \(1/(d_0 R'e)=1/R\), \(R\asymp XD\). Thus sampling exactly cancels the \(R\) volume. This is the advantage of keeping the true \(e\) in the conductor packet rather than separately maximizing both factors. The harmonic \(g\) sum in its actual shell is \(O(1)\), and there are \(O(P^2)\) amps. Dividing by \(C^2S/G\) and using \(P^2G(1+F/(PG))\ll_*PF\) yields
\[
 \ll_* \frac{P F S^2 H\, A^{.155}}{C^{3/2}}
                 \ll_* A^{-.001820}.
 \tag{3}
\]

## 4. The \(st\)-principal term is separate

At \(\chi=1\) both local \(s,t\) Gauss magnitudes are one, not \(\sqrt s,\sqrt t\). Do not claim any GRH cancellation for the three prime slots in this case (the extra \(\eta\bmod m\) could indeed induce a principal factor). Using \(O_*(C)\) for these actual prime sums, trivial \(T_e\) for the short coefficient and (1), gives after the \(s,t\) sum
\[
             O_*\!\left(\frac{(1+\Delta_G)C A^{.155} H^2}{R'e g}\right).
\]
Here \(1/(d_0R'e)=1/R\), so the true \(D_1\)-multiple density cancels the full \(R\) volume with no \(A^{.140}\) penalty. The same outer amp, \(g\) and normalized mode factors give relative
\[
             O_*\!\left(\frac{P F A^{.155}H^2}{C S}\right)
                       \ll_* A^{-.304230}.
\]
This includes the fully principal character and does not pretend it lies in the previous nonprincipal calculation.

Thus (3) proves the designated low-\(R'\) primitive character packet in the exact small-\(R\)-gcd active remainder. The physical \(R'\) modulus may be composite with prime powers; no claim is made on conductors with \(e q_0^3>A^{.310}\), or on arbitrary masks in the prior additive conductor comparisons.

[active]: 2026-12-18-first-box-maximal-factorized-physical-active-head.md
[R-gcd]: 2026-12-18-first-box-maximal-factorized-active-R-conductor.md
[cusp]: 2026-12-17-first-box-retained-amp-cusp.md
[Exact local and corner check](check-first-box-maximal-factorized-active-low-R-mellin.py).
