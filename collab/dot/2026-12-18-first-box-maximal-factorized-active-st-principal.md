# Retained primal-\(V\): remove all reciprocal \(s\)- or \(t\)-principal terms

**Scope.** Use the exact physical active-active form of 36b905bd and its exact reciprocal \(e\)-block expansion as in f78a345e. The left slots are still the three genuine primes \(v=dq,\ p=D_2\), \(R=p_X D_1,\ c=vp\), and both original active gates and nonzero signed short digits are retained. Every reciprocal term with at least one of the local characters \(\chi_s,\chi_t\) principal is power-paid, **with no restriction on the conductor of the character modulo \(R'\)**. This does not affect an earlier additive comparison or a different Gram. The remaining case has both \(\chi_s\) and \(\chi_t\) nonprincipal.

## 1. Exact expansion and normalization

Let \(a,b\asymp P\) be the distinct actual amplifier primes, \(s,t\asymp S\) distinct genuine mark primes, \(J=aht-bh's\) with the original \(0<|h|,|h'|\ll_* H\), and \(g\) in its actual dyadic shell \(G\ll F/P\). All primal units in the parent are kept; in particular \((R,st)=(c,Rst)=1\). The digit span \(O_*(H)\) is strictly shorter than \(s,t\), and \(J\) is unit at \(st\). Exact reciprocity gives
\[
 e_c(AgJ\overline{Rst})
  = e_{Rst}(-AgJ\bar c)\,e(AgJ/(cRst)).
\]
Put \(d_0=(R,Ag)\), \(e=(R/d_0,J)\), \(R'=R/(d_0e)\). One has \(d_0\mid D_1\), since \(p_X\nmid Ag\) on the true source. Work at each **exact** \(e\) and \(B=-AgJ/(d_0e)\), unit at \(R'st\). The reciprocal local expansion has normalization \(1/(\varphi(R')\varphi(s)\varphi(t))\), factors \(\tau_{R'}(\bar\psi),\tau_s(\bar\chi_s),\tau_t(\bar\chi_t)\), and left twist \(\overline{\psi\chi_s\chi_t}(p d q)\). The right coefficients, up to unit factors depending on the fixed outside labels and the character, are
\[
 {\cal B}_{\psi,\chi_s,\chi_t}
 =\sum_{\substack{h,h'\ {\rm actual}\\(R/d_0,J)=e}}
          b_{h,h'}\,\psi(J/e)\chi_s(J)\chi_t(J).
 \tag{1}
\]
The \(b_{h,h'}\) are the bounded common-mode digit weights, independent of the characters. This definition comes from the unit Gauss identity
\(e_L(B\bar z)=\varphi(L)^{-1}\sum_{\xi\bmod L}\tau_L(\bar\xi)\xi(B)\bar\xi(z)\);
CRT rescaling at each divisor of the pairwise-coprime factors \(R',s,t\) contributes only the indicated fixed unit factors. Both formulas include \(R'=1\).

To detect the genuine active gates, one keeps \(s\equiv t(g)\) and detects the single unit class \(dq\equiv i\pmod {abg}\), where \(i\equiv p_Xs(ag)\) and \(i\equiv p_Xt(bg)\), by the normalized multiplicative expansion used in f78a345e. Thus at \(d,q\) the additional character is the same \(\eta\bmod abg\), and the \(\eta\)-coefficient mass is one. If either mark character is nonprincipal, its local component survives in **each** of the three actual prime twists at \(d,q,p\), since \((st,abg R')=1\). Under Dirichlet GRH the three independent smooth prime sums are then \(O_*(\sqrt{D X Y})=O_*(\sqrt C)\) in product; if both are principal we instead use \(O_*(C)\). This is precisely the genuine common-mode prime estimate of f78a345e §1; no GRH estimate is made on a partially smoothed signed table. In particular the two real active-position caps contribute only the already derived \(O_*(1+\Delta_G)\) mode mass, \(\Delta_G=F/(PG)\). The reciprocal real factor in the displayed identity remains in those compact modes. Preserve all original prime/unit exclusions.

For the count \(T_e=T_{s,t}(e)\) of actual digit pairs in (1), the audited weighted digit-line bound f78a345e §2 gives, uniformly in fixed \(e,a,b,g\),
\[
 \sum_{s\ne t,\ g\mid s-t}T_e\ll_* S^2H^2/(g e),
 \qquad
 \sum_{s\ne t,\ g\mid s-t}\sqrt{T_e}\ll_* S^2H/(g\sqrt e).
 \tag{2}
\]
These bounds use the actual condition \(e\mid J\) and \(J\ne0\), not an expectation of independent digit and mark densities.

## 2. Exactly one principal mark

Take \(\chi_t=1\), \(\chi_s\ne1\). In the **joint** \((\psi,\chi_s)\) moment, multiplicative Parseval can enlarge the positive square to all characters at both moduli. A collision requires \(J\equiv\widetilde J\pmod s\), which gives \(h=\tilde h\) as \(at\) is a unit and the real signed interval has span \(<s\). It also requires \(J/e\equiv \widetilde J/e\pmod{R'}\). Thus
\[
 eR' \mid J-\widetilde J=-bs(h'-\tilde h').
\]
This uses the same exact \(e\) in both copies. Since \(s\) is unit at \(R\), possible \(h'\) on a fixed matching class have spacing \((R/d_0)/(R/d_0,b)\); every actual digit has at most \(O_*(K_1)\) matches, where
\(K_1=1+PHd_0/R\). Bounded complex weights can be handled within each fibre by Cauchy, giving
\[
 \sum_{\psi,\chi_s}|{\cal B}_{\psi,\chi_s,1}|^2
          \ll_* \varphi(R')\varphi(s)\, K_1 T_e.
 \tag{3}
\]
The same conclusion with \(a,b\) and the roles of the digits interchanged holds when only \(\chi_s\) is principal.

For arbitrary \(L\), including nonsquarefree moduli, orthogonality on the unit group gives
\(\sum_{\xi\bmod L}|\tau_L(\xi)|^2=\varphi(L)^2\). The principal Gauss factor at the actual prime \(t\) has modulus one. Consequently, on applying Cauchy to the \((\psi,\chi_s)\) sum in its stated normalization, the right absolute mass is
\[
 O_*\!\left(\frac{\sqrt{\varphi(R')\varphi(s)}}{\varphi(t)}
                         \sqrt{K_1 T_e}\right)
       \ll_* \sqrt{R'/S}\sqrt{K_1 T_e}.
 \tag{4}
\]
The character-dependent external CRT scalars are harmless unit factors in this joint estimate. The nonprincipal left prime bound stated above applies before (4), not inside its orthogonality.

By (2) this is \(O_*(S^{3/2}H\sqrt{R/d_0}\sqrt{K_1}/(g e))\) after summing the actual \(s,t\). On fixed dyads \(R\asymp R_*:=XD\), and summing \(p_X,D_1\) with \(d_0\mid D_1\) costs \(O_*(R_*/d_0)\). At fixed \(g\) there are divisor-level \(d_0\mid Ag\); at fixed \(R,d_0\) there are divisor-level \(e\mid R/d_0\). The weight \(d_0^{-3/2}e^{-1}\sqrt{1+PHd_0/R_*}\) is \(O_*(1)\) because \(PH\ll R_*\). The left bound contributes \(\sqrt C\), the \(g\) weight is harmonic on its shell, and the \(P^2\) amplifier count combines with \(G(1+\Delta_G)\) to give \(O(PF)\). On dividing by the original \(C^2S/G\), the relative bound from (4) is
\[
 O_*(PF\,R_*^{3/2}S^{1/2}H/C^{3/2})
        =O_*(PFH/S) \ll_* A^{-.021730}.
 \tag{5}
\]
Here \(C=ND=XYD=R_* S\), with \(S=Y\).

## 3. Both marks principal

Only \(\psi\) varies. The actual integer \(J\) determines both digits by reduction modulo \(s\), followed by the integer equation with coefficient \(-bs\). Its real span is \(O_*(PHS)\). On the fixed exact \(e\)-block, collision of \(J/e\) modulo \(R'\) therefore has multiplicity at most \(O_*(K_0)\), \(K_0=1+PHSd_0/R\). This time Parseval gives \(\sum_\psi |{\cal B}_{\psi,1,1}|^2\ll_*\varphi(R')K_0 T_e\). Both prime Gauss factors have modulus one. After normalization and Cauchy the right mass is \(O_*(\sqrt{R'}\,\sqrt{K_0 T_e}/S^2)\). Together with (2), trivial left prime bound \(C\), and the same \(R_*/d_0\) actual sampling and mode costs, the relative estimate now is
\[
 O_*\!\left(\frac{PF\,H\sqrt{R_*}}{S^2}\sqrt{1+PHS/R_*}\right)
                    \ll_* A^{-.056425}.
 \tag{6}
\]
Indeed \(d_0^{-3/2}e^{-1}\sqrt{K_0}
 \ll_*\sqrt{1+PHS/R_*}\) pointwise.

## 4. Disjoint scope and exact corners

One may put the three disjoint cases \((\chi_s\ne1,\chi_t=1)\), \((\chi_s=1,\chi_t\ne1)\), and \((\chi_s,\chi_t)=(1,1)\) before the old reciprocal \(R'\)-packet split, and use that old proof on both nonprincipal marks only. Alternatively, for each fixed exact \(e\) retain its existing outside tuple and \(\psi\)-packet restrictions: (3) and its one-character version are upper bounds on the positive Cauchy measures, so only those measures are enlarged. No pointwise signed monotonicity is used, and no new factorization or change of the \(D_1\) window is made. We need the result in the live small-\(R\)-gcd complement after 3a32fd33; the local estimates themselves did not require a conductor bound.

With \(x,y,d,z\) the original independent endpoints, write \(c_*=x+y+d,\ r_*=x+d,\ f=c_*-z,\ h=c_*+z-1\), and \(\pi=.018\). The exponents of (5) and (6) are respectively
\(\pi+f+h-y\) and
\(\pi+f+h+r_*/2-2y+\max(0,\pi+h+y-r_*)/2\).
They are maxima of affine functions on the closed frame. The exact companion checker tests these and the fixed gaps \(H<S\), \(PH<R_*\). Both local nonprincipal factors at \(s,t\), on the complement of the other genuine paid packets, remain the signed problem.
