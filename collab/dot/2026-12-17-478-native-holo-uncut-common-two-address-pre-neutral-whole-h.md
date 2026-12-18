# #478 pre-neutral whole digit intervals: a sharper internal-divisor bound and the .0368 splice

In the original balanced [widened finite-root signed discrepancy](2026-12-17-478-native-holo-uncut-common-two-address-widen-u.md), keep weight two, unit physical b, formal physical \(d_{\rm phys}=E=1\), initial Hecke divisor one/trivial terminal/no auxiliary, the actual inverse/forward Hecke tags \(\delta b<A^{.002000}\), and the four distinct true prime roles. Here \(d\) is the original internal arithmetic Möbius divisor of \((h_2,W)\). Work on exactly the whole original pre-neutral \(d\) source of [the previous fixed internal divisor estimate](2026-12-17-478-native-holo-uncut-common-two-address-pre-neutral-large-internal-d.md), before any \(\ell,\nu,\Theta\) mask. Keep its genuine signed \(k\ne0\) and original balanced compact envelopes. A true digit selector is now the complete interval \(0<|h|\ll_* H_\flat\), either sign separately or both, or a usual signed dyadic interval of this aperture. One may use a bounded cutoff of uniformly bounded variation instead of the indicator. No claim is made for arbitrary h masks, or for a subset defined by later \(\ell,\nu\) labels.

Summing the actual digit h interval *before* counting its two prime slots gives at fixed original internal d
\[
      |\mathcal E_{d,I}|\ll_* \frac{S W_0 B_\varkappa}{d}, \tag{1}
\]
uniformly through the whole available \(H_\flat\ll S\) aperture. Thus one can pay the whole original pre-neutral arm \(d\ge A^{.003100}\) independently of H. Combined with the separate complete small-d comparisons, this gives the actual original h-slice through \(H=\log_A H_\flat=.036800\) for both \(\delta g_0=1\) and \(\delta g_0>1\). It does not close unmarked large h or the unsliced address energy.

## 1. Where h occurs in the original pre-neutral expression

The [exact u widening §2–4](2026-12-17-478-native-holo-uncut-common-two-address-widen-u.md) first separates common real u modes, which cancel in the corresponding original norm; the only arithmetical u dependence then comes from the two actual digit centers. The paid address-zero profiles are restored in that same full norm before extracting the finite-root discrepancy. After the [whole projective/axis corrections](2026-12-17-478-native-holo-uncut-common-two-address-static-rays.md), the actual h arises solely by Poisson in the completed u row:
\[
 \frac{S}{rs}\sum_{\substack{h\in I\\h\ne0}}
          \widehat{\mathcal W}(hS/(rs))\,e_{rs}(h x_0).
 \tag{2}
\]
Here \(\mathcal W\) is the actual fixed widened real test from the same band-limited construction; its Fourier transform is smooth and compactly supported and the original nonzero h aperture lies within \(O(S)\). In particular there is no extra real phase in h from a later neutral reciprocity or a premature Fourier factor. The bounded real modal coefficients may depend on \((r,s,t_1,t_2,k,h_2,\varkappa,W,J,W',J')\), but at fixed such row they are independent of h. This is the same independence used before f-Poisson in the previous native count, not an assumption on a generic prime matrix. If a smooth dyadic h test is used in (2), its normalized total variation is bounded by the usual single-scale hypothesis. For a sharp interval the two indicators at its endpoints cause only bounded extra variation. The finite-root \(h=0\) term is already absent by the exact discrepancy, so an interval crossing zero is split into two, not reweighted.

## 2. Actual neutral labels first, then the digit prime/h block

Fix the original \(d\mid A_b\) with its true sign \(\mu(d)\) and fix signed k. The arithmetic before neutral Poisson is exactly the one in the prior fixed-d estimate:
\[
       W=d t_1 f,\quad h_2=d h_{20},\quad
       J h_{20}=A_b/d+\varkappa t_1 f,\quad
       J'=J+k\varkappa,\quad W'=W+k h_2 .
\]
Choose \(t_1,\varkappa,f\) before either digit prime, with their true \(O_*(S),O_*(B_\varkappa),O_*(J_0/d)\) sizes. In the last two counts the nonzero integer endpoint is literal. The right side of the factored identity is a \(t_1\)-unit, so recovers signed \(J\) and \(h_{20}\) at divisor cost. Then \(W'/d=t_1 f+k h_{20}\) is a \(t_1\)-unit because k is a true \(t_1\)-unit. Each \(t_2\) divides this nonzero polynomial-height integer since \(t_2\nmid d\), so it is divisor-bounded. These reconstructions retain the canonical address and its exact evaluated smooth real modes. They are performed at the fixed outside common dyad; any local supports still dependent on r,s may subsequently remove candidates. The real coefficients are uniformly \(O_*(1)\) as before, without altering their h-independence.

For each pair of passing true digit primes \(r,s\), put \(v\) equal to the signed least integer representative of \(x_0\bmod rs\) (fix either unique convention at the endpoint). Thus \(|v|\le rs/2\ll S^2\). On both signs h, geometric partial sums and Abel summation give
\[
 \left|\sum_{\substack{h\in I\\h\ne0}}
       \widehat{\mathcal W}(hS/(rs))e_{rs}(h v)\right|
       \ll \begin{cases}H_\flat,&v=0,\\
                  \min(H_\flat,S^2/|v|),&v\ne0.
             \end{cases} \tag{3}
\]
The total variation of the Fourier hat on any such interval is uniformly \(O(1)\) since its derivatives cost \(S/(rs)\asymp 1/S\) and the aperture is \(O(S)\); its sup norm is also bounded. The estimate is therefore valid for a hard original interval and does not require smoothing a true prime mask. The convention \(\|v/(rs)\|=|v|/(rs)\) holds exactly for the chosen lift, even though its modulus varies with r,s. It is not a new, freely chosen representative.

For the actual finite roots the passing primes have \(r\nmid J,s\nmid J'\) and
\[
 r\mid C_1=\delta J v+b W,\qquad
 s\mid C_2=\delta J' v+b W'.
\]
At every fixed v the carriers are signed integers of polynomial height and are independent of both digit primes after the order above. If both are nonzero there are only divisor-many pairs \(r,s\). Over those actual \(v\) candidates, (3) costs at most
\[
 H_\flat+\sum_{1\le |v|\ll S^2}\min(H_\flat,C S^2/|v|)
       \ll_* S^2.
\]
This retains the genuine v=0 term with \(W,W'\ne0\), not a frequency zero h. There are at most two v for which one carrier vanishes, since signed \(J,J'\) are true nonzero on the arch. They cannot both vanish at a single v: \(JC_2-J'C_1=b(JW'-J'W)=b k A_b\ne0\). At each one-zero v one prime is free with \(O(S)\) choices and the opposite one is still divisor-bounded; (3) there is at most \(O(H_\flat)\), hence its total is \(O_*(S H_\flat)\ll_* S^2\). In fact these one-zero candidates are absent on the exact original gates: if \(C_1=0\) then \(s\mid C_2\) would force \(s\mid b k A_b\); the other case is the same with r, and all these scalar factors are true units there. The coarser bound just given already suffices without this sharpening. This proof uses no division by a possibly nonunit prime and no divisor count on a zero carrier. It is also valid when the true finite root itself is zero modulo a digit prime.

The explicit factor \(S/(rs)\ll1/S\) in (2) now gives \(O_*(S)\) for the **whole h-interval plus two digit prime** block at the fixed recovered row. This replaces the earlier \(O_*(S H_\flat)\) bound that took h absolutely too early. The other count remains \(O_*(S B_\varkappa J_0/d)\). Hence (1) follows since \(W_0=S J_0\). The harmonic address kernel \(G^{-1}\widehat\Phi(k/G)\) has the same bounded \(\ell^1\) mass, so there is no added cost summing k. This absolute upper estimate was taken only after summing along the exact h interval in each row, and can be summed over the whole original d labels with their actual Möbius sign. Comparing (1) with the original \(S W_0 B_\varkappa\) scale and pairing with the other trivial widened energy gives the native exponent \(.001492-.003100/2=-.000058\) on \(d\ge A^{.003100}\).

## 3. Complete same-source original .0368 digit slice

Work on the full original \(0<|h|\ll_*H_\flat\) interval with \(H\le .036800\), after the same whole overlap/axis/projective corrections. Take the fixed split \(d\ge A^{.003100}\) (the whole new pre-neutral payment, with no later masks) or \(d<A^{.003100}\). The small side has \(H\le .038000,\ \log_A d<.044000,\ 2H+\log_A d<.076700<.076800\), exactly inside the [strong product-CRT original unmarked wedge](2026-12-17-478-native-holo-uncut-common-two-address-third-unmarked-strong-crt.md). Its raw ledger at the four \((H,\log_A d)\) corners \((0,0),(.0368,0),(0,.0031),(.0368,.0031)\) gives translation/aligned/nonaligned maxima \((-2618624,-2618624,-46464)/(256\cdot10^6)\).

The small-d \(\ell=0,\delta g_0>1\) arm already uses [the full h nonstationary bound](2026-12-17-478-native-holo-uncut-common-two-address-neutral-lift.md). For \(\ell=0,\delta g_0=1\) apply the literal digit-mass [direct zero calculation](2026-12-17-478-native-holo-uncut-common-two-address-neutral-zero-digit-mass.md) at the new H: its ratio \(H_\flat/S\) uses only the true f zero factor and the count of original \(\varkappa\) to recover J′. The exact \(e(-hbW/(rsJ))\) remains in the integral; its normalized W frequency is \(\ll_* H_\flat b/S\le A^{-.108845+o(1)}\) on these corners, so even the fixed-order smooth arch estimates remain admissible. The direct argument itself only uses the bounded modulus of this phase. Its native exponent is now at most \(-107861/(2\cdot10^6)\).

For shifted \(\ell\ne0\), [the corrected true full-period \(\nu=0\)](2026-12-17-478-native-holo-uncut-common-two-address-third-full-period.md) and [the true marked families](2026-12-17-478-native-holo-uncut-common-two-address-third-induced-neutral-marks.md), with their [same-source \(w=1\) boundary](2026-12-17-478-native-holo-uncut-common-two-address-third-induced-neutral-marks-w1-patch.md), were proved for the whole nonzero h aperture or uniform h dyads, natural V and full effective \(T_*\). None requires a narrower h test or shifting the old \(\nu\) coordinate. The unmarked \(\ell\nu\ne0\) component satisfies the exact wedge just checked. Thus every true small-d arm is accounted for, without putting a later spectral selector on the fixed large-d side. The earlier original \(h=0\) and whole projective correction bounds are unaltered.

[Integer roots, exceptional carriers and native corners checker](check_478_uncut_common_two_address_pre_neutral_whole_h.py).
