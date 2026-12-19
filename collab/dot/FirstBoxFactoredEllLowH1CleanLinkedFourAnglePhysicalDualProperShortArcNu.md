# Full proper dual Farey range: left cancellation inside the true q-arc square

This is an independent global-positive-norm refinement of the short-arc mechanism in [the proper short arc](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualProperShortArc.md). It uses that exact same post-double-Poisson proper component, not a selector on the all-three spike, on a distinct angle partition, or on the old signed covariance. In the clean top independent-angular source, **all seven proper spike/mean patterns are paid for all \(A^{.1340}\le f\le Y=A^{.1700}\)**, allowing the whole signed k line. Only the q-unit, two-active, \(e=1\) branch was missing below \(A^{.1443}\); the other cases and very unbalanced angular widths already follow from §1 of that proof with their true endpoints.

## 1. Exact majorant and the same two positive norms

Fix \(f,a,c=f/a\), a true signed \(V=c h\asymp E\), the one genuine spectator prime \(s_{\rm sp}\asymp S\), and the separated real mode x. Set \(M=|V|\) in the \(e=1\) branch, \(d=ft\), and put \(Z_*=Z_{\rm L}s_{\rm sp}\) for the held genuine spectator multiplier, and let \(\alpha_0\) be any representative of \(\operatorname{sgn}(V)\mathfrak A\nu\overline{Z_*}^{(d)}\) modulo d. At fixed \(\ell\bmod M\), \(\alpha=\alpha_0+d\ell\). In the q-Poisson source, when the actual q is a V-unit, both the original full k train and its exact q-multiple restoration are bounded by \(O_*(K s_{\rm sp})\) on a cyclic \(\alpha\) arc of width \(O_*(d M S/(K s_{\rm sp}))\). The exact center is the one in the [proper q Poisson](FirstBoxFactoredEllLowH1CleanLinkedFourAnglePhysicalDualProperWide.md), namely \(+x T dM/(V s_{\rm sp})\) modulo the full period, as follows from \(q y=-\alpha+Cj\) and the smooth center \(-xTC/(V s_{\rm sp})\) for \(q y\). Thus in the variable \(\ell+\alpha_0/d\) the center \(\ell_x=+x T M/(V s_{\rm sp})\) is independent of t and ν. In particular it is **not** rounded to an \(\ell\)-center chosen per ν. Pick a nonnegative smooth periodic majorant
\[
 \Omega_{t,\nu}(\ell)=
    \sum_{z\in\mathbb Z}\omega\!\left(
             \frac{\ell+\alpha_0/d-\ell_x+Mz}{H_\ell}\right),
          \qquad H_\ell\asymp_* M/K .
\tag{1}
\]
Softly enlarge the arc or take a fixed Schwartz majorant with sufficient polynomial decay and separated modes; all discarded original tails are arbitrarily small. The choice of \(\omega,H_\ell\) can be made independent of t and ν at the held data. Its transform and all derivatives have the corresponding uniform scaled bounds. The q height \(\ll_* KS\) then bounds the actual q wave by \(\ll_* KS\,\Omega\) at the exact centers, without imposing any new mask on a right Fourier digit. Its actual \(q\mid V\) branch remains separate. The extra q-prime eligibility can be ignored only in this positive q bound.

Apply Cauchy over the **whole** actual t,ν and \(\ell\) together, with the common nonnegative weight \(\rho_t w(\nu/J_0)\Omega_{t,\nu}(\ell)/M\). Here \(w\) is a fixed nonnegative smooth envelope for the actual nonzero smooth ν weight, \(\nu=0\) remains excluded literally, and \(\rho_t\ll_*\!1\) majorizes the actual t weights and divisor factors (it may be an arbitrary fixed nonnegative function of t independent of ν). Retain \(t\asymp T_f=W/f\) and the true \((\mathfrak A Z_*,d)=1\), and keep moving p-unit-at-d eligibility inside each actual angular wave. This is legal positivity after taking the q upper envelope; no t or ν phases from the angular waves are erased. At fixed original real modes the actual angular coefficients are independent of ν: the shared translated real shift cancels as in the inherited \(x\)-mode separation, leaving \(w_p(j)e(-xTj/(V s_{\rm sp}p))\). The only ν in the angular phase is therefore the explicit \(\alpha_0\) below. The original \(\nu\) is nonzero and satisfies \(|\nu|\ll_*J_0<d\), but is not assumed to be a \(d\)-unit. Any fixed t-dependent p gate or bounded coefficient is allowed: after expansion it stays outside the one-dimensional ν transform. A uniformly supported union of the true signed j apertures is used for the bin count, not a t- or ν-dependent relabeling. The q bound is first applied only on its actual nonzero-\(\alpha_0\) input; the smooth \(w\) may then enlarge the positive angular norm on the whole nonzero integer ν line, which needs no such condition. Its \(\ell\) factor is exactly \(e_{dM}((\alpha_0+d\ell)j\bar p)\). In particular the p gate at d depends on t,p but not on the integer ν line. A bounded normalized prime weight remains at its own p. The two positive factors are now actual global short-arc angular second moments.

## 2. Pole-preserving ordinary \(\ell\) Poisson and true ν recovery

At terms \((p,j),(p',j')\) of one of those moments let \(m=\operatorname{lcm}(p,p')\), \(D=(m/p)j-(m/p')j'\), and choose any integer \(\eta\equiv D\overline m\bmod dM\). This inverse is valid at the true d- and V-unit primes. With \(\widehat\omega(u)=\int\omega(z)e(-uz)\,dz\), the exact normalized \(\ell\) kernel is
\[
 \frac{H_\ell}{M}
 \sum_{\substack{y\in\mathbb Z\\ y\equiv-\eta\ (M)}}
     \widehat\omega(H_\ell y/M)\,
     e(-\ell_x y/M)\,
     e_d\!\left(\alpha_0\,\frac{D+y m}{M}\,\overline m^{(d)}\right).
\tag{2}
\]
Indeed unfold (1) on \(\mathbb Z\). Ordinary Poisson in the resulting integer variable has index \(n\in\mathbb Z\), \(y=Mn-\eta\); its shift produces \(e((\alpha_0/d-\ell_x)y/M)\), which combines with \(e_{dM}(\alpha_0\eta)\) into the displayed real phase and \(e_d(\alpha_0 n)\). The identity \(Mn\equiv(D+y m)\overline m\bmod dM\) identifies the exact remaining finite phase. This works for composite M and d, both signs of V, arbitrary canonical representatives and all shared factors \(d,M\). The arch coefficient and the congruence \(M\mid D+y m\) are both independent of t,ν. Signed \(|y|\ll_*K\) accounts for the whole effective kernel, and tails beyond a sufficiently soft enlargement are negligible by the genuine scaled derivatives even under crude original polynomial counts.

When \(p=p'\) the organic range gives \(|D+y p|\ll_* SK\ll M\) (also \(K_i\le K A^{.0360}\ll S\)); the exact congruence forces \(D+y p=0\). Thus \(j=j'\) and \(y=0\), since \(|j-j'|<p\), and this is the ordinary complete diagonal with left count \(O_*(T_fJ_0)\). There is no same-prime extra mode. When \(p\ne p'\), the integer
\[
                            U=(D+y m)/M
\]
is nonzero and a unit at both true primes: the numerator is a unit by reducing at each true distinct prime and M is a unit there. Fix these actual right labels, V and y. Choose the true smooth nonnegative w above; Poisson the whole signed ν line at \(d=ft\), then subtract its exact omitted ν=0 value. The dual \(\lambda\) has width \(W/J_0\) and its congruence is
\[
 f t \mid Z_*m\lambda - \operatorname{sgn}(V)\mathfrak A U
\]
(up to reversing \(\lambda\) with its smooth profile). The fixed f equation gives one \(\lambda\) residue class since all factors of \(Z_*m\) are units on the actual left gate. The integer carrier is nonzero at either true prime by the original \(\mathfrak A\) unit and the established U unit. In that class \(O_*(1+W/(fJ_0))\) signed \(\lambda\)'s suffice, and each recovers t divisor-many before any bounded t weights. This gives \(O_*(T_f+J_0)=O_*(T_f)\) on the full t,ν wave, including the literal \(\nu=0\) subtraction. This is exactly the original smooth ν completion: no arbitrary \(\nu\) selector, no frozen finite center, and no Gaussian interval of length d is required. The support t-dependent original prime gates are kept and only enlarge the last divisor count when bounded by one.

## 3. Carry the original short-arc bin count through the global square

The angular frequency is still \(\beta=j\bar p\bmod M\), independent of t,ν; the window-y condition in (2) is \(\beta-\beta'\equiv-y\bmod M\). All chosen frequency bin approximants and dyads in §2 of the short-arc argument depend only on the actual V, p and j labels, and not on the d,ν values being completed. Within each dyad, after the signed t,ν completion of each off-diagonal coefficient the envelope \(\widehat\omega(H_\ell y/M)\) still yields the same bin kernel bound as in that argument. Minkowski over dyads in the global positive norm is therefore legitimate. The same maximal bin degree × total label count applies to the off-diagonal, now multiplied by \(T_f\), not \(T_fJ_0\). Use the radius/modulus form of (2) also for translated cyclic arcs; its real phase has modulus one and there is no loss of an \(\ell=0\) term.

More explicitly, relative to the global natural baseline
\[
       T_f J_0\, (H_\ell/M)\, (SL)^2 ,
\]
each angular square costs
\[
  O_*\left( \frac{K^2}{S K_i}
               +\frac{1}{J_0}\sum_{r=1}^6 A^{\rho_r}\right),
\tag{3}
\]
where the \(\rho_r\) are exactly the six correlated exponents (7) of the proper short-arc comparison for the one-wave off-bin count. The displayed diagonal ratio uses \(L_i^2 S K_i/(SL)^2=K^2/(S K_i)\). This is a bound on the whole positive angular norm, proved by its exact Poisson expansion including the signed off-diagonal coefficients. It is not a subtraction of a diagonal from an absolute upper bound. The q height \(KS\) and the normalized arc factor \(H_\ell/M\ll_*1/K\) leave the same factor S; the true fixed spectator sum contributes another S as before. Thus Cauchy of the two genuine norm factors (3) bounds the original two-active proper q-unit \(e=1\) term with that improved raw factor. Both actual active angular scales and signs survive; the high unbalanced scales keep their separate pointwise estimates.

The initial \(1/(aS^3)\) front, inverse-square f tail, and exterior are unchanged. At \(F_0=A^{.1340}\), the true diagonal in (3) already gains \(K/S=1/L\) in raw units. Each of the six other linear exponents of the proper short-arc result now loses \(J_0^{-1/2}\); even the separately checked \(J_0\gg_* A^{.018990}\) gives the worst upper power
\[
         .0665197435897436-.1340/2-.018990/2
              =-.0099752564102564.
\]
This is strict against \(-.0054\) with explicit slack, retaining the original summable \(b^{-3/2}\) or better. Thus both-active proper terms are paid on the full stated Farey range, and the previously stronger \(r\le1,\ q\mid V,\ e=s_{\rm sp}\), and wide angular-scale pieces complete exactly the seven proper spike/mean patterns. Nothing here bounds the literal wide all-three-spike term below its independent higher-f / other legitimate scopes.
