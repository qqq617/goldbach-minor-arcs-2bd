# #478 joint-u completion: uniform bulk h-column and large marked alias divisor

Use exactly the clean original u-Poisson comparison [joint-u small alias](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-small-alias.md), with its actual (1), literal \(h\ne0\), independent genuine neutral prime weights, and exact additive detector (2). No previous square-selector is used. This annex strengthens its **fixed nonzero \(\xi\)** prime-averaged h-column estimate to the true bulk \(|\xi|\ll_* S^3\); it also states the bound with polynomially larger \(\xi\) explicitly. It does **not** supply the generic weighted sum over bulk \(\xi\). It pays the genuine subfamily with a large arithmetic divisor shared by \(\xi\) and the original neutral carrier product.

## 1. Fixed alias, true real phase and Fourier lattice

Retain the exact formula (5) of the parent. Write \(T_c(\xi)=\sum_{(t,c)=1}\mathcal W(t/S)e_c(\xi\bar t)\) for its periodic component, with \(\mathcal W\) the same original common Schwartz test. Take a fixed positive smooth majorant \(V(c/S^2)\) of the positive all-c dyad. Truncate the two Schwartz sums at \(|t|,|t'|\ll_*S\), with arbitrary fixed decay for discarded tails on the stated polynomial scales. Literal t=t' contributes \(O_*(S^3)\) to \(\sum_c V(c/S^2)|T_c(\xi)|^2\). For t≠t', keep the parent's exact signed reciprocity with
\[
 d=(|t|,|t'|),\quad q=|tt'|/d,\quad
 \eta=\operatorname{sgn}(t t')(t-t')/d.
\]
The normalized real c weight is now
\[
 F(v)=V(v)e\!\left(\frac{\xi(1/t-1/t')}{S^2v}\right),\qquad
 \mathfrak R=1+\frac{|\xi|}{S^2}|1/t-1/t'|.
 \tag{1}
\]
This phase cannot be treated as uniformly inert at large \(\xi\) and very small t; we keep its exact cost below.

Let \(P=q/S^2>0\). The Fourier lattice estimate is
\[
         \sum_{j\in\mathbb Z}|\widehat F(j/P)|
              \ll (1+P)\sqrt{\mathfrak R}.
 \tag{2}
\]
Indeed the squared sum is exactly
\[
 P\int_0^P\left|\sum_{\ell\in\mathbb Z}F(v+\ell P)\right|^2\,dv
       \ll P(1+P^{-1})\|F\|_2^2\ll 1+P,
\]
by Parseval and bounded support overlap. For \(|j|\ll P\mathfrak R\), Cauchy gives (2). For \(|j|/P>C_0\mathfrak R\) with a fixed \(C_0\) from the support of V, the derivative of the full phase in \(\widehat F\) has magnitude \(\gg |j|/P\), and all its higher normalized derivatives are bounded after extracting \(|j|/P\). Nonstationary phase with fixed smooth V gives \(\ll_B (|j|/P)^{-B}\), without a power of \(\mathfrak R\) in front. Its tail over the lattice is bounded by \(O_B(1+P)\) (in the short lattice case the first available frequency is already large). This proves (2) at every P, not just for lattice step comparable to one.

Complete the c sum at modulus q with exact phase \(e_q(\xi\eta\bar c)\). Since \((\eta,|t/d|\,|t'/d|)=1\), the Weil bound and (2) yield for this pair
\[
 \ll_* \frac{S^2 d}{\sqrt{|tt'|}}\sqrt{(\xi,q)}
             \left(1+\frac{\sqrt{|\xi|}}{S\sqrt{\min(|t|,|t'|)}}\right).
 \tag{3}
\]
Here \(q\ll_*S^2\) from the actual tails, so \(S^2/q+1\ll_*S^2/q\); this loss is arbitrarily small. Specifically \(\sqrt{(\xi\eta,q)}\le\sqrt d\,\sqrt{(\xi,q)}\), and the completed sum has the full \(S^2/q\) Fourier factor. Formula (3) includes signed opposite t,t' and square factors in q, not just coprime pairs.

As in the parent, put \(|t|=d x,|t'|=d y\); then \(\sqrt{(\xi,q)}\le(\xi,d)(\xi,x)^{1/2}(\xi,y)^{1/2}\). The first term summed over both labels is \(O_*(S^3)\). For the additional factor, order x≤y (or swap the pair). The new denominator factor is \(1/(\sqrt d\,x\sqrt y)\), after \(d/\sqrt{|tt'|}\) is combined with \(1/\sqrt{\min(|t|,|t'|)}\). The two elementary sums at \(Z\ll_*S/d\) are
\[
 \sum_{1\le x\le Z}\frac{(\xi,x)^{1/2}}{x}\ll_*1,\qquad
 \sum_{1\le y\le Z}\frac{(\xi,y)^{1/2}}{\sqrt y}\ll_*\sqrt Z.
\]
They follow by summing positive divisors of the fixed nonzero \(\xi\), with the harmonic \(x\)-sum kept. Consequently the new term before its \(S^2\sqrt{|\xi|}/S\) factor costs at most
\(\ll_*\sqrt S\sum_{d\ll_*S}(\xi,d)/d\ll_*\sqrt S\). The same-c calculation therefore gives
\[
        \sum_{c\asymp S^2}|T_c(\xi)|^2\ll_* S^3+ S^{3/2}\sqrt{|\xi|}
                      \qquad(\xi\ne0).
 \tag{4}
\]
Only positive \(|T_c|^2\) was extended to all c; all individual original r,s coefficients can be bounded in the remaining absolute estimate. Each prime c product gives at most two ordered pairs. Using (5), Cauchy gives the actual normalized prime-average h-column bound
\[
 S^{-2}\sum_{\text{true }r,s}|\mathcal I_{rs}(\xi)|
 \ll_* S^{3/2}\left(1+(|\xi|/S^3)^{1/4}\right).
 \tag{5}
\]
For the subtracted h=0 term in (5) of the parent, use \(c_{rs}(\xi)=c_r(\xi)c_s(\xi)\) and \(\sum_{p\asymp S}|c_p(\xi)|\ll_* S\) for \(\xi\ne0\), including \(p\mid\xi\). Thus it costs \(O_*(1)\) after the two prime averages; no artificial restriction \((\xi,C)=1\) is made. In the three local u=0 residue subtraction arms from (3) of the parent, the original h-sum is \(O_*(S^{3/2})\) pointwise: h is a genuine unit at r,s, at most one Kl remains, and even if \(p\mid \xi\) that Kl is just a bounded Ramanujan sum. The exact zero alias is treated separately as before, with all Kl/Ramanujan factors in the genuine h≠0 presentation bounded and contribution \(O_*(S^{-1})\) after normalization.

## 2. Marked bulk alias

Let the nonzero true integer alias cap be \(|\xi|\le\Xi\) with \(\Xi\) polynomial. For example impose the true mark
\[
                (\xi,|N_0N_1|)\ge D_* .
\]
The smaller marked gcd \((\xi, |N_0N_1|/(t_1t_2))\ge D_*\) is a subset when these original neutral factors divide their own nonzero carriers, as they do. Fix the actual t1,t2,k and \(N_0,N_1\) **before** counting \(\xi\). For every divisor \(\mathfrak d\ge D_*\) of the chosen fixed product the number of signed **nonzero** \(\xi\) divisible by \(\mathfrak d\) in this cap is \(\ll\Xi/\mathfrak d\), with no \(+1\) when the range is empty. The divisor number of the nonzero product is subpower on the actual source tails. Neither this selection nor the set of allowed aliases now depends on the true r,s; (5) can still be used at each individual \(\xi\) before summing the count. The real shifted Fourier hats of every additive detector arm remain present or bounded absolutely by their exact uniform envelope, with the \(\mu(d)/d\) normalization intact. No averaged h-column result is imposed as a frequency selector in the original expression.

The parent's actual N/k endpoint count is \(O_*(G^2 U_0^2)\), and its linear prefactor is \(O_*(\min(1,X)/(G^2 U U_0 S^2))\), before prime averaging. Thus the exact marked alias component costs
\[
    \ll_* \frac{\Xi}{D_*\sqrt S}
             \left(1+(\Xi/S^3)^{1/4}\right).
\]
In particular, on genuine bulk \(|\xi|\ll_*S^3\) take \(D_*=A^{.372000}\): the worst native exponent is \(2.5\cdot .147655-.372000=-.0028625\) before the arbitrarily small fixed losses. One can keep only \(|\xi|>A^{.070000}\) to be disjoint from the previous alias note. This estimates a true bulk arithmetic subfamily, not the unmarked signed ξ sum or the complementary initial source outside (1) of the parent.

[Finite divisor, zero-endpoint and exact corner check](check_478_uncut_common_two_address_whole_e_same_cusp_joint_u_bulk_alias_rms.py).
