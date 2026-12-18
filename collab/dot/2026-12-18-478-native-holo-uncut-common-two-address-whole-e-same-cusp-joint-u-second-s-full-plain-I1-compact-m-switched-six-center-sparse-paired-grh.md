# #478 six-center clean ordinary H: a sparse paired nonprincipal sector under Dirichlet GRH

Use the [exact six-center comparison and its local cleanup](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-s-full-plain-I1-compact-m-switched-six-center-unit-characters.md), at its ordinary \(B\asymp1\), \(K/S^3,V/(GS^2),M/M_{\rm nat}\gg_*A^{-.001}\), clean \(a=d=d_0=1\) dyads. We estimate the following **selected character-pair sector** of its surviving coprime-j mixed term, under the project's standing Dirichlet GRH. At each fixed actual \(j,k,p,t_2\) and fixed exterior real labels choose at most \(A^{.095000}\) pairs \((\chi,\psi)\), both nonprincipal at their respective primes \(p,t_2\). The choice must be independent of \(\lambda,n_0,r,t_1,x,y\) and all their induced integer data. It need not be a product of two chosen sets. This is a selection in the exact character expansion with its native factor \(1/((p-1)(t_2-1))\); it is not an estimate for selecting Fourier moduli in the earlier raw integral, and it does not bound all pairs.

Write \(t=t_2,\ Q=rp,\ U_h=S^2/H\), and \(Y=1+S\mu_*/J\asymp_* S^4/M\). On these near-top dyads \(S A^{-.001}\ll_*Y\ll_* S A^{.001}\), and set \(X_{\rm addr}=U_h+Y\). Denote by \(\Lambda\asymp_* JS^2/V\) the true ordinary λ aperture. The native absolute budget after the local six-center cleanup has the count units \(J\Lambda YU_h K_k\), with the original external prime measures and h amplitude. The two \(P'\) prime roles are \(p,t\), with \((j,pt)=1\).

## 1. Exact factoring of the pair and of the real test

For the fixed pair, at p the factor is the single
\[
 \chi\bigl((\lambda+\epsilon j\bar k)(n_0-jx)\overline A\bigr)/(p-1)
\]
and at t it is the corresponding \(\psi\) with y. The r and t₁ factors remain respectively \(1_{r\mid V(x)}-1/r\) and \(1_{t_1\mid V(y)}-1/t_1\), \(V(w)=jw-n_0\). The exact color decomposition of distinct prime roles permits independent r and t₁ lists at fixed p,t; all bounded original prime coefficients are retained. No GRH estimate for an arbitrarily weighted prime list will be used.

The full \(h\)-factor, before estimating modes, can be written by the real substitution \(\tau=\epsilon hU_h/(rp)\) as
\[
 H\int a(\tau;r/S,p/S)\,
                  e(-\tau x/U_h)\,e(\tau y/U_h)\,d\tau ,
 \qquad |\tau|\ll_*1 .
\]
The actual Jacobian is \(rp/U_h\asymp H\). The original normalized smooth h weight is unchanged, evaluated at \(\epsilon rp\tau/U_h\). Use the parent's actual smooth extension here; no hard endpoint is inserted in its Fourier integral. In the original signed h support the inequalities \(|h|<r,p\) hold as in the parent. As in the parent, \(\lambda,\mu\) and \(h\) hats admit arbitrary-power tails; using \(A^\eta\) effective apertures for arbitrarily small fixed \(\eta>0\) costs a subpower allowance by fixed-order derivatives. In particular \(|x|\ll_*X_{\rm addr}\), while the original count can still use \(|x-y|\ll_*U_h\).

The remaining real \(m_s,n\) integral has normalized bounded derivatives at ordinary bounded B in the prime ratios and \(y/Y\): its coordinates are \((n_0-jy)M/(jN)\) and \(\lambda V/c\), at their own real scales. Keep \(\lambda,j,k,n_0/j\) as parameters of the smooth separators, and apply the usual Fourier separation in the bounded prime ratios and \(y/Y\), after the actual h substitution. A compact smooth enlargement of the x aperture can similarly be made here, with the true negligible tails subtracted. The coefficients of the separators have absolutely summable fixed polynomial mode weights **uniformly** in the displayed parameters, by sufficiently many fixed real derivatives on these normalized supports. The κ dependence stays polynomial at every such fixed order and is covered by the parent's rapid weight. Consequently, for the appending arithmetic estimate, the r/t₁ weights in each mode are independent of \(\lambda,n_0,x,y\) (with the fixed original mode and \(\tau,p,t\) held); coefficients depending on \(\lambda,n_0/j\) outside the two arithmetic columns can be bounded by their uniform mode suprema. The two address weights have smooth compact profiles at scales \(L_x=X_{\rm addr},L_y=Y\), with real oscillation in normalized coordinates of size at most
\[
 \Omega\ll_* A^{.001}(1+|\text{real mode}|).
\]
Indeed the only explicitly larger oscillation is \(|\tau|L_x/U_h\) or \(|\tau|L_y/U_h\), and \(Y/U_h\ll_*A^{.001}\). We use this cost only in the two address estimates below, not as a change to the original arch or normalization. There is no Fourier removal of an arithmetic W-zero mask; see §3.

## 2. Fixed-character address norm via smooth integers

Put \(g=(A,j)\), \(J_0=j/g\), \(b_0=n_0/g\). Then \(0\le b_0<J_0\), \((A/g,J_0)=1\), and
\[
                   b_0\equiv(A/g)\bar\lambda\pmod{J_0}.
\]
Here \(g\mid n_0\) follows from the raw congruence and \((\lambda,j)=1\). Thus \(b_0\) is a unit modulo \(J_0\). First suppose \(g<A^{.110}\), so \(J_0\gg_*A^{.3287725}\gg S\) on these dyads. In the p-character x column the active \(r\mid V(x)\) is equivalently
\[
           r b=J_0 x-b_0,\qquad r b\equiv-b_0\bmod{J_0},
           \qquad \chi(V(x))=\chi(g)\chi(r b).
\]
This is an exact integer parametrization since the true r is an A-unit and J₀-unit. It retains the true \(x=(rb+b_0)/J_0\). Use a signed b dyad of magnitude \(D\ll_* J_0 L_x/S\). After a smooth dyadic cutoff on b, the remaining x weight is a smooth function of \((r/S)(|b|/D)\), with shift \(b_0/(J_0 L_x)\); its Mellin separation on this compact product has weighted \(L^1\)-norm \(O_*((1+\Omega)^2)\), uniformly in \(b_0/J_0\). To see this, use two integrations by parts in log of the product and integrate against \((1+|\omega|)^{\varepsilon_0}\) with \(\varepsilon_0<1/2\); the two normalized derivatives cost \(O_*((1+\Omega)^2)\). This also handles a negatively signed b dyad, via the fixed character value at \(-1\). The separated Mellin coefficient may depend on \(b_0/J_0\), because its supremum is taken inside the positive norm before the Mellin integral is estimated; the underlying r and b weights of each mode are common to all \(b_0\).

For one such mode expand \(r b\equiv-b_0\bmod{J_0}\) in characters \(\gamma\bmod J_0\). Its counting \(\ell^2\) square over unit \(b_0\) is exactly
\[
 \frac1{\phi(J_0)}\sum_{\gamma\bmod J_0}
 \left|\sum_{r} a_r\chi(r)\gamma(r)\right|^2
 \left|\sum_{b} \rho(b/D)\chi(b)\gamma(b)\right|^2 .
\]
A factor of \(\bar\gamma(-1)\) has no effect. The b weights are truly smooth on signed dyads (with Mellin powers in the separated mode). Each \(\chi\gamma\) is nonprincipal modulo \(pJ_0\), since \(\chi\ne\chi_0\) and \(p\nmid J_0\). Dirichlet GRH and Mellin inversion bound the second sum by \(O_*(\sqrt D)\) with the harmless mode weight \((1+|\omega|)^{\varepsilon_0}\). One may use the primary [Lagarias–Soundararajan, Proposition 5.1](https://arxiv.org/pdf/1102.4911#page=19): the uniform finite Euler product bound gives the corresponding full \(L(s,\chi)\) bound on \(\Re s=1/2+\varepsilon_0\) by convergence from \(\Re s>1\) and locally bounded analytic continuation. An inducing primitive character is still nonprincipal at p; the omitted finite Euler factors cost \((pJ_0)^{o(1)}\), as in the same paper. The Mellin shift of the smooth **unshifted** integer b sum crosses no pole. In the first sum the true r are distinct modulo \(J_0\), so its average square over \(\gamma\) is \(\sum_r|a_r|^2\ll_*S\), with no hypothesis on the phases of \(a_r\). Thus the norm is \(O_*(\sqrt{S D})\) for each mode. Summing signed dyads of b and integrating the mode coefficients gives the active squared norm
\[
               O_*\!\left(J_0 L_x A^{.004}\right).
\]
The \(A^{.004}\) is the square of the two-derivative \(A^{.002}\) loss on this one address; subpower envelopes are implicit.

For the passive r component, \(\sum_r |a_r|/r\ll_*1\). The x weight after the exact h substitution is just a smooth aperture at \(L_x\) times \(e(-\tau x/U_h)\); the remaining real integral has no x argument, so **no additional unbounded x-mode frequency** is used. Complete \(\chi(g(J_0 x-b_0))\) modulo the actual p, with \(J_0\) a p-unit. The complete zero mode vanishes, and the Poisson bound for a smooth x profile \(f\), uniformly in \(b_0\), is
\[
 \frac{L_x}{\sqrt p}\sum_{a\not\equiv 0\ (p)}
       \left|\widehat f\!\left(L_x(a/p+\tau/U_h)\right)\right|.
\]
For \(U_h/p\) larger than twice the uniform \(|\tau|\) bound plus 2, the nonzero shifts satisfy \(|a/p+\tau/U_h|\ge |a|/(2p)\). Since \(L_x\ge U_h\), the resulting Schwartz bound is \(O_*(\sqrt p)\) with arbitrary decay in \(L_x/p\) after this crossover. Otherwise \(U_h\ll_*p\), so \(L_x/p\ll_* A^{.001}\) and \(p/L_x\ll_*1\); the shifted-grid envelope \(O_*(\sqrt p+L_x/\sqrt p)\) has squared size \(O_*(L_x A^{.001})\). This accounts for the literal possible \(U_h/p\) growth up to \(A^{.006855}\), not by assuming \(L_x/p\le A^{.001}\) there. The t₁/y passive mode may have the additional real y frequency; its aperture \(Y/t\) and reciprocal are both \(\ll_*A^{.001}\), so the shifted-grid bound applies uniformly in that frequency and gives squared size \(O_*(Y A^{.001})\). Summing these passive squares over \(b_0\) gives \(O_*(J_0 L_w A^{.001})\) in each address \(w\), admissible above. This uses the actual \(1/r\) or \(1/t_1\), not a unit-density subtraction. Thus both centered address columns have the stated squared bounds independently for every pair. No \(\sqrt{S}\) is silently removed from a prime-weighted sum.

## 3. Pair count, large g, and artificial zeros

At fixed \(j,k,p,t\) the pair list is constant across λ. Bound the two local factors \(\chi(\lambda+\epsilon j\bar k)\), \(\psi(\lambda+\epsilon j\bar k)\) by one **after** forming these address columns. The map \(\lambda\to b_0\) has multiplicity at most \(O_*(1+\Lambda/J_0)\) on the true λ aperture (λ may have either sign and remains a j-unit in the original sum). Cauchy with the two counting norms bounds one pair's λ sum by
\[
      O_*\!\left((\Lambda+J_0)\sqrt{X_{\rm addr}Y}\,A^{.004}\right).
\]
This is only a positive enlargement to all unit \(b_0\) and uses no character estimate on a shifted short λ interval. \(1+J_0/\Lambda\ll_*G\), since \(J_0\le j\) and \(J/\Lambda\asymp_* V/S^2\). The \(1/((p-1)(t-1))\) normalization cancels the two free prime counts in this selected-sector estimate. The true exterior j, k and h factors are unchanged. Relative to the same native \(\Lambda U_hY\) address count, use \(X_{\rm addr}/U_h\ll_*A^{.001}\), \(\sqrt{U_hY}\gg_*S A^{-.0005}\). With room for the fixed separation and aperture slack this gives factor \(O_*(A^{.006}G A^{.095}/S)\), whose worst relative exponent is \(0.006+0.095+0.028250-0.147645=-0.018395\).

If \(g\ge A^{.110}\), use instead the direct count, choosing a divisor \(g\mid A\) and a positive j multiple with true dyadic count \(O_*(J/g)\). One does **not** use Parseval with a short \(J_0\). The total absolute chosen character coefficient across both p,t prime roles is \(O_*(A^{.095})\) from its normalized measure. The r and t₁ centered sums cost only divisor-many powers where \(V(x),V(y)\ne0\), and if either V is zero its nonprincipal character value is exactly zero. The original x−y aperture at fixed y is available. Thus the whole direct branch costs \(O_*(A^{-.015})\) relative to the same native count.

The \(\ell^2\) step with smooth address weights can extend the remaining nonzero-W aperture on the chosen character sector only with the following **own** absolute repayment. An actual integer zero of one \(W_k(w)\) forces the divisor selector \(L\mid Aj\) and fixes that address (on the ordinary box \(j\gg G\), \(L\ne0\), \(\lambda\ne0\)). Use the true k count \(O_*(1)\), not k completion, and the normalized chosen-pair price \(A^{.095}\); unlike the full character set, a selected set need not have a divisor envelope at its own q. The other address retains its true aperture, and V-zero already vanishes. The relative loss for this signed extension is \(O_*(A^{.095}G^{-1}\max(Y^{-1},U_h^{-1}))\), strictly stronger than required; simultaneous W zeros fix both addresses with the same k division. Neither this extension nor the large-g branch borrows the previous full-family cancellation of an arithmetic mask.

These are native strict estimates for the stated **selected actual character pairs** only. The generic pair family at each p,t has size \((p-2)(t-2)\asymp S^2\), and is not covered by this argument.

[Exact varied-modulus Parseval, passive modes, and budget checks](check_478_s_full_plain_I1_compact_m_switched_six_center_sparse_paired_grh.js).
