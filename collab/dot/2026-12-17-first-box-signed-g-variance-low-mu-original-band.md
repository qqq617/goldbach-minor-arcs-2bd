# Original signed \(g\)-variance: true small packet difference and the joint high residual

Use the unchanged positive variance \({\cal V}\) of 5540f239 and the exact packets \(\rho,R\) of 80ed1346. The artificial \(u\) is allowed to be composite, \(r,p\asymp S\) are true right primes with \(p\ne r\) and \(r\nmid A\), and \(d=u-\ell g\asymp N\) remains a true left prime; \(F=N/P\) and the digit scale is \(H\). All exterior weights are the same smooth nonnegative \(U(u/N)W(\ell/P)\). Write \(V_*=N^2 S^3F\) for the variance target. This note pays one original, fixed, signed difference band. In particular the paid same-\(g\) and same-right-prime unions may also be removed, by exact intersections in this variance. The complete large-difference signed covariance remains open.

For \(x\bmod r\), \(|x|_r\) is the absolute value of its centered representative. Set
\[
          m_r(\mu)=1_{|\mu|_r\le M},\qquad
          1\le M\ll (S/H) A^{-.016-\delta_0}
 \tag{1}
\]
for a fixed \(\delta_0>0\). A fixed smooth version with uniformly bounded Fourier \(\ell^1\) and support \(O(M)\) works in the same way. In the explicit original closed box one may take \(M=\lfloor A^{.131}\rfloor\). Indeed \(v=\log_A(S/H)\ge .14745-o(1)\), so the band count times \(H A^{.016}/S\) has exponent at most \(-.000450\), before arbitrarily small losses. The small-μ term is the part of the original expanded variance with
\[
                 \mu=a/p-b/q\bmod r,\qquad |\mu|_r\le M .
\]
The main residual with \(g\ne g'\), \(p\ne q\) and \(|\mu|_r>M\), all in the **original unclipped** variance, suffices after the gates below. No ordinary sixth- or eighth-moment transfer is made.

## 1. First packet moment and the flat band

Omit artificial \((u,\ell)>1\) points: these contain no true prime \(d=u-\ell g\) since \(\ell<d\). For fixed \(u,r\), put \(t=\bar\ell\bmod u\) and
\[
  Z(t)=\sum_{\nu\bmod r}
    \left|\sum_{\substack{p,a\\ a/p\equiv\nu(r)}}
              \psi_p(a/H)e_u(-A\bar r\,t a/p)\right|^2 .
\]
The original \(Z_{u,r,\ell}=\sum_\nu|\rho_{u,r,\ell}(\nu)|^2\) is \(Z(\bar\ell)\). Complete this nonnegative sum to all \(t\bmod u\); the actual map \(\ell\mapsto\bar\ell\) is injective since \(P\ll u\). Multiplication by \(A\) stays in the summand, so no assumption \((A,u)=1\) is used.

The same-\(\nu\) packet pairs satisfy \(a p'-a'p=r k\) with \(|k|\ll_{\log}H\). There are \(O_{\log}(SH^2)\) such pairs in all because each \(\nu\ne0\) has \(O_{\log}(H)\) records, one bounded number of prime representatives per digit. The zero count is \(O_{\log}(SH)\): true \(p,p'\) and the short nonzero digits force \(p=p',a=a'\) for \(k=0\). After additive orthogonality the nonzero \(k\) is permitted only at \(u\mid Ak\), of divisor-level multiplicity, before paying the factor \(u\asymp N\) from complete summation. Thus
\[
                   \sum_{u,r,\ell} Z_{u,r,\ell}
                     \ll A^\epsilon N^2 S^2 H .
 \tag{2}
\]
More explicitly the two terms are \(A^\epsilon N^2 S^2 H\) and \(A^\epsilon N S^2 H^2\), and \(H\ll N\).

Use the optional cutoff \(T_0=\sqrt F A^{.008}\) in 80ed1346 and put \(c_\nu^{\mathrm f}=\rho(\nu)R(\nu)1_{|R(\nu)|\le T_0}\). At each row, for each fixed difference \(\mu\), Cauchy in \(\nu\) gives
\[
 \left|\sum_\nu c_\nu^{\mathrm f}
                   \overline{c_{\nu-\mu}^{\mathrm f}}\right|
   \le T_0^2\sum_\nu|\rho(\nu)\rho(\nu-\mu)|
   \le T_0^2 Z_{u,r,\ell}.
\]
Consequently the signed small packet difference sum in the flat version costs at most
\[
                    A^\epsilon V_*\,M H A^{.016}/S .
 \tag{3}
\]
The same counting argument allows any residue subset of size \(O(M)\) in the *flat* expansion. For transfer and the intersections below use the fixed band (1), not an arbitrary adaptive mask.

## 2. Transfer this band back to the original full packets

Use \(c_\nu=\rho(\nu)R(\nu)\) and \(c_\nu^{\mathrm h}=c_\nu-c_\nu^{\mathrm f}\). Since \(M\ll r\), the hard centered interval in (1) has normalized discrete Fourier \(\ell^1\)-norm \(O(\log r)\), by the geometric-series estimate \(\min((2M+1)/r,\, O(1/(r\|t/r\|)))\). In particular
\[
 \sum_{\nu,\nu'}m_r(\nu-\nu')c_\nu\bar c_{\nu'}
     =\sum_{t\bmod r}\widehat m_r(t)\left|\sum_\nu c_\nu e_r(t\nu)\right|^2 .
 \tag{4}
\]
The high-tail bound of 80ed1346 is uniform even with a pointwise supremum over these \(t\): its initial Cauchy upper bound \(Z_{u,r,\ell}\sum_\nu|R(\nu)|^2 1_{|R|>T_0}\) is independent of \(t\). Hence
\[
        \sum_{u,r,\ell} UW\ \sup_{t\bmod r}
                    \left|\sum_\nu c_\nu^{\mathrm h}e_r(t\nu)\right|^2
                \ll A^{-.002605+\epsilon} V_* .
 \tag{5}
\]

The full modulated expression has the crude uniform squared budget
\[
        \sum_{u,r,\ell} UW\ \sup_{t\bmod r}
                  \left|\sum_\nu c_\nu e_r(t\nu)\right|^2
                  \ll A^\epsilon V_* .
 \tag{6}
\]
To see this, by the exact identity for (2), \(e_r(t\nu)\) shifts the physical argument of the right packet at each \(g\) from \(x=Ag\bar d\bmod c\), \(c=ur\), to \(x_t=x+u t\bmod c\). The original digit Poisson bound at any nonzero \(x_t\bmod c\) is \(O(A^\epsilon S)\): the representative identity \(p j=x_t+c m\) with \(|m|\ll_{\log}S/H\) gives only divisor-level many \(p\)'s per nonzero integer, with peak amplitude \(O(H)\); the removed zero digit contributes \(O(S)\). This argument works for nonprimitive nonzero \(x_t\), and the Schwartz tails are harmless. At \(x_t=0\) retain the larger \(O(A^\epsilon S H)\) bound. This exceptional point requires \(u\mid A\), since the shared \(u\)-component is exactly \(-A/\ell\). On any artificial such \(u\), for fixed \(r,\ell,t\) there is at most one \(g\) with \(x_t=0\): \(g/(u-\ell g)\) is injective modulo \(r\) on the short \(g\)-range with true \(d\)'s. There are only divisor-level many \(u\asymp N\) dividing \(A\). In (6) the ordinary part is \(NSP(SF)^2=V_*\); the exceptional contribution is at most \(A^\epsilon SP(SH)^2\), whose relative cost \(H^2/(NF^2)\) has exponent \(4q-z-2\le-.03995\). Thus no nonprimitive-origin terms were inadvertently discarded.

The elementary inequality for the difference of the two squared modulated amplitudes, (5), (6), and Cauchy over the actual rows show that the difference between (4) for \(c\) and \(c^{\mathrm f}\) is \(O(A^{-.0013025+\epsilon}V_*)\) after summing \(UW\), absorbing \(\log r\). For example use \(2|{\rm full}|\ |{\rm high}|+|{\rm high}|^2\) pointwise. Together with (3) this pays the **original** signed difference band (1). Its proof uses no assumed positive monotonicity of a signed band.

## 3. Intersections with the already paid unions

Partition the original expanded variance into same \(g\) (all \(p,q\)); distinct \(g,g'\), same \(p=q\) (all digits); and distinct \(g,g'\), distinct \(p,q\).

* In the same-\(g\) diagonal intersected with the low band, before any clipping the left wave at that single \(g\) has norm bounded independently of \(\nu\). The same first packet estimate and the pointwise Cauchy argument of (3), now with \(O(F)\) choices of \(g\), give \(A^\epsilon M F\sum Z\). Relative to \(V_*\) this is only \(A^\epsilon M H/S\), and is paid.
* In the distinct-\(g\), same-\(p=q\) intersection, the band is a coefficient \(m_r((a-b)/p)\) depending only on the fixed \(p,r,a,b\). Equal digits have \(\mu=0\); for either equal or unequal digits the signed per-fixed-tuple bounds of 5540f239 retain exactly this bounded coefficient before summation. No phase or \(\ell\)-dependent cap from that proof changes. Thus these intersections are paid in the same scopes as their parent branches.

The three intersections are combined by this literal disjoint partition, not by assuming clipping commutes with all masks. Subtracting the two paid intersections from the full original low band pays its part with distinct \(g,g'\) and distinct \(p,q\). The residual is consequently the genuine **large** difference \(|a/p-b/q|_r>M\) in the original variance with both pairs distinct. A signed bound at \(V_* A^{-\delta}\) for that residual would suffice by the original positive Cauchy comparison; it is not supplied here. The complete flat positive comparison without imposing distinct-label masks remains the alternative sufficient target of 80ed1346.

[Finite modulation, origin, band and exponent checks](check-first-box-signed-g-variance-low-mu-original-band.py).
