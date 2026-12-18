# Native pivot: the true nonzero additive conductors through \(A^{.225}\)

**Scope.** Work only on the exact physical comparator and subsequent affine continuation in [uniform pivot], i.e. the four-distinct, true determinant-right-unit, central same-\(a\), \(d_u=h=1\) even holomorphic short-clock piece. The original physical \(L_0\) error, unit-hole surgery (including the literal \(z\) gate), small outer dyads and the \(f>A^{.005}\) physical tail are paid there, before the additive expansion. This note treats an actual subfamily of that expansion, not a cut in the old h-space or a proof of all high conductors.

## 1. Exact grouped projection and the full returned phase

Use the notation of [uniform pivot]:
\[
 u v_0+bz_0=T,\quad T=\sigma A/f,\quad v=fv_0,\quad z=fz_0,\quad
 n=b+du,\quad m=-b+sfv_0,\quad d=ag'\ne0,
\]
\[
 Q_R=p_1p_3p_4,\quad
 \Pi_{p_i}(x)=1_{p_i\mid x}-1/p_i,\quad
 \mathcal P=\Pi_{p_1}(n)\Pi_{p_4}(m)\Pi_{p_3}(nm-\sigma A ds).
\]
Thus the full fourth factor is \(\Pi_{p_2}(b)\). The fixed \(f\mid A\) is at most \(A^{.005}\). The fixed signed \(s\) and \(d\) are the original lists, \(0<|s|\ll_*J,\ 0<|d|\ll_* F,\ d/a\) on its genuine \(G\)-list. The right-unit determinant makes \((A d s,p_1p_2p_3p_4)=1\); \(f\) is also a unit there. The previous paid \(b\)-prime removals give \((b,Q_R)=1\). In particular \((\ell,Q_R)=1\) for every actual additive conductor \(\ell\mid |b|\); this is not an extra discarded conductor class.

Fix a signed smooth \(b\)-dyad with \(b_*\asymp |b|\), \(NJA^{-.001}\ll_* b_*\ll_* NJ\). The selected part of the exact additive expansion of the base indicator is
\[
 \frac{1}{|b|}\sum_{\substack{\ell\mid b\\1<\ell\le L}}c_\ell(u v_0-T),
 \qquad L=A^{.225},\qquad
 c_\ell(x)=\sum_{\rho\bmod\ell}^{*}e_\ell(\rho x).
 \tag{1}
\]
This is precisely the sum of the nonzero base frequencies with reduced additive conductor at most \(L\), for both signs of \(b\). Keep all actual modulus and prime weights. The proof uses a smooth rectangle extension of (1) only after the fake-row ledger in §4. We may fix each original separated real mode independently. The genuine remaining real weight is the smooth polynomial continuation of the physical j- and clock windows, with the compensated \(L_0\) removed before (1); it is not an arbitrary function of the changed modulus. In the \(u,v_0,\beta\) directions below it has normalized derivative costs \(O_*(A^{.003k})\) at total order \(k\), on widths \(\mathcal U=BJ,\ \mathcal V=N/f\) and the true fixed-\(b_*\) \(\beta\)-width. Indeed the derivatives of \(z=(\sigma A-fuv_0)/b\) on those scaled windows cost \(O_*(B A^{.001})\); the \(U=v-dz\) cutoff can additionally lose \(A^{.001}\). The other continued clock, \(y' = z s+u\), has normalized original width \(BJ\), and \(|s|\ll_*J,\ |d|\ll_*F\); the lower \(v\) cutoff loses at most \(A^{.0003}\). On each fixed \(b_*\)-dyad, normalized \(\beta\)-derivatives of \(1/|b|\) cost \(O_k(1/|b|)\). Prime coefficient/color restrictions and the actual independent \(d,s\) gates remain fixed during these transforms.

Split \(\Pi_{p_2}(b)\) explicitly. If \(p_2\nmid\ell\), its active branch has \(b=\ell p_2\beta\), and its harmonic \(-1/p_2\) uses \(b=\ell\beta\). If \(p_2\mid\ell\), then \(b=\ell\beta\) and this factor is \(1-1/p_2\). Write \(b=\ell c\beta\), where \(c=p_2\) in the first active branch and \(c=1\) otherwise. The true nonzero signed \(\beta\)-width is \(\mathcal B=b_*/(\ell c)\), not \(b_*/\ell\) in the first active branch.

Complete \(u,v_0\) simultaneously by Euclidean Poisson in their actual individual periods \(\ell p_1p_3,\ell p_4p_3\). Use normalized finite Fourier coefficients with negative sign in both inputs and ordinary \(\widehat\Phi\) of the smooth weight. Thus the two ordinary Poisson multipliers are **\(\mathcal U\mathcal V\)** on normalized finite coefficients, not that quantity divided by either period. After negligible tails the signed modes satisfy
\[
 0<|h_u|\ll_* A^{.004}\ell D^2/\mathcal U,\qquad
 0<|h_v|\ll_* A^{.004}\ell D^2/\mathcal V.
 \tag{2}
\]
There are no zero seeds: the \(p_1\)-center is zero at \(p_1\mid h_u\), the \(p_4\)-center at \(p_4\mid h_v\). If an aperture is below one it admits no nonzero integer rather than costing an additive \(1\). The chosen apertures have slack beyond the stated derivative budget throughout; all tails in this note may be made smaller than any prescribed power before summing the polynomially many outer records.

For \(R_\ell(x,y)=c_\ell(xy-T)/\ell\), its normalized finite transform is exactly
\[
 \widehat R_\ell(k,l)=\ell^{-2}
 \sum_{\rho\bmod\ell}^{*}e_\ell(-\rho T-k l\,\overline\rho),
 \tag{3}
\]
by summing y first. Its size is \(O_*(\ell^{-3/2}\sqrt{(T,\ell)})\) by the ordinary Weil–Estermann bound, including prime powers and possible \(T\)-nonunits. The CRT frequencies here are \(k=h_u\overline{p_1p_3}\) and \(l=h_v\overline{p_4p_3}\) modulo \(\ell\). Formula (1) supplies exactly the further scalar \(\ell/|b|\).

At \(p_1\) the finite coefficient is \(p_1^{-1}e_{p_1}(b k_1/d)\) at \(k_1=h_u\overline{\ell p_3}\not\equiv0\), zero otherwise. At \(p_4\) it is \(p_4^{-1}e_{p_4}(-b l_4/(s f))\) at \(l_4=h_v\overline{\ell p_3}\not\equiv0\), zero otherwise. At \(p_3\) put \(x=b+du,\ y=-b+sfv_0\). The local test is the genuine \(xy=\sigma A d s\) centered hyperbola. Its complete normalized Fourier coefficient is \(O(p_3^{-3/2})\) uniformly in both input modes: it is the normalized Kloosterman off \((0,0)\), and \(-p_3^{-2}\) at \((0,0)\). Its extra displacement phase is \(e_{p_3}(b k_3/d-b l_3/(s f))\), with \(k_3=h_u\overline{\ell p_1},\ l_3=h_v\overline{\ell p_4}\). No other finite coefficient depends on \(\beta\). **All three** displacements combine to
\[
 e_{Q_R}\!\left(\beta c\,\mathcal D\,\overline{d s f}\right),
       \qquad \mathcal D=s f p_4 h_u-d p_1 h_v .
 \tag{4}
\]
This is a single phase modulo \(p_1p_3p_4\), not modulo \(p_3\) alone; retaining the p₁ and p₄ residue frequencies is essential. The identity follows by combining the u-phase modulo \(p_1p_3\) and the v-phase modulo \(p_3p_4\) and cancelling the \(\ell\) in \(b=\ell c\beta\), permissible since \((\ell,Q_R)=1\). This proves (4) for both sign conventions consistently with (2) and (3).

## 2. Real signed beta and nonzero readback

The unit gate on \(b\) is exactly \((\beta,Q_R)=1\), since \(\ell c\) is a \(Q_R\)-unit. Use its literal Möbius expansion over \(j\mid Q_R\). The \(j>1\) pieces may be estimated absolutely: each has \(O_*(\mathcal B/j)\) nonzero \(\beta\)'s if nonempty, and hence gains \(O_*(D^{-1})\). This holds at the endpoint too: for a nonzero actual multiple in a length-\(O_*(\mathcal B)\) signed dyad one necessarily has \(j\ll_*\mathcal B\), and the elementary endpoint \(1\) is then absorbed. There is no analytic assertion that these phases independently average to zero.

On \(j=1\) complete the full \(\beta\) sum with its smooth signed profile. Its exact Poisson prefactor is \(\mathcal B\), and the remaining integer readback satisfies
\[
 |\nu|\ll_* A^{.004}Q_R/\mathcal B,\qquad
 \nu d s f\equiv c\mathcal D\pmod {Q_R}.
 \tag{5}
\]
This step may use the same fixed Fourier transforms already arising in (2), not a later arbitrary sharp dual slice; they are smooth in \(\beta/\mathcal B\) by the stated uniform derivatives at fixed \(h_u,h_v\). In particular there is no division by \(Q_R\) in the prefactor. The minimum exact gap \(\log_A\mathcal B-\log_A D-.004\) is \(+.007440\) after the lowest b/beta dyad and the larger \(c=p_2\) choice. Reducing (5) modulo \(p_1p_4\) gives
\[
       \nu d\equiv c p_4 h_u\pmod {p_1},\qquad
       \nu s f\equiv -c p_1 h_v\pmod {p_4}.
 \tag{6}
\]
These fix a single signed integer \(\nu\) in its common aperture once \(p_1,p_4,h_u,h_v,\ell,c,s,d,f\) are fixed, independently of \(p_3\). Indeed the aperture bounded by the uniform dyadic envelope has diameter \(o(p_1p_4)\). In particular \(\nu=0\) does not pass the centered \(p_1\) check. So, if the **integer**
\[
             \mathcal E=\nu d s f-c\mathcal D
\]
is nonzero, read the true \(p_3\) from \(\mathcal E\) with divisor multiplicity. This incurs no new sum over \(\nu\).

If \(\mathcal E=0\), do not apply a divisor bound to it. The equality forces
\[
     |s f|/(s f,d)\mid h_v .
\]
Here \(c\) and \(p_1\) are units modulo \(s f\) by the original \(s\) unit at both and \(f\mid A\) unit at the right primes. The signed \(h_v\) is nonzero by the genuine \(p_4\) center, giving the full count \(O_*(H_v(s f,d)/|s f|)\), without an endpoint \(1\), where \(H_v\) is the true second aperture in (2). The possible \(\nu\) still has multiplicity at most one. Sum this bound over the actual signed \(s\) list (or upper bound by all \(0<|s|\ll_*J\)): its factor is at most \(O_*(F/f)\) rather than \(J\), since \((s f,d)\le |d|\ll_* F\) and the harmonic sum in \(s\) is logarithmic. This is an independent treatment of the exact zero carrier, and uses no apparent recovery of \(p_3\) there.

## 3. Common normalization

After (2), (3), (4), and before the \(h\)-counts, the coefficient size for each pair of dual modes at fixed \(\beta\) is bounded by
\[
 O_*\!\left(\frac{\mathcal U\mathcal V}{b_*D^{7/2}\sqrt{\ell}}\sqrt{(T,\ell)}\right).
\]
Thus counting (2) and restoring the true \(\mathcal B\) amplitude from either the \(\beta\)-sum or (5) gives, for fixed \(\ell,p_i,s,d,f\),
\[
  O_*\!\left(A^{.008}\frac{\sqrt{\ell D}}{c}\sqrt{(T,\ell)}\right).
 \tag{7}
\]
For the harmonic case \(p_2\nmid\ell\) the scalar \(1/p_2\) comes from its factor rather than \(c\), with precisely the same final cost in (7). For \(p_2\mid\ell\), write \(\ell=p_2 q\) including \(\ell\) with higher \(p_2\)-power; \((T,\ell)=(T,q)\), since \(p_2\nmid A\). Use
\[
 \sum_{n\le x}\sqrt n\sqrt{(T,n)}
 \ \ll_*\ x^{3/2},
\]
by opening \(e\mid(T,n)\) and counting nonzero multiples \(n/e\) with \(e\le x\).

If \(p_2\nmid\ell\) there are effectively three rather than four free prime factors in the absolute sum via its \(1/p_2\). In the nonzero case (5) removes another prime choice \(p_3\); in the \(j>1\) case there is instead one \(D^{-1}\) from the actual \(\beta\)-density. In the \(p_2\mid\ell\) case all \(p_2\)'s remain free but the \(q\)-sum extends only to \(L/D\); \(\sqrt{\ell D}\ll_*D\sqrt q\). Thus both kinds give the identical bound
\[
 O_*(GJ\,A^{.008}D^{5/2}L^{3/2})
\]
after the actual \(s,d\) sums. For \(\mathcal E=0\) pay the extra \(D\) (no recovery) and the actual \(s\) saving \(F/J\), giving \(O_*(GF\,A^{.008}D^{7/2}L^{3/2})\). The separately fixed \(f\mid A\), smooth modes, signs and dyads cost only soft factors. Relative to the exact physical critical mass \(BNGJ^2\asymp_*AGJ\) these give worst closed-frame exponents \(-.154350\) and \(-.134090\). This uses the whole critical mass as a normalizer, not separate equal savings on arbitrary short-\(s\) subsectors.

## 4. Fake rows used only for this projection

Before Poisson restore the discarded divisor loci \(U\mid A\) or \(v=fv_0\mid A\) in the selected (1) only, using its prescribed polynomial-tested extension and the same windows. The top nonzero \(v\) and lower \(U\) cutoffs remain smooth. For this absolute error, (1) is trivially \(O_*(L/|b|)\) at each possibly fake row by the actual divisor count of \(|b|\). At fixed \(b\ne0\) the \(p_2\)-slot sums with divisor/harmonic mass \(O_*(1)\); on each of the other slots, an active **nonzero integer** carrier gives divisor-level mass and a vanishing integer carrier may instead cost \(D\). No prime recovery is asserted from a merely notional division by a nonintegral \(A_2\).

* If \(v\mid A\), there are divisor-many such \(v\) at fixed \(f\). When \(m=-b+s v\ne0\), the potentially zero affine tests in \(u\) are \(n\) and \(n m-\sigma A ds\), each at one integer at most and not both simultaneously. The weighted count per \(b,s,d,f,v\) before \(L/|b|\) is \(O_*(BJ+D)\). When \(m=0\), \(b=s v\) is **fixed** before any b-sum; the third test is the nonzero right unit \(-\sigma A ds\), and only at \(n=0\) can two slots vanish. The bound is \(O_*(D BJ+D^2)\) at this one b.
* If \(U\mid A\), use \(f v_0(b+d u)=bU+\sigma A d\). For a nonzero RHS, true integer divisor factorization determines \(v_0\) and then u divisor-level for fixed \(b,U,s,d,f\). Here \(n\ne0\), and at most one of \(m,nm-\sigma A ds\) can vanish, costing \(O_*(D)\). For a zero RHS, \(b=-\sigma A d/U\) is **fixed**, if integral in the actual b-dyad; the nonzero \(v_0\) forces \(n=0\) and fixes u. Only one \(v_0\) can give \(m=0\); the third test is a right unit. Thus this exceptional fixed b costs \(O_*(D N/f+D^2)\) before \(L/|b|\).

Sum \(1/|b|\) harmonically in the ordinary fake terms, and retain \(1/|b|\ll_*A^{.001}/(NJ)\) in every exceptional fixed-b term. Relative to \(AGJ\) the worst fake exponent is \(-.184900\); the two fixed-b rows have exact maxima \(-.621400,-.801400\). Overlap of the two excluded divisor sets needs only the sum of these absolute bounds (or their exact union). The selected continued full sum equals the selected physical additive term up to those errors, not by positivity of a signed mask.

Together with the earlier uniform mode, this proves that the exact pivot comparison need only retain the **genuine additive conductors \(\ell>A^{.225}\)**. These may be composite and are not estimated here; the conclusion is only on the amended physical pivot comparator, not on uncompleted or independently selected h-space.

[uniform pivot]: first-box-short-clock-pivot-uniform-mode.md
