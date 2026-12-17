# #478 whole unit-b d slice: normalized two-cusp packet

This is the packet component of the [whole d-slice proof](2026-12-17-478-native-holo-pure-unit-b-d-slice.md). It estimates the exact uncut arithmetic orbit and representation coefficient from the independently justified [arithmetic](2026-12-17-478-native-holo-pure-d-arithmetic.md) and [pure kernel](2026-12-17-478-native-holo-pure-d-kernel-and-tails.md) components. It does not transfer a q-cut to holomorphic spectrum. Scope \(D_{\rm lo}=A^{.228000}\le D_0\le D_{\rm hi}=A^{.240000}\), unit b, real input \(Y\gtrsim_*S^2 A^{.144000},\ Y\lesssim_*S^4A^{.003200}/H,\ K\gtrsim_*S^2 A^{.024800},\ K\lesssim_*S^2 F,\ G\ge A^{.028000}\) on the true old top shell. \(p=rs,P_o=rr',L=p r't,\ R=S^2/H\). The original reduction freezes the two original k,m box variables, the true W° h table (not artificial raw h with p-nonunit \(\nu_0\) added), and the primary exact coefficient of the fixed holomorphic weight κ. No shortcut from a truncated J₁ or a cut kernel.

## 1. True cusp frequencies if terminal diagonalization succeeds

In the signed unit-b pure chart \(q_1=\vartheta |q_b|/E,\ wB-A=q_1\ell\), \(E\le_*Y/D_0\) since \(\widetilde\nu=Ev\ne0\) on \(|\widetilde\nu|\asymp Y/D_0\). Original \(d,E\) are units at all four true primes (active \(r',t\) and \(b\perp rs\)). Terminal diagonal maps (separate audit) take \(M_0=\operatorname{diag}(1,l_2)\,M_1\,\operatorname{diag}(r_1,r_2)\), \(\det M_1=A/F,\ F=l_2r_1r_2\mid A\); all factors A-supported. One or zero auxiliary line at any terminal unramified prime, output e₁. For an a or e_E gate also use output e₁. The auxiliary \(\mathcal L=LN_{\rm aux}\) is squarefree coprime A/F. Fix all these labels before averaging \(r,s,d,g,h\); labels at a finite p with true eligibility only delete terms. Standard complete T_{A/F} includes nonprimitive integer matrices (coprime level); do not identify all with a single primitive double coset. Below \(r_1,r_2\) name diagonal integer factors, not the primes r,r′.

After original rotation \(M_0\mapsto M_0\left(\begin{smallmatrix}0&-1\\1&0\end{smallmatrix}\right)\), the actual left output lines at r,s have slope \(\epsilon d E l_2\bar h\bmod p\); at r′,t and every auxiliary prime they are e₁. For a common reference \(A_{\rm out,0}\in SL_2(\mathbf Z)\) reducing to \(w\) at r,s and identity elsewhere, take \(A_{\rm out}=n(u) A_{\rm out,0}\), \(u\equiv\epsilon dE l_2\bar h\bmod p,\ u\equiv0\bmod r't N_{\rm aux}\). Left cusp is \(A_{\rm out,0}^{-1}\infty\) of actual width p (lower-left coordinate of \(A_{\rm out,0}\) is unit at r,s and zero elsewhere, using squarefree level); hence phase \(e_p(-\epsilon j\,d E l_2\bar h)\). Its height is \(\ell_L'^2/p=d E l_2/Y\), so true \(j\) length \(J'=Y/(D_0 E l_2)\), up to compact fixed ratios. In particular no free j=0 can appear in a nonempty discrete-series packet.

**Right test at cusp.** The real cusp move is (n_-(-u)a(\rho'^{-1})=w n(u)a(\rho')w^{-1}) with an immaterial sign convention. Thus the right Whittaker vector is the exact κ Hankel image of the compact k test, not falsely compact in k. Its small argument bound is \(O_*((k/K')^{\kappa/2})\) and large argument decays arbitrarily (Baruch Hκ−1; compact away from 0 input, finite derivatives cost only polynomial in κ). Use dyads \(\lambda= k/K'\); \(\lambda<1\) can enlarge \(\sqrt{1+P_o/k}\) by \(\lambda^{-1/2}\), paid by \(\lambda^{\kappa/2}\), and \(\lambda>1\) can enlarge \(\sqrt{1+k/\mathcal L}\) by \(\lambda^{1/2}\), paid by Schwartz. Rank always uses compact left J′. Below K′ means the base length after summing these true normalized tails; each dyad wavepacket proof uses its own actual k length. For the amplitude separation the Hankel transform has the same fixed-order power/Schwartz derivative bounds uniformly in actual g/G modes.

After rotation, right input lines are \((1,g d E\,r_1/r_2)\) at r,r′, and e₁ at s,t (all are unit first coord). Auxiliary fixed input e₁ imposes its width; an auxiliary e₂ is fixed by the lower unipotent. Choose \(A_{\rm in}\) via a common fixed diagonal/rotation reference at the auxiliary e₂ places, and lower unipotent \(n_-(v)\) with \(v\equiv gd E\,r_1/r_2\bmod P_o,\ v\equiv0\) elsewhere. The right reference cusp (0 when all auxiliary lines e₁) has width \(L N_R\), where \(N_R\mid N_{\rm aux}\) is the product of auxiliary e₁ places. One can therefore choose the variable translation modulo this width supported at \(P_o\). This gives phase \(e_{P_o}(k\,u_0 gd)\) with \(u_0=\pm E r_1 \overline{r_2 s t N_R}\) a unit at \(P_o\); no \(r,r'\) lift may change the operator normalization. Right height \(y_R=\rho'^2/(L N_R)\), \(\rho'^2=d E K\, r_1/(P_o r_2)\), hence \(K'=L P_o N_R r_2/(D_0 E K r_1)\). The sign of either real discrete series changes only phase signs. If the two marked cusps happen to be equivalent at some level, this packet bound does not take advantage of any missing diagonal; it uses only the positive LS.

Same reference facts follow by conjugating the two actual stabilizers and checking lower/upper unipotent periods prime-by-prime; e₁/e₂ coincidences with terminal A-valuations are handled by removing the ramified prime before using a line condition. No cusp whose width formula needs det and level both divisible by a prime is used.

Set \(J_0=Y/D_0,\ K_0=L P_o/(D_0 K)\). In a nonempty compact left Fourier test \(J'\gg1\). The reference right size \(K'\) may be less than 1: then only dyads \(\lambda K'\ge1\) arise, and their same large-\(\lambda\) decay also pays the possible \(K'<1\) endpoint. No right zero-mode is inserted. Each j,k amplitude carries the true \(\asymp (J'K')^{-1/2}\): in [Drappeau §4.1.2, Prop. 4.7](https://arxiv.org/pdf/1504.05549), the normalized weight-κ vector at the reference cusp has Fourier \(\sqrt{\Gamma(\kappa)}\rho_f(n)\,\phi_\kappa(n y)\), \(\phi_\kappa(x)=(4\pi)^{\kappa/2} x^{\kappa/2}e^{-2\pi x}/\sqrt{\Gamma(\kappa)}\) in \(L^2(dx/x)\). Replacing lowest vector by the compact Kirillov f/g from Baruch preserves this coefficient constant, hence use LS on \(\sqrt n\,\rho_f(n)\) and keep \(n^{-1/2}\) per column. On actual \(\kappa\ll_* A^\varepsilon\) the \(\kappa^2\) numerical loss is arbitrarily small. Formal degree for discrete-series convolution contributes a bounded normalization (inverse \(\asymp1/(\kappa-1)\) in the usual compact-mass convention). All old holo sources at unramified terminal \(A/F\) satisfy Deligne; no newspace-only assertion.

## 2. Packet energy at true h/g scales

In the true compact \(j y_L'\), \(k y_R\) ranges, \(d/D_0\) and \(g/G\) enter the original separated real modes only smoothly: \(y_L',y_R\) linear in d, and extra input Fourier phase \(e(-\epsilon K u/(gP_o))\) has \(K/(G P_o)\ll_*\!1\). Fix original raw integrals and relative Bessel weight; other d/g masks are discrete unit/AP restrictions on these labels only and independent j,k. Expand normalized real factors in j/J′, k/K′ uniformly in d/D₀,g/G, converting each (summably bounded) mode to scalar coefficients \(|w_{dg}|\ll_*/(D_0 G)\); cutoff ratios are fixed. This can be done for actual compact supported \(j y_L'\), \(k y_R\), by extending the smooth test to a fixed normalized rectangle, not freezing a moving d phase at a midpoint. Then exact phase structure gives incidence matrix
\[
 C_{jk}=\sum_{d,g}w_{dg}\ {\cal H}(\epsilon E l_2 d j)\,e_{P_o}(k\,u_0 d g),
 \qquad {\cal H}(x)=\sum_{h}(\omega_1 W^\circ(h))e_p(x\bar h).
\]
W table stays literally fixed per raw state and four true primes, independent d,g. All signed mode weights absorbed in \(w_{dg}\) with displayed bound; arbitrary signs need no assumption.

Since \(D_0 G<P_o\) with strict power margin, completing the positive k norm over full \(P_o\)-periods imposes **integer** \(d g=d'g'\). (If difference multiple \(P_o\) it is strictly shorter than \(P_o\); fixed dyad constants paid by strict power.) There are divisor-level representations of each nonzero signed product, so Cauchy within that collision costs \(A^{o(1)}\) and reduces to **identical** (d,g) terms, with count \(O(K'+P_o)\) per period bound. This is not independent absolute summation on d from two sides. It remains
\[
 \sum_{j,k}|C_{jk}|^2 \ll_*
 (K'+P_o)\sum_{d,g}\frac{1}{D_0^2G^2}
                  \sum_{j\asymp J'}|{\cal H}(\epsilon E l_2 d j)|^2 .
\tag{1}
\]
For \(x=d j\) the true nonzero product has only divisor-level multiplicity; the dyadic x-window length \(T=D_0 J'\gtrsim_*D_0\gg S\) for nonempty j. Fully signed, bounded AP coefficients only remove terms in this **positive** norm. It is not valid to use pointwise complete p-Parseval and lose \(p/T\) when \(E\) or l₂ large.

**Averaged h-energy matching (1).** With output multiplier \(C_0=\epsilon E l_2\) fixed and p unit (or an equivalent fixed unit inverse at a reference cusp), and the raw common integer h majorant \(\omega_1 W(h_0)\ll_{M,*}\omega_1(1+|h_0|/(S^2/H_1))^{-M}\), one has
\[
 \sum_{r,s}\sum_{0<|x|\asymp T}|{\cal H}(C_0 x)|^2
 \ll_* S^2 T R \qquad(T\gg S,\ TR\gg S^2).
\tag{2}
\]
A fixed old mode may multiply literal coefficients and preserve the same majorant; do not take nonconstant \(C_0\bmod r,s\) from an arbitrary moving cusp gauge. Our translations above give actual \(C_0=\epsilon E l_2\) (p only width on left).
For raw W, positive smooth dyad completion in x, open h,h′. True \(\xi\equiv C_0(\bar h'-\bar h)\bmod p\), effective \(|\xi|\ll_*p/T\), with Fourier weight \(O(T)\), signed h weights replaced by pointwise majorant **after** completion. Nonzero integer carrier \(\xi hh'-C_0(h-h')\) permits r,s chosen divisor-level from the same integer, even \(\xi=0\); in total \(O_*((T+p)R^2)\ll_*S² T R\). The zero integer carrier at \(\xi=0\) is exact h=h′, contributing \(S² T R\). For \(\xi\ne0\) and zero carrier, \((\xi h+C_0)(\xi h'-C_0)=-C_0^2\ne0\); signed h or h′ allowed, both nonzero p-units before expansion. Divisor-level pairs at each nonzero \(\xi\) contribute \(O_*(S² p)\); no extra \(\xi=0\) term when p/T small. This is absorbed by \(TR\gg S²\). For \(E_r^U W\), \(r\nmid x\) terms have \(\ell^1\) bound \(R/(r-1)\), and \(r\mid x\) raw bound R and \(O(T/r)\) x points; thus total \(O_*(S²TR)\) because \(R\lesssim_*S\). E_s and double mean follow by the same one-coordinate upper bound (centered h—not artificial expansion in original ν₀). No p-unit x assumption and no signed Fourier near an origin taken outside this positive average.

From (1)–(2), average over actual r,s before the final square root, holding t,r′ and all fixed scale labels:
\[
 \sum_{r,s}\|C\|_{\rm F}^2\ll_* S^2 (K'+P_o)\frac{J' R}{D_0 G}.
\tag{3}
\]
Parameters varying by fixed dyad constants can take common upper J′/K′; \(T=D_0J'\) is genuinely independent of actual r,s except allowed modes. In particular no fake pointwise h Parseval gain for a specific r,s is asserted.

## 3. Conditional spectral budget & exact scale table

Pure discrete-series convolution is rank one on each κ representation by orthogonality of matrix coefficients (or contragredient according to convolution sign), with above two Whittaker vectors. Terminal \(T_{A/F}\) commutes; Deligne gives \(A^{o(1)}\) op norm on **actual pure** spectrum only. Cusp LS on both true families gives the spectral matrix op bound
\((1+J'/\mathcal L)^{1/2}(1+K'/\mathcal L)^{1/2}\) up to small powers; pairing with C costs nuclear norm \(\le\sqrt{J'}\|C\|_{\rm F}\) and \(1/\sqrt{J'K'}\) from actual Fourier eval weights. Summing r,s via (3) gives the same per-right-label bound with \(\sqrt{R/G}\sqrt{J'/D_0}\sqrt{1+P_o/K'}\); fixed r′,t truly count \(S^2\). This is not a product of independent d-packet estimates. Original same \(\sqrt{KY/A}\) outer and \((dE)^{-1}\) measure, \(n=A/F\) normalization √n, and division by \(RA\sqrt{KY/A}\) then give relative
\[
 O_*\left(\frac{S^4}{\sqrt A\,E\sqrt{RG}}
  F^{-1/2}\sqrt{\frac{J'}{D_0}}
  \sqrt{1+P_o/K'}\sqrt{1+J'/\mathcal L}\sqrt{1+K'/\mathcal L}\right).
\tag{4}
\]
Here E harmonic sums only \(E\ll Y/D_0\) (true nonzero ν=Ev). A supported terminal recursions divisor-level, and if including all small \(a\le A^{.000500}\) a crude \(A^{.000500}\) enough. The position scales cannot introduce arbitrary auxiliary loss: \(J'=J_0/(E l_2)\le J_0\ll L\), and
\[
 \frac{J'/J_0}{F}(1+P_o/K')(1+K'/\mathcal L)
 =\frac1{E l_2^2r_1r_2}
 \left(1+\frac{P_o E r_1}{K_0 N_R r_2}\right)
 \left(1+\frac{K_0 N_R r_2}{E r_1\mathcal L}\right)\ll1.
\]
After expanding there are exactly four terms controlled by \(1,\ P_o/K_0,\ K_0/L,\ P_o/L\), since \(N_R\le N_{\rm aux}\). Large E or r₁ making \(K'<P_o\) is covered by this display, not by pretending enough complete k periods. The lower x coverage of h energy remains \(D_0 J'\gg D_0\gg S\) whenever the compact j test is nonempty; otherwise no j=0.

64 original exact corners plus \(D_0∈[A^.228,A^.240]\), \(G\ge A^.028\): with \(y_{\max}=4\sigma-h_0+.0032,\ \log K\in[2\sigma+.0248,2\sigma+f]\), maximum exponents for (4) after \(A^.0005\), \(D_0G/S²\), \(P_o/K_0\), \(J_0/L\), \(K_0/L\) have numerators
\[
 (-3250,-54098,-54098,-745774,-505600)/(2\cdot10^6).
\]
The first is \(-.001625\); thus reserve fixed small losses instead of a soft boundary. Original physical conversion \(zK/(FS²)\lesssim_*1\) still holds. This estimates the pure-Hecke spectrum piece only; the exact orbit, ramified terminal determinants and cutoff compatibility are in the linked arithmetic and kernel components. Its scale does not assert full original #478.

For a unit-b actual ordinary intersection \(|\log_A\mathcal X|\le.000500,\ .326800\le\log_A q_b\le.329000\), true \(U_b\) bounds \(A^{-\delta-\omega}B_*\mathcal X\lesssim_*U_b\lesssim_*B_*/\mathcal X\) and \(D_0=U_b/Q\) imply the above d slice with endpoint margins \( .0003745,\ .0034935\) before old tiny dyadic losses. This is only to locate the paid slice's size, not permission to apply a hard q mask to it. The actual main claim is the **whole signed d slice** (all q₁ allowed), with independent large-c and artificial-unit payment; no arbitrary sub-mask inheritance.

[Exact conditional packet corner ledger](check_478_ordinary_pure_packet_d_slice.py).
