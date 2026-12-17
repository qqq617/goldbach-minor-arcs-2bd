# First-box 56: remove both marked OUTPUT principal terms of the sampled m variance

This is an independent refinement of [the doubly centered physical m variance](2026-12-17-first-box-physical-marked-variance.md). It pays the two true conditional means of the **squared wave**, including their actual intersection, on the sampled original \(m\)-rows. The resulting signed residual has output characters nonprincipal at both marked primes and its \(m\)-Poisson index is nonzero at each mark by exact local cancellation. It does not assert a bound on that remaining distinct-prime covariance or transfer any old digit-band or row-gcd mask.

## 1. Exact conditional Parseval on the true output fibers

Use the notation \(G,G^\circ,\|\cdot\|_{\rm phys}\) of the physical variance note, retaining the actual original \(w(\ell/P)\psi(m/M)\ge0\). Write \(\ell=D_5P_0j_0\) with both actual distinct marked primes, \(\ell\) coprime to \(A\), and \(j_0\) their coprime complement. The sampled row is \(t=A\bar m\pmod\ell\) on \((m,\ell)=1\). For the output means let \(P_b\) average the complete \(b\)-unit coordinate holding \(t_v\pmod{v}\) fixed, \(v=\ell/b\), for \(b=D_5,P_0,D_5P_0\). It is applied now to the nonnegative function \(|G^\circ_{\ell,m}(t)|^2\).

For a character \(\chi\bmod b\), let \(\Pi_\chi\) be its exact unit-fiber projection on the **wave**, normalized by
\[
 (\Pi_\chi G)(t)=
        \frac{\chi(t_b)}{\varphi(b)}
                \sum_{x\bmod b}^{*}\overline{\chi(x)}G(x,t_v).
\]
At fixed \(\ell,m,t_v\), conditional Parseval applies on this whole finite unit fiber **before** evaluation at the other sampled unit coordinate. For a single mark \(b\), letting \(h\) be the opposite true mark,
\[
 (P_b |G^\circ|^2)(t)
       =\sum_{\chi\bmod b,\ \chi\ne1}
              \left|\Pi_\chi (I-P_h)G(t)\right|^2 .
 \tag{1}
\]
The modulus of each right-side term is independent of the \(t_b\) representative. For \(b=D_5P_0\), the analogous equality is the direct sum over tensor characters with both local components nonprincipal, and there is no remaining \(I-P_h\). These are identities with true \(\varphi(b)\) normalization and the unchanged \(j_0\) fiber, even when \(j_0\) is composite. At no point is a projection taken to be a contraction in the sampled physical norm.

We bound (1) by separately controlling the \(\Pi_\chi G\) and \(\Pi_\chi P_hG\) direct sums, using the positive triangle inequality on the actual \((\ell,m,\chi)\) norm. In the second, the opposite mark simply enlarges the projected factor from \(b\) to \(b h\) with its principal character; this is an allowed subfamily of nonprincipal product characters. This will be covered independently in the reduced modulus \(j_0\), rather than inferred from either one-factor output estimate.

## 2. Exact twisted reduced wave before dropping a unit condition

For any nonprincipal \(\chi\bmod b\), the constant original center of \(G\) is killed by \(\Pi_\chi\). Its true term, at \(t=A\bar m\bmod\ell\), is
\[
 \frac{\chi(t_b)}{\varphi(b)}
   \sum_{u,p}\alpha_u\overline{\chi(u)}\beta_p\,
         1_{u\equiv A\bar m\;(v)}1_{p\mid A-mu}.
\]
With \(\alpha^\chi_u=\alpha_u\bar\chi(u)\), replace the numerator by the ordinary reduced centered wave \(\mathcal G^\chi_{v,m}\) of the physical variance note. The added term is exactly
\[
  C^\chi_{v,m}=\frac1{\varphi(v)}
       \left(\sum_{u}\alpha_u\bar\chi(u)\right)
       \sum_p\frac{\beta_p 1_{(m,p)=1}}{\varphi(p)}
\]
on the then sampled \((m,v)=1\). Its full direct-sum cost divided by \(MN^2/P\) is \(\ll A^\epsilon B/N\) for \(b\asymp B,v\asymp R=P/B\): use the actual prime Dirichlet-GRH bound \(\left|\sum_u\alpha_u\bar\chi(u)\right|\ll A^\epsilon\sqrt N\), and count \(O(B)\) factors, \(O(B)\) characters, \(O(R)\) reduced moduli with \(\varphi(b)^{-2}\ll B^{-2}\). This saves even at \(B=D_5P_0\), whose exponent is at most \(.26256\). The earlier weights on actual left prime intervals are required here.

Since \(|\chi(t_b)|=1\), the relevant remaining bound is for
\[
 \sum_{b,v}\frac{1}{\varphi(b)^2}
         \sum_{\chi\ne1}\sum_m \psi(m/M)|\mathcal G^\chi_{v,m}|^2,
 \tag{2}
\]
on the actual reduced ranges. To obtain (2) from the sampled norm, we **drop \((m,b)=1\) only after the sum of positive reduced squares has been formed**. The numerator on the input side was evaluated on the true \((m,\ell)=1\), and the reduced centered wave itself vanishes if \(m\) is nonunit at \(v\). Thus there is no separate \(m=bm'\) exclusion or corresponding enlarged projective level in (2). If one instead retained that exclusion, it would be a different signed decomposition. The \(v\) gates can be kept as genuine containing predicates independent of \(\chi\); the physical weights are the original nonnegative ones. The tensor product subfamilies at \(b=D_5P_0\), including one principal local component for the auxiliary \(P_h\) wave, are also bounded by (2).

## 3. Reduced variance with the full direct sum

Re-use the explicit complete, mixed, and true-diagonal estimates of §2 of [the physical variance note](2026-12-17-first-box-physical-marked-variance.md), now for the genuine weights \(\alpha_u^\chi\). A nonprincipal character modulo the actual reduced \(v\) multiplied by \(\chi\) is still nonprincipal because \((b,v)=1\); (in fact here \(\chi\ne1\)). Thus the complete GRH estimate holds uniformly in every \(\chi\). The other complete, mixed, and diagonal estimates are uniform in the bounded-log weights and their original units unchanged by the twist. In normalization \(MN^2/R\), their ratios per \(\chi\) were bounded by \(R/N,\ 1/S,\ H_R/S,\ 1/M\), where \(H_R=R S^2/M\). Upon summing at most \(O(B)\) modes for each of \(O(B)\) factors with \(\varphi(b)^{-2}\ll B^{-2}\) and normalizing by \(MN^2/P\), the four corresponding ratios are
\[
                   P/N,\quad B/S,\quad H/S,\quad B/M .
\]
All have fixed negative exponents on these ranges: in particular \(B/S\ll A^{-.03733+o(1)}\) for the product of the two marks. The matching true same-\(p\) and same-\(u\) terms are included in this uniform diagonal accounting, independently of the Fourier twist.

For \(b=D_5\), \(v=e\) and \(H_R\ll A^{-.04708+o(1)}\). For \(b=D_5P_0\), \(v=j_0\), \(H_R\ll A^{-.10696+o(1)}\). The remaining true distinct-\(p,u\) class mod \(vpr\) in **unrestricted** \(m\) therefore has arbitrary-power small nonzero Poisson tail, uniformly in every \(\chi\). This proves (2) small at those choices, including the auxiliary \(P_h\) wave and the simultaneous output intersection. No new digit of length one is introduced to replace the absent long digit when \(H_R<1\).

For \(b=P_0\), \(v=D_5j_0\) and there is a genuine digit \(H_R\asymp H/B\); here sum **the actual complete set of nonprincipal \(\chi\)** before bounding the remaining distinct true nonzero terms. Its exact coefficient for fixed \(u,d\) is
\[
 \frac1{(b-1)^2}\sum_{\chi\ne1}\overline{\chi(u)}\chi(d)
            =\frac{1_{u\equiv d\;(b)}}{b-1}
                               -\frac1{(b-1)^2}.
 \tag{3}
\]
If an auxiliary product character set rather than the whole set is used, it was already covered in the \(j_0\) small-digit proof, and (3) is not assumed for it.

Both terms of (3) in the true distinct residual also have \(u\equiv d\pmod v\) from the actual \(m\)-hits. Write \(u-d=v g'\) in the chosen original orientation. At level \(c=ur\), the phase projects to \(x=A g'/d\pmod c\) with the ordinary reduced arch of digit length \(H_R\). This is the exact unrestricted-\(m\) projective phase of the physical variance note. Once \(M/(P S^2)\) is extracted instead of \(M/(R S^2)\), the two bounds are as follows.

* The first term in (3) has outside weight \(O(1)\), since \(P/R\asymp B\). Here \(b\mid u-d\) and \(v\mid u-d\) on the true original nonzero difference, so the forward row count is divisor-level times \(N^2S\). At a projective image recover \(u,r\), the reduced rational \(g'/d\) and hence \(v\) as previously; \(b\mid u-d\) is again divisor-level. Apply the full right #516 moment with digit \(H_R\).
* The second term has weight \(O(B^{-1})\) under the same normalization, forward count \(O_\epsilon(A^\epsilon B N^2S)\), and inverse multiplicity \(O_\epsilon(A^\epsilon B)\) since \(b\) is free after \(v,d,g'\) are recovered. Its Hölder product of lift factors is \(B^{-1}B^{3/4}B^{1/4}=1\). The same #516 estimate applies, not an enlarged \(bur\) level, because here the original positive enlargement already dropped \((m,b)=1\) in (2).

Both limbs give relative bound \((H_R^2/S+H_R^2/N)^{1/4}\ll A^{-.026085+\epsilon}\) for the nonzero contribution to (2), with the original \(MN^2/P\) supplied by \(M/(P S^2)\). This is a statement about the signed reduced second-moment expansion inside the original physical positive output estimate, not about a digit-band covariance. The projective proof and scales are the audited reduced \(P_0\) ones of the physical variance note. This finishes the \(P_0\) principal-output contribution and all auxiliary estimates in (1).

## 4. Exact remaining output-projected wave

Let \(B^\circ=|G^\circ|^2\) as a finite function of the true \(\ell\)-unit label at each \(m,\ell\). Each \(P_{D_5}B^\circ,P_{P_0}B^\circ,P_{D_5}P_{P_0}B^\circ\) is nonnegative and now has an independent power-small sum on the original physical sampled rows. The exact inclusion identity therefore permits replacing \(B^\circ\) in the physical variance by
\[
                  (I-P_{D_5})(I-P_{P_0})B^\circ .
\]
This last function can have either sign; the comparison is a signed linear average. Its complete \(m\)-mean is zero on the true unit coordinates after the p/r constraints for distinct right primes, and the original diagonals can still be paid at divisor level. An explicit form explains the surviving digit gate. At a true mark \(s\), use \(K_{s,u}(t)=1_{t\equiv u\;(s)}-1/(s-1)\) on units. The output-projected **product** multiplier is
\[
 \begin{aligned}
 J_{s;u,d}(t)
   &=(I-P_s)(K_{s,u}K_{s,d})(t)\\
   &= 1_{u\equiv d\;(s)}K_{s,u}(t)
                 -\frac{K_{s,u}(t)+K_{s,d}(t)}{s-1}.
 \end{aligned}                                                     \tag{4}
\]
Extend \(J_{s;u,d}(A\bar m)\) by zero at nonunit \(m\bmod s\). Its complete additive Fourier coefficient at zero is exactly zero: inversion permutes the true units and (4) has complete unit mean zero. The remaining \(j_0,p,r\) progression (if it exists for the two \(j_0\) labels) is independent in the CRT. Thus when Poisson is applied to these new actual signed centered output terms, any digit divisible by either true mark has one zero local Fourier argument and vanishes **exactly**, not by a previously proved row-gcd mask. The remaining marked additive coefficients for a nonzero \(s\)-index are explicitly combinations of \(s^{-1}(e_s(\pm k A\bar u/\text{cofactor})+1/(s-1))\) and the corresponding \(d\) expression. They must retain both physical AP dependencies.

For the last same-\(u\) or same-\(p\) actual diagonal one can use \(|J_{s;u,u}(t)|\ll 1_{t\equiv u\;(s)}+1/s\) directly; p/r true hits force \(p,r\mid A-mu\ne0\), and same \(p=r\) forces \(u=d\) because the true prime \(p>N\). Each \(s\)-hit gives only divisors of \(A-mu\) and each \(1/s\) branch sums at most a bounded dyadic harmonic weight; \(j_0\mid A-mu\) is also an actual divisor. This costs \(A^\epsilon MN\) with the same normalization. Thus the genuine nonzero, doubly marked **output-active** distinct covariance is the remaining comparison. No estimate for its mixed output characters or dense additive digit phase is claimed here, and no old signed digit-band intersection is moved through the two output projections.

[Exact conditional Parseval, local output centered factors, and rational checks](check-first-box-physical-output-principal.py).
