# First-box Type I: complete left axis after an original translated-cap rerun

Status: an **independent rerun**, starting at the original small-divisor \(U=Z\) Type I linear comparison of 20ac755e/975fd6ee and ending in the physical right Gram of 4c805874/0968df85. A legal logarithmically separated original \(m,U\) rectangle makes the actual translated digit cap vanish at physical zero. In this rerun the **whole additive left-zero frequency** is paid, including the artificial \(z=y=0\) origin of the complete additive Gram. This is not a deletion in the earlier arbitrary-coefficient 0968df85 Gram or in a later Selberg/Frobenius comparison. The full nonzero-left signed bulk remains open.

## 1. The original endpoint slab, not a signed deletion

Let \(L_0=\log(2A)\) and \(\mu=L_0^{-K}\), with a sufficiently large fixed \(K\). Write \(n=mU\) in the original linear sum. The factors counted by \(U\) are the genuine \(A\)-unit primes of the input; \(U>1\) and \((U,A)=1\), so \(n=A\) is impossible. In particular this point cannot contribute either a true divisibility term or its center. Delete the original \(|A-n|\ll A\mu\) slab **before** its first square. For \(n\ne A\) the original true term at fixed \(n\) is bounded by a fixed shifted divisor power: all its right products divide \(|A-n|\), with at most divisor-level label weights, and the multiplicity on the left is bounded by a fixed divisor power of \(n\), times fixed log powers. Cauchy, using the ordinary divisor moments for \(1\le |A-n|\ll A\mu\) and for \(n\ll A\), bounds the slab by \(A\mu^{1/2}L_0^{O(1)}\). This does not use an unquantified \(A^{o(1)}\) estimate in place of a required log gain. For the center, drop the unit numerator only on the absolute upper bound and use
\[
 \sum_{\ell\asymp P,\ t\asymp V}
    \frac{\tau(\ell t)^{O(1)}}{\varphi(\ell t)}
    \ll L_0^{O(1)}
\]
by separate harmonic divisor moments; the same short \(n\) bound applies. The original \((\ell t,A)=1\), actual \(\mu(e)\), small divisor, logarithm and comparison modes are kept.

On each original independent \(m,U\) dyad, partition both intervals into exact subintervals of relative length \(c\mu\) for a sufficiently small fixed \(c\). Drop rectangles meeting a slightly enlarged endpoint slab. This discards only another constant enlargement of the same absolute cost: the product oscillation across a rectangle is \(O(c\mu MN)\ll c A\mu\). Thus every retained rectangle admits fixed positive enlargements in both coordinates still separated from \(mU=A\) by \(\gg A\mu\). Keep the actual left coefficient and the genuine \(U\) restriction on each exact rectangle. There are \(O(L_0^{2K})\) rectangles; take \(K\) first to pay the original endpoint loss to the desired log order. Use the usual positive first square with a nonnegative smooth majorant \(\psi_I(m/M)\) supported in the enlarged \(m\) interval. Its fixed-order derivatives are only log powers. The complete period, mixed terms and large-\(\delta\) estimates of #417 §§2–3 use the same actual conditions. Choose their log cutoffs after \(K\) and the rectangle count; the large-\(\delta\) bound is taken before the terminal Fourier-mode separation and its log powers do not depend on the future large-\(\delta\) cutoff. The later strict power margins absorb all fixed log losses. No power-sized family of rectangles is being summed against a merely logarithmic saving.

## 2. Separation of the translated physical cap preserves its zero

On the surviving nonzero \(m\)-Poisson term of #417 §4/#528 §2 the actual weight, before separating the archimedean parameters, is
\[
 \widehat\psi_I(hM/\mathcal L)\,e\!\left(\frac{Ah}{u\mathcal L}\right),
 \qquad \mathcal L=\ell\,\delta\,s r
\]
at the corresponding earlier gcd profile. The sign on the reflected copy is handled by conjugating/reflection. Let \(H_0\) be the natural digit scale on the profile (the same \(H\) up to the allowed log factors), \(D=H_0 M/\mathcal L\), and \(b_0=A/(uM)\) in this paragraph only. In the Fourier convention \(\widehat G(t)=\int G(y)e(-ty)\,dy\), this is \(\widehat G(h/H_0)\) with
\[
                         G(y)=D^{-1}\psi_I(b_0+y/D).
\]
In the enlarged \(u\) interval, the support of \(\psi_I\) avoids \(b_0\) by a fixed log-power gap, uniformly. In each other normalized parameter use compact cutoffs in the permitted dyads; in the \(u\) parameter use a compact cutoff supported in its gap-preserving enlargement. Separate the modes in these **parameters of \(G(y)\)**, not by opening an unrelated Fourier phase in \(h\). For every mode \(\xi\), the separated inverse cap \(G_\xi(y)\) is identically zero in a common neighborhood of \(y=0\), since the parameter integrand is identically zero there. The separation has not replaced a zero by a small error.

Fixed-order derivatives in \(u/N,\ell/P,r/V,s/V\) and in \(y\) are at worst fixed log powers (the cutoffs on normalized narrow rectangles have the same property). Integrating twice per separated parameter provides a product integrable mode envelope, with fixed log losses also for the required finitely many \(y\) derivatives. Each \(G_\xi\) is smooth and compactly supported in a log-sized \(y\) interval. The pure \(u,\ell,r\) mode phases are outside the inner \(s,h\) table and are removed in its norm at the ensuing positive Cauchy, exactly as for the usual separated comparison. The remaining \(s\)-phase is a bounded coefficient independent of \(u,R,z,y\) in each frozen mode. Fixed original \(s\)-gates independent of the output (including the \(A,\rho\) unit gate and the inherited divisor cut, if used) do not disturb the digit-cap zero. The exact \((s,uR)=1\) remains.


Here is the precise commonness relevant to the \(\#573\) averages over moving \(ur\). Fix the original #306 finite comparison modes **before** first variance. In the small-divisor Type I expression these modes and the ordinary log-weight separation give \(\lambda_{m,\ell}\beta_t\): the \(D,e,a_0\) factors and their signed weights remain in the first coefficient, and the actual smooth-long integer label \(t\) and its local comparison modes remain in the second. In opening the gcd profile with \(t_1=\delta s,\ t_2=\delta\rho R\) their weights become the **inner** \(\beta_{\delta s}\) and the **outer** \(\overline{\beta_{\delta\rho R}}\). Any \(\tau(t)\)-cut or large-square deletion used upstream is imposed on the one \(t\)-label before the square, so its inner cutoff is a function of \(\delta s\) alone, not a cutoff on \(sR\). The true \((s,\rho)=1\) and \((s,A)=1\) are fixed inner masks at fixed \(\rho\); the remaining \((s,uR)=1\) is exactly the permitted zero padding. The genuine \(d_0,u,\rho R\) unit conditions and \(d_0=u-\ell\delta\rho g_1\) sample restrictions depend only on outer labels. There is no cross cutoff on \((s,R)\) left over besides the exact unit condition.

All remaining arch dependence of the inner coefficient on \(R\) is \(M/\mathcal L\) and the displayed translated inverse cap, with \(\mathcal L=\ell\delta s\rho R\). Include the normalized multiplier \(PV^2/\mathcal L\) in the same compact parameter Fourier transform defining \(G_\xi\), using the scale coordinates \(u/N,\ell/P,s/V,\rho R/V\). This multiplier is independent of \(y\) and so preserves the cap-zero statement. At a frozen mode the \(R\)-factor \(e(\xi_R \rho R/V)\), like the \(u\) and \(\ell\) factors, is outside the \(s,h\)-table and its modulus is removed in the ensuing positive norm. The remaining coefficient really is of the form \(\beta_{\delta s}\mathbf1_{(s,A\rho)=1}e(\xi_s s/V)\eta_\xi(h/H_0)\) with only \((s,uR)\) zero padding. Thus it is common across \(R\) in the \(\#573\) averages, even when the original \(s\)-mode has a hard integer endpoint.

Poisson for each separated digit cap \(\eta_\xi=\widehat G_\xi\) now gives the exact identity
\[
 \sum_{h\in\mathbb Z}\eta_\xi(h/H_0)
       =H_0\sum_{j\in\mathbb Z}G_\xi(jH_0)=0 .
\]
Only \(j=0\) can lie in the support, and \(G_\xi(0)=0\). The original \(h=0\) term of the \(m\)-Poisson formula was removed with the complete period; it is **not** being declared zero here. Rather the actual sum over \(h\ne0\) at the joint zero output is \(-\eta_\xi(0)\), bounded after the mode normalization. The real/imaginary sign pairing of 0968df85 reflects the compact inverse cap and preserves its zero. One may first keep this Schwartz digit table exactly; truncating to \(|h|\ll H_0 A^\epsilon\) has arbitrarily small pointwise \(\ell^1\) error by choosing finitely many derivatives. Here \(\epsilon>0\) can be arbitrarily small compared with the margins below, or one may use the log-expanded cap with the original Gevrey setup. In the following bounds, \(H\) includes these harmless losses, and \(O_*\) permits arbitrary small powers with fixed-mode and divisor costs.

## 3. Complete additive mean: both local coordinates and the joint origin

Use \(c=uR\), \(z=x\bmod u\), \(y=x\bmod R\), and the same direct table \(T\) as 0968df85. The true short \(\ell\) row has \(z=-A/(\ell\delta\rho)\), and its smoothly enlarged weight has sum \(L_u\ll_* P\). An exact **zero left frequency** in the expanded Gram is extracted by the additive projection \(u^{-1}\sum_{z\bmod u}\); this is different from the \(j=0\) mode in Poisson on the original \(\ell\) weight. Thus the positive full mean to estimate is
\[
 {\mathcal M}=\sum_{u,R}\frac{L_u}{uR}
                      \sum_{z\bmod u}\sum_{y\bmod R}|T(z,y)|^4 ,
 \qquad {\mathfrak B}=NP(V/\rho)(VH)^2.
\]
The unrestricted right average really is full additive Parseval in this rerun.

**Unit \(z\).** Put \(g=(y,R)\), including \(g=R\) when \(y=0\), and \(r=R/g\). Then \(x/g\) runs over the units modulo \(u r\) exactly once for this \(g\) as \(z\) runs over its units and \(y\) runs over its gcd class. The weight remains \(L_u/(uR)\), not \(L_u/(u r)\). The phase becomes the ordinary reciprocal table at modulus \(u r\). Separate the additional unit condition \((s,g)=1\) by \(d\mid g,\ d\mid s\) with weight \(\mu(d)\). For a nonempty subtable \(d\) is an \(ur\)-unit, \(s=d t\), the right scale is \(S_d=V/d\), and the unit coordinate is dilated by \(\bar d\). The remaining \((t,ur)=1\) is the usual #573 gate. Group fixed \(g,d\) before the moment bound; the modulus \(ur\) has divisor-level representations by the moving labels for that profile. Coefficients satisfy the #573 commonness after the separation above, with independent fixed \(s\)-gates retained. Use the exact positive divisor inequality for the power of the \(d\)-sum, with divisor-level cost.

For \(g\le G_0=A^{.1265}\), \(S_d\gg H\) on the frame. With \(C_g=NV/(\rho g)\), #573 \(m=2\) bounds the subtable by
\((C_g^2+S_d^3H)(S_d H)^2\). Keep the outer \(P\rho/(NV)\) weight, then sum \(g,d\). The right ratios to \({\mathfrak B}\) are
\[
                         O_*(1+G_0 V H\rho^2/N^2).
\]

For \(g>G_0\), the **original** \(s\)-table at any unit \(x'\bmod ur\) is \(O_*(V)\) pointwise. Indeed Poisson in the actual smooth nonzero digit cap gives the peak congruence \(s n\equiv x'\pmod {ur}\), with \(|n|\ll_* ur/H\) and bounded normalized caps (and the omitted \(h=0\) cost \(O_*(V)\)). The integer \(s n=x'+ur\,k\) ranges over \(O_*(1+V/H)\) nonzero polynomial-height dividends; each contributes only divisor-level many pairs. This argument permits the arbitrary bounded \(s\)-mask and all the separated modes. Use \(|T|^4\ll_* V^2|T|^2\) **before** the \(d\)-split. If \(S_d\ge H\), #573 \(m=1\) gives \((C_g^2+S_d H)S_d H\). If \(S_d<H\), fold \(h=m t+h'\) with centered remainder \(|h'|\le t/2\le S_d\). For fixed \(m\) the phase \(e_{ur}(m x')\) is common and does not alter the \(L^2\) norm. There are \(O(H/S_d)\) shifts; #573 \(m=1\) for nonzero \(h'\) and the \(L^2\) triangle give \(O_*(H^2(C_g^2+S_d^2))\). The \(h'=0\) component, not included in that #573 application, is \(O_*(H)\) pointwise by counting \(t,m\) and lies within \(H^2 C_g^2\). Retaining \(P\rho/(NV)\) and summing \(g\asymp G\) yields the right ratios
\[
              O_*\!\left(\frac{V}{H G}+\frac{G\rho^2}{N^2}
                           +\frac1G+\frac{\rho^2 G H^2}{N^2V^2}\right).
\]
The first two arise from \(S_d\ge H\), the last two from \(S_d<H\). Logarithmically many shells are harmless.

**Zero \(z\), nonzero \(y\).** At fixed \(g=(y,R)\) the reduced modulus is \(r=R/g>1\) and the right coordinate is a unit modulo \(r\), up to a fixed unit dilation. The same digit Poisson bound is \(O_*(V)\). Independently, the full additive squared norm on \(r\) is \(O_*(V^2H^2)\): expand \(|T|^2\), fix \(s_1,h_1,h_2\) in the congruence \(h_1s_2\equiv h_2s_1\pmod r\), and count \(s_2\) by \(O(1+V(|h_1|,r)/r)\). The sum of the gcds over the nonzero \(h_1\) cap is \(O_*(H)\), and \(r\ll V\); the factor \(r\) from full orthogonality then proves the claim. Only \(\tau(R)\) gcd profiles occur and the weight remains \(L_u/(uR)\). The fourth bound gives a right ratio \(O_*(\rho V/N)\).

**Joint origin.** Here the exact translated-cap identity gives \(T=O_*(V)\), not \(O_*(VH)\). The contribution \(O_*(PV^4)\) has ratio \(O_*(\rho V/(N H^2))\). Without the original high-pass construction this contribution need not be small on a general bounded-coefficient Gram.

## 4. The actual signed projection, and what survives

For the two real tables of 0968df85, the Newton identity bounds the absolute distinct-denominator polynomial \(E_4\) by \(O(T^4+B^2)\), \(B=\sum_s Z_s^2\). The \(B^2\) count there applies on this complete left mean with identical bounds: after the absolute counting in its proof, the weighted number of full \(z\) rows at each \(u\) is \(L_u\ll_*P\), even including \(z=0\). To remove repeated local right residues inside this additive mean, use its same exact coloring and pair Cauchy inequalities. On unit \(z\) the off-diagonal estimate (8) of 4c805874 was already over full unit \(z\); multiplication by \(L_u/u\ll1\) is legal, and the exact diagonal has total row weight \(O_*(NP)\). At \(z=0\), each colored \(F_i=\sum_\lambda|A_i(\lambda)|^2\) is \(O_*(V^2H^2/R)\) by the just-used right linear congruence count, now directly at \(R\) with the \(1/R\) Parseval normalization. Hölder for the repeated-residue projections gives the right ratio \(O_*(\rho^2H^2/N)\) at this artificial row. The rational exact-zero terms have the same bound as in 0968df85 because their definite rational frequency is zero and the total \(z\)-row weight is \(L_u\).

Consequently the zero-left-frequency projector of the genuine distinct-denominator, distinct-right-residue, nonzero rational-difference expansion is bounded by these positive terms and their exact subtractions. It can now be removed **before** imposing near-determinant and raw-gcd cuts. Their estimates, and any short product-relation nonzero-left cuts, may be used on the surviving phase by retaining the independent complement masks before the actual signed \(\ell\) sum. This order avoids claiming the complete mean of an arbitrary further signed submask is positive.

With the correlated frame of ecff2cf2 (\(q,n,p\) independent, \(\sigma=q-p,f=n-p,h=2q+f-1,0\le w=\log_A\rho\le f\)), the worst \(W_\rho\)-normalized exponents after the square root of each ratio are:
\[
\begin{array}{c|r}
\text{small }g\text{ base, volume}&-.011225,\ -.011515\\
\text{large }g,\ S_d\ge H&-.000750,\ -.1511075\\
\text{large }g,\ S_d<H&-.074475,\ -.2986075\\
z=0,\ y\ne0;\ z=y=0&-.0061325,\ -.158420\\
z=0,\ \text{repeated right residue}&-.003465\\
B^2\text{ second term}&-.0085575
\end{array}
\]
The \(-.000750\) term uses the minimum shell \(G=A^{.1265}\); terms increasing in \(G\) use \(G\le O(V/\rho)\). The original logarithmic boxes, outer harmonic \(\rho\) sum and mode costs are harmless under these margins. The **surviving actual chart** has four distinct integer denominators, four distinct right residues, nonzero rational difference and \(u\nmid (kQ_2-k'Q_1)/R\), with the actual signed short \(\ell\) wave and the translated-cap common modes, further restricted by the paid physical cuts if desired. It remains unestimated. No frozen claim is made.

[Arithmetic checker](check-first-box-type-i-highpass-left-axis.py): exact endpoint-box support geometry, CRT gcd reductions, right linear moment counts, large-divisor digit folds and correlated exponent checks.
