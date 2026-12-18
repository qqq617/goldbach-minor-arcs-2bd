# Medium affine slope in the same q,R shifted spectator variance

This pays the remaining **same actual q and active product \(R_s=p r\)**, unequal true right-address shift inside the [original q-pooled spectator variance](FirstBoxFactoredEllOriginalSpectatorQPool.md), in the genuine small-left-gcd scope \(g\le A^{.00275}\). It treats both local digit contrasts hitting and shortest slope in the medium regime \(.0437\le\log_A\lambda_1\le.1065\); the [other shift cases](FirstBoxFactoredEllOriginalSpectatorShiftAnnex.md), [very-short regime](FirstBoxFactoredEllOriginalSpectatorVeryShortSlope.md), and [same address](FirstBoxFactoredEllOriginalSpectatorSameAddress.md) are independent already-paid complementary sectors of **this** norm. Endpoints may be taken disjoint, or handled with either adjacent estimate. At the start of the medium proof restore the whole **exact original centered j=0 term** for the same true outer \(q,R_s\) medium selector and the same original left scope. Since j=0 has both contrasts zero it lies in the numerical both-hit selector. The [same-address proof](FirstBoxFactoredEllOriginalSpectatorSameAddress.md) applies to this exact restored piece: its true \(q,R_s\)-only selector can be dropped only after the positive tuple upper bounds (and the prior distinct-/equal-w split is unchanged). After estimating the now-full j-lines below, subtract that exact same-address piece once. In particular do **not** remove a single j=0 point from a smooth k-Poisson line, or separately claim cancellation of nonperiodic artificial digit-zero subterms on it. The result leaves **all generic unequal-q or unequal-active-product terms** open, and does not bound the complete sampled comparison, isolated newspace, or first box.

Keep the same original \(P_s,s,q\), effective left \((g,e,G,J)\) and cap modes, and the actual active product \(R_s\) with true right units. Write \(Q=S/b,\ W=N/g,\ J_0=J/G,\ m=P_s R_s,\ M=be,\ C_w=A'/M\bmod w\), with \(A'=A/g\) a genuine w-unit. All primes in the four slots are above every live \(w,w'\).

## 1. One genuine affine row, and the two exact shifts

Use \(h'=h+P_s j,\ t'=t+qj\) on the actual same q,R addresses. The true numerical hit contrasts are the centered residues \(d_p,d_r\) of \(qj/r\) mod p and \(qj/p\) mod r, with \(|d_p|,|d_r|\ll K\) (or the same allowed subpower cap enlargement). Then
\[
 q j=r d_p+p d_r+\ell R_s,\qquad |\ell|\ll_*1 .
\]
The true lattice \(\Lambda=\{(v,v'):r v+p v'\equiv0\pmod q\}\) has index q since its actual primes are q-units, including composite q. Fix dyadic \(\lambda_1\asymp L\) within the stated medium regime and a shortest vector \((v,v')\), primitive in this lattice. Both entries are nonzero since \(\lambda_1\ll q\), and
\[
 z_0=(r v+p v')/q
\]
is a nonzero integer (\(|v|,|v'|<\min(p,r)\) and the two primes are distinct), \(|z_0|\ll bL\ll W\). The parallel affine lattice rows with direction \((v,v')\) have spacing \(q/\lambda_1\gg K\) on the genuine scale. Therefore for each actual \(\ell\) the digit box meets at most one such row. Its points are \((d_{p,0},d_{r,0})+k(v,v')\), \(k\in\mathbb Z\), and every resulting shift is \(j=j_0+z_0 k\). The basepoint depends only on the actual \(q,R_s,\ell\); neither spectator product nor left modulus is used to choose the row. If empty there is no term. The two supports in the smooth part below force a total k-length \(O(K/L)\). Outside these supports the same smooth expression is zero, so no sharp k-cut needs to be imposed in its Fourier sum; the restored j=0 row, if present, is included in this full line. Each real shifted cap decays to arbitrary order in the effective \(\ell\) tails because \(qj/R_s=\ell+O_*(K/S)\); the exact original shifts can thus be used or truncated with controlled tails.

For each fixed actual q and one active prime, the [shortest-vector AP count](FirstBoxFactoredEllOriginalSpectatorVeryShortSlope.md) gives \(O(bL^2)\) choices for the other: fix \(0<|v|\ll L\), put \(d=(q,v)\), the nonzero \(v'\) is a d-multiple, and the other prime has \(O(Sd/q)\) reps in its class modulo \(q/d\). Thus the number of actual active products on this L-dyad is \(O(bSL^2)\) per fixed q.

For the same-w sector, that same note's **positive** proof applies verbatim throughout this medium range: \(b K^2/S\ll K/L\) with a fixed power margin, and one active prime and both spectator factors are completed on the unchanged shifted real cap. Its relative bound is \(K\sqrt L/(\sqrt b N g)\), at worst \(-.084065\) at \(\log_A L=.1065\) (even the unweighted b-count survives). Below treat **distinct w,w′ only**.

## 2. Exact smooth restoration and finite Fourier saturation

The shifted local \(D_p(d)\overline{D_p(d+d_p)}\) is first split into its two genuine digit factors and terms containing at least one harmonic local mean. The latter have the disjoint-slot Fourier size from the [parent shift annex](FirstBoxFactoredEllOriginalSpectatorShiftAnnex.md), since each has at most one digit spike multiplied by \(O(K/S)\). Even on both-hit shifts, the other prime allows only \(O_*(bK)\) shifts, after recovering the actual Fourier prime labels. These terms have the previously strict one-hit-size bound. No assume-away of a harmonic factor is needed.

For the genuine spike product replace \(d_p\) by the smooth sampled digit cap with u=0 **restored**, and exactly subtract the missing local rows. At a prime this yields the smooth×smooth product plus corrections supported at \(d=0\) or \(d+d_p=0\) (including the one possible overlap of these zero rows). The combined normalized finite Fourier bound of those correction rows is \(O_*(1/S)\) at **every** frequency. We keep corrections at one or at both primes separate in §4.

On the smooth product the actual additive Fourier coefficient at \(k_p\) is
\[
 \frac{1}{p}\sum_{u\in\mathbb Z}
        \psi_p(u/K)\overline{\psi_p((u+d_{p,0}+kv)/K)}
                        e_p(-k_p u).
\]
All supports are in the one true short representative since \(K\ll p\); no wrapped artificial spike is inserted on this row. This formula smoothly extends in the real k variable, with derivatives on scale \(K/L\). Poisson or summation by parts in its genuinely smooth u variable gives arbitrary decay beyond \(|k_p|_p\lesssim_* S/K\), also after any fixed number of these k derivatives. The same is true at r.

Now use the exact h-Poisson of the [distinct-left same-address proof](FirstBoxFactoredEllOriginalSpectatorSameAddress.md) at each fixed j, retaining the two shifted real caps. For each genuine nonzero unit y at w and y′ at w′, let
\[
 \lambda=A'\overline{M m y}\bmod w,\quad
 \lambda'=A'\overline{M m y'}\bmod w',\quad
 \alpha=P_s\lambda/w\bmod1,\quad
 \alpha'=P_s\lambda'/w'\bmod1 .
\]
The complete frequency f mod m and integer dual \(\nu\) give
\[
 \Delta=q f w w'+m(\lambda w'-\lambda' w)-\nu m w w'.
\]
These are exactly the parent sign conventions. The shifted left factor is \(e(-\alpha' j)\), constant in the h integration. After inserting \(j=j_0+z_0k\), sum k **before absolute values**. Its amplitudes, including the shifted h test \(\widehat F_\tau(-\Delta/(qww'))\), are smooth at length \(K/L\): \(\tau=qj/R_s\) has k-derivative \(qz_0/R_s=O(L/S)\), and the original Schwartz caps give uniform mode envelopes. True Poisson in k thus permits, up to arbitrary-power tails, the simultaneous restrictions
\[
       \|z_0\alpha'\|_{\mathbb T}\ll_* L/K,
                  \qquad |f\bmod p|_p,\ |f\bmod r|_r\ll_*S/K .
\]
The k-sum costs \(O_*(K/L)\) times the original normalized local Fourier sizes. There is no absolute sum across this k-line before the phase restriction. The smooth real factors were all frozen or integrated with rapid envelopes; arbitrary-power tails are bounded with the polynomial sizes of all original variables.

The transfer of this same aperture to the other left unit is exact, not a new independence assumption. In fact
\[
 z_0(\alpha-\alpha')
 \equiv \frac{z_0\Delta}{R_s w w'}-\frac{q z_0 f}{R_s}\pmod 1,
 \qquad \frac{q z_0 f}{R_s}
       \equiv \frac{v(f\bmod p)}p+\frac{v'(f\bmod r)}r\pmod1 .
\]
The first relation is the displayed integer \(\Delta\) divided by \(R_s w w'\); the second uses \(qz_0=rv+pv'\). Since \(|\Delta|\ll_*qww'\) and the two genuine active Fourier bands have width \(S/K\), their right sides are \(O_*(L/K)\) modulo 1. Hence also \(\|z_0\alpha\|_{\mathbb T}\ll_*L/K\). This arithmetic saturation uses the actual CRT orientations; \(\alpha\) and \(\alpha'\) become \(A'\overline{M R_s y}/w\) and \(A'\overline{M R_s y'}/w'\), respectively, modulo 1. In particular these two rare conditions do not depend on the spectator product.

## 3. Rare dual units, gcd weighting, and the actual Δ aperture

The original nonzero n₀ dyad on \(J_0=J/G\), with its original smooth left arch, is Poisson-summed in n₀ exactly as in the same-address proof. Up to arbitrary-power smooth tails choose the genuine unit representatives \(|y|\ll_*H_y=W/J_0\), with amplitude \(O_*(J_0)\) on each side. There is no zero dual unit reinserted. For fixed \(q,R_s,z_0\), let \(Y_w\) be these y-units satisfying the genuine rare aperture \(|A'z_0\overline{M R_s y}|_w\ll_*w L/K\). Smooth majorants of the two intervals on the w circle, additive Fourier, and the standard complete Kloosterman bound give
\[
             \#Y_w\ll_* \frac{W L}{J_0 K}+\sqrt{W(w,z_0)} .
\]
For clarity, the zero-zero Fourier term is \(O_*(H_y L/K)\). Terms with nonzero first frequency u use \((u,v z_0,w)^{1/2}\le(u,w)^{1/2}\); the normalized smooth interval Fourier coefficients have weighted nonzero sum \(O_*(1)\), by divisor expansion and the actual nonzero multiples of each divisor. At u=0 and nonzero v use \((v z_0,w)\le(v,w)(z_0,w)\) and the same weighted bound in v. This works for composite w, with \(A',M,R_s\) actual units; no prime-level inverse assumption is made.

At fixed divisor c of w, write \(w=c d\) only for this count. Then
\[
 \sum_{\substack{w\asymp W\\c\mid w}}\#Y_w
   \ll_* \frac W c
       \left(\frac{W L}{J_0 K}+\sqrt{W(c,z_0)}\right),
\]
since \((c d,z_0)\le(c,z_0)(d,z_0)\) and the normalized divisor-average of \(\sqrt{(d,z_0)}\) on its true d range is subpower. In the two-w sum, \((w,w')\le \sum_{c\mid w,w'} c\) and \(\sum_{c\ll W}(c,z_0)/c\ll_*1\). Therefore
\[
 J_0^2\sum_{w,w'\asymp W}(w,w')\#Y_w\#Y_{w'}
          \ll_* W^4(L/K)^2 .
\]
Here \(W L/(J_0 K)\) dominates \(\sqrt W\) on the stated true small-g medium box: the exponent of \(\sqrt W L/(J_0 K)\) is at least \(1-1.5z_{\log}-2\sigma-\tfrac12\log_Ag+.0437\ge .006880\), using \(J_0\ll_* F,\ K\ll H\). Thus the z₀-dependent error was integrated with the actual gcd weight, not bounded by its largest possible value.

At fixed active \(R_s\), actual \(q,w,w',y,y'\), the \(\Delta\)'s lie in the same two m-free left residue classes as in the parent, on one AP of step \(ww'/d_1\) if compatible, \(d_1=(w,w')\). Their effective interval \(|\Delta|\ll_* qww'\) has \(O_*(q d_1)\) such candidates. At **either true active p** the Fourier residue \(f_p=f\bmod p\) is determined by \(\Delta\equiv qww'f_p\pmod p\), and as \(\Delta\) advances along the entire AP, \(f_p\) advances by \(\overline{q d_1}\bmod p\). This is a unit because q is a true p-unit and \(d_1\) divides w below p; no invertibility of q at w or w′ is needed. Thus the short \(S/K\) Fourier band at a smooth active p gives at most
\[
                  O_*\bigl((1+q d_1/S)S/K\bigr)
                     \ll_* (b/K)q d_1
\]
actual \(\Delta\)'s. This count happens **after fixing the actual active product**, not along a sample with changing p. At the two spectator primes retain the previous nonzero divisor carriers \(\Delta-qww'f_p\): at least one modulus fails to divide the other since \(w\ne w'\). Each true spectator Fourier/prime sum costs \(A^{o(1)}\), and all the preceding rare conditions and active information are independent of that spectator aggregation.

Combining in the actual weighted variance: relative to the distinct-w same-address bound \(P^2W^2 Q S^4/e^2\), the active product count \(b S L^2\), its Fourier sizes \((K/S)^2\), the k length \(K/L\), the two-sided rare factor \((L/K)^2\) and the \(\Delta\) improvement \(b/K\) yield the variance multiplier
\[
           (b S L^2)(K/S)^2(K/L)(L/K)^2(b/K)=b^2 L^3/S .
\]
The q range is summed once, in the base \(Q\) and actual \(\Delta\) count, not duplicated by the affine-row selection. With the actual pooled-q Cauchy front and unchanged normalization the relative cost is
\[
                   \ll_* \frac{L^{3/2}}{\sqrt b\,e g\,F K},
\]
worst exponent \(3(.1065)/2-f-\sigma/2\le-.017535\) using \(K\ge\sqrt S\).

## 4. Exact digit-zero correction terms have a different bound

For each p restore the zero digit by \(\tilde d_p=d_p+\psi_p(0)1_{v=0}\). The product \(d_p(v)\overline{d_p(v+\delta_p)}\) equals the smooth product
\(\tilde d_p(v)\overline{\tilde d_p(v+\delta_p)}\) minus the two local rows at \(v=0\) and \(v+\delta_p=0\) with their exact weights, plus the intersection at both zero. Each single-row correction or their sum has normalized Fourier coefficient \(O(1/S)\) at **every** frequency. This includes \(\delta_p=0\) and does not treat the restored zero as a true digit. We do not use a signed k-sum or rare-y density on these corrections.

With exactly one active prime replaced by such a correction, the other true smooth-spike factor still has the local \(S/K\) Fourier band, and hence the same actual \(\Delta\) improvement \(b/K\) on its AP. The genuine j count on the affine row is \(O_*(K/L)\); its support tails are handled as before. The multiplier on the distinct-w same-address variance is at most
\[
                  (b S L^2)(K/S^2)(K/L)(b/K)
                        =b^2 K L/S .
\]
Both orientations are included. With both factors replaced by correction rows there is no short local Fourier band needed: the multiplier is \((b S L^2)S^{-2}(K/L)=b K L/S\). Thus the two relative bounds are respectively
\[
         \ll_* \frac{\sqrt{L/K}}{\sqrt b\,e g F},\qquad
         \ll_* \frac{\sqrt{L/K}}{b\,e g F}.
\]
They are at most \(A^{-.0490625+o(1)}\) before b factors, from \(f\ge.027340\) and \(K\ge A^{.149945}\). These correction estimates are separate from the smooth×smooth saturation and contain the actual local intersection signs.

Every unweighted b shell sum remains strict (the \(\sqrt b\) denominators cost at most \(A^{.0027}\)); the original harmonic linear use is stricter. Together with the stated earlier disjoint comparisons this pays the entire same-q, same-active-product portion of **this genuine small-g sampled variance**, including same and unequal left moduli. Nothing here is an estimate of unequal q/R, an isolated spectral piece, or the whole pointwise claim.

[Finite affine, actual Δ saturation, and strict corner checks](check_first_box_ell_original_spectator_medium_slope.js).
