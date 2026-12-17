# #478 compact-digit Poisson at the actual mixed auxiliary cusp, with full auxiliary density

This companion to [same-cusp terminal leaves](2026-12-17-478-native-holo-same-cusp-terminal.md) finishes the geometric extension to the **actual mixed terminal cusps**; it also strengthens the ordinary auxiliary size cut in the same-cusp case. Use the same original κ=2 central all-active comparison, actual unit or small nonunit \(1<(A,b)\le A^{.001000}\), \(q_s=p\), \(1\le D_0\le A^{.226200}\) and \(D_0E_0\le A^{.347000}\), all signed tags and original real/analytic assumptions. At the genuine terminal leaf put
\[
 p=rs,\quad P=rr',\quad L=rr'st,\qquad
 R_c=L N_R,\quad w=N_{\rm aux}/N_R,\quad q=R_c w,\quad
 \mathcal N=d_1c_A l_2r_1r_2,\quad n=A/\mathcal N .
\]
The primes in \(N_R\) and w are whole, disjoint auxiliary prime powers, so \((R_c,w)=1\). The high same- or mixed-aux **new** geometry \(X\ge A^{.002000}\) is paid, and every Hecke-divisor contribution with
\[
                     \mathcal N\ell\,N_{\rm aux}\ge A^{.002000}
\]
is paid at all X. In particular eligible actual terminal leaves \(\mathcal N N_{\rm aux}\ge A^{.002000}\) are paid on their whole full κ2 geometry. The unchanged earlier component did not exploit this exact additional auxiliary congruence. This does not cover ordinary X with all of \(\mathcal N,\ell,N_{\rm aux}\) small, another κ, or a hard original \(q_b\) mask.

## 1. Canonical cusp representatives and exact mixed Kloosterman (no hidden phase)

All old and t-axis removals occur on the **original** actual spectral packet first, as in [central t-new](2026-12-17-478-native-holo-central-tnew-reduction.md) and [compact-digit reduction](2026-12-17-478-native-holo-central-compact-digit-reduction.md). Their proofs apply to precisely these extreme auxiliary widths, including fixed prime powers. Both sparse t axes may be restored at their own known cost before using full old comparison. True left and right full/raw means are separately checked below. No cutoff transported from the initial geometric c to the new raw modulus.

After the terminal diagonal maps, left gauges are \(A_{\rm out}=n_-(u)\) with \(u\equiv h/D\bmod p,\ u\equiv0\bmod q/p\). The true right following parameters are
\[
 D=\epsilon(d_1/d_3) E l_2 d,\quad B_0=d_3 r_2,\quad U_0=\pm E c_A r_1 dg ,
\]
with unchanged original signs/conjugation, \(D\) a true p-unit and \(B_0\) a unit at all true primes. Define \(v\equiv U_0/B_0\bmod P,\ v\equiv0\bmod q/P\) by integral CRT. Take \(d_c\equiv0\bmod R_c,\ d_c\equiv1\bmod w\), \(b_c=(d_c-1)/w\), and
\[
 \tau=\begin{pmatrix}1&b_c\\w&d_c\end{pmatrix},\qquad A_{{\rm in},0}=W\tau^{-1},\quad A_{\rm in}=n_-(v) A_{{\rm in},0}.
\]
Here \(\det\tau=1\), and the first column of \(A_{{\rm in},0}\) is \((w,d_c)\): exactly e₁ on **full** R_c powers and e₂ on full w powers. After the bona fide lower translation the desired input lines at r and r′ are exact, and all auxiliary translations remain zero. Thus this is a legitimate choice of the **actual** integer gauges in the terminal orbit; no additional change of packet or evaluation points. In the left and right canonical normalizers \(\sigma_q=W a(\sqrt q)\) and \(\sigma_{R_c}=\tau a(\sqrt{R_c})\) the real arguments are respectively
\[
 A_{\rm out}^{-1}a(\ell'_L)
  =\sigma_q n(u/q)a(1/(\ell'_L\sqrt q))W^{-1},\qquad
 A_{\rm in}^{-1}a(1/\rho')
  =\sigma_{R_c}n(v/R_c)a(\rho'/\sqrt{R_c})W^{-1}.
\]
This follows from \(n_-(-u)W=W n(u)\) and its v version; each formula acts on its own real test vector. The right phase is exactly \(e_P(kU_0\overline{B_0(R_c/P)})\), left raw unit digit \(R F_p(m\overline{(q/p)D})1_{(m,p)=1}\). Thus the actual right width \(R_c\) differs from the left width q; both \(\mu=1/q\) for cusp LS by their extreme denominators. No arbitrary cusp offset is neglected.

For completeness remove simultaneous \(W_q=\sigma_q\) in the trace. It normalizes \(\Gamma_0(q)\), and the right relative matrix, with \(v_0=d_c/R_c\in\mathbb Z\), is
\[
 W_w=\sigma_q^{-1}\sigma_{R_c}
      ={1\over\sqrt w}\begin{pmatrix}w&v_0\\-q&-w b_c\end{pmatrix}.
\]
Every \(\gamma W_w\), \(\gamma\in\Gamma_0(q)\), has shape
\[
 {1\over\sqrt w}\begin{pmatrix}w a_*&b_*\\q f&w x\end{pmatrix},
 \qquad w a_*x-R_c f b_*=1 .
\]
Conversely every such integral numerator is valid: multiply by \(W_w^{-1}\) to get
\[
 \begin{pmatrix}
 -w a_* b_c+R_cb_*&-a_*v_0+b_*\\
 q(x-fb_c)&-R_c f v_0+w x
 \end{pmatrix}\in\Gamma_0(q).
\]
For positive lower-left (choose even κ sign convention) \(f\ge1\), identity forces \((f,w)=1\), and \(x\) ranges the units modulo \(R_c f\) with each class once after left/right integral parabolic shifts. \(a_*=\overline{w x}\bmod R_c f\). Thus **geodesic** Petersson modulus \(c=R_c f\sqrt w\) has **raw** Fourier modulus \(C=R_c f\) and local sum \(S_C(j\bar w,k)\), with its standard \(c^{-1}J_1(4\pi\sqrt{jk}/c)\). No local w phase or w unit condition on Fourier variables was assumed. The standard diagonal is absent if \(w>1\) (inequivalent extreme cusps); if \(w=1\) its known bound is unchanged. The unramified \(\lambda_f(n)\) insertion uses the canonical exact-divisor Fourier bases: \((n,q)=1\) in the original sieve, hence for \(\ell\mid n,\ n_\ell=n/\ell\), both \(\ell,n_\ell\) remain units at w, all R_c powers and all true primes. No auxiliary ramified Hecke step has been introduced.

## 2. Same full/raw comparison even with \(R_c\ne q\)

Actual scales in these canonical references are
\[
 J_v=q\frac{l_2 d_1}{d_3}\frac{dE p}{Y},\quad
 K_v=R_c\frac{d_3r_2}{c_A r_1}\frac{P}{dE K},\quad
 J'=\frac{Yd_3}{d_1dE l_2}.
\]
Left \(J_v/p\gg A^{.144887}\) and genuine K-type arch untouched. All t/r/s-old comparisons and original unmasked t-axis restorations used these two exact cusp LS parameters and actual right scale, so remain valid before geometric unfolding. Sparse digit corrections on full spectrum are literally the estimate of compact-digit §3: it already retains \(N_R/N_{\rm aux}\) and the right shape \(1+K_v/q\), with exact terminal penalty. Nothing there used equality of the two cusps. For the constant, use bounded raw Fourier \(P_*\)-shift at the **left** canonical zero (P_* true r or s), by the same old lift matrix and Steinberg shift; keep right cusp spectral sequence and vector fixed. Weyl undo changes only the left vector, index length \(bJ'/p\le J'\), same positive rank \(\le D_0\). The normalized squared constant shape is
\[
 \mathcal N^{-1}(1+J'/q)(1+P/K_v)(1+K_v/q)
 \ll 1+D_0 E_0K/L .
\]
Here exactly
\[
 \frac{P/K_v}{\mathcal N}=\frac{dE K}{d_1d_3l_2r_2^2 R_c},\qquad
 \frac{K_v/q}{\mathcal N}=
 \frac{R_c}{q}\frac{d_3P}{d_1c_A^2 l_2r_1^2 dE K},\quad
 \frac{(P/K_v)(K_v/q)}{\mathcal N}=\frac{P}{q\mathcal N}.
\]
These prove the same constant corner margin −.0300825 (at worst); keep \(R_c\ge L,\ R_c/q\le1,\ d_3\mid d_1\). All right/cusp positive completions still use the actual k-period P, not its conflation with q or R_c. Thus true-new raw \(=\) full raw \(+\) paid errors **before** mixed Petersson. Same normalizing exterior \(\sqrt n\,\sqrt{KY/A}/(dE)\), target \(RA\sqrt{KY/A}\); no duplicated √det loss or extra rooted index.

## 3. Dual integer fibres and the extra auxiliary residue

At fixed true tuple and Hecke divisor, set \(m=\ell u,\ u\asymp M=\mu J_v/\ell,\ k\asymp N=\lambda K_v\). Keep original \((\ell u k)^{-1/2}\) and actual \(\ell u\) in the smooth weight. Digit progression \(u\equiv(q/p)D\bar\ell\,a\bmod p\), double Poisson using **raw C** gives the signed integers
\[
 \eta=x+f\beta \pmod C,\qquad
 \xi=n_\ell\bar w\bar x-(C/p)v_1,\qquad
 \beta=(R_c/P)b,\quad
 \alpha=(q/p)v_1 .
\]
Here integer lifts of \(\eta\) and \(\bar w\bar x\) account for the actual dual Poisson variables, uniquely with x modulo C and the corresponding left progression. The true right residue is \(B_0\beta\equiv U_0\bmod P\); \(\alpha D\bar\ell\equiv h\bmod p\). The auxiliary zeros are **\(\alpha=0\bmod N_{\rm aux}\)** and **\(\beta=0\bmod N_R\)**; β is *not required* to vanish at w because raw C is prime to w. Set \(\xi_0=w\xi\) and \(\varkappa=(\xi_0\eta-n_\ell)/f\); this is integer from the raw C relation. Dividing the exact congruence by f gives
\[
 \varkappa\equiv\beta\xi_0-\alpha\eta+f\alpha\beta\pmod{R_c}.
\]
No inverse of f modulo R_c. Thus all true carrier formulas of the same-cusp proof apply with \(\xi_0\) instead of ξ, including the four exact hyperbolae with nonzero right sides, at most two zero retained carriers in the full primitive digit, and true units for solving omitted α coordinates. In particular \(t\mid\varkappa\) forces \(\xi_0\eta\ne0\); for each \(f,\varkappa\) we read signed divisor-level \(\xi_0,\eta\), accepting only \(\xi_0\) divisible by fixed w. Alias factors \(1,1/r,1/s,1/H\) identical because digit progression p and short h envelope did not change. Auxiliary factors are fixed by their valuation/gauge labels, never recovered by divisors or introduced into a true-prime length.

In addition, the exact auxiliary-class conditions are
\[
   \varkappa\equiv0\pmod{N_R},\qquad
   f\varkappa\equiv-n_\ell\pmod w .
\]
The first is the raw congruence at full N_R powers, including if \(f\) shares them. The second is forced by integer \(\xi_0\) divisible by w; since \((f,w)=1\), it is one class modulo w, and is the **only** condition needed at w for this counting bound (we have not imposed w units on ξ or η). Combined, for every fixed f there is one class modulo \(N_R w=N_{\rm aux}\). For \(w=1\) this simply reads \(N_{\rm aux}\mid\varkappa\) and improves the previous same-cusp ordinary estimate even though no change of cusp was needed. It holds also on every omitted true digit coordinate branch; no artificial auxiliary deprojection is used. Extra unit/power filters can only shrink the absolute count.

## 4. Stationary scaling and whole-leaf ordinary estimate

The linear Fourier arguments are \(M\xi/C,N\eta/C\), but \(X=\sqrt{n_\ell MN}/c=F_*/f\) with actual \(c=C\sqrt w\). Therefore the radial product \(X^2\) is matched by \(MN\xi\eta/C^2\): the high stationary restriction is \(|w\xi\eta-n_\ell|\ll_*n_\ell/X\), not \(|\xi\eta-n_\ell|\ll n_\ell/X\). The two waves, ratio \(X^{-1/2}\) and radial estimates are otherwise unchanged. Actual front factor is \(\sqrt{MN}/(\sqrt\ell\,c)\) (the two Poisson integrals change no Petersson prefactor). Thus at high X the full absolute integral is
\[
 \frac{\sqrt{MN}}{\sqrt\ell\,c X}=\frac1{\sqrt n},
\]
**no \(\sqrt w\)**. At small X the bound is \(X^2/\sqrt n\) with the usual rectangle linear Poisson caps. In particular at \(X\le1\), \(|\xi_0\eta|\ll_* n_\ell(f/F_*)^2\). The terminal scale itself is exactly
\[
 F_*=\frac{\sqrt{n_\ell MN}}{R_c\sqrt w}
     = \frac{\sqrt{\mu\lambda}}{c_A r_1\ell}
       \sqrt{\frac{A p P}{Y K}},
\]
again with both widths included. No auxiliary modulus or terminal divisor swells this reference. All finite f/ratio tails use complete Weil at their valid mixed modulus \(c=C\sqrt w\), with \(S_C\ll_* \sqrt C\sqrt{(k,C)}\) and \(\sum_{k\asymp N}(k,C)^{1/2}\ll_*N\); the real prefactor is smaller than the same-cusp raw one. Thus the earlier arbitrary far-tail cutoff and the same κ2 derivative budget apply, with no exceptional arch loss at large w.

Now for f dyad F at ordinary \(X\le1\), \(\varkappa\) belongs to an interval **centered at \(-n_\ell/f\)** of length \(\ll_* n_\ell f/F_*^2\). Counting its actual congruence class yields at most \(1+O_*(n_\ell f/(F_*^2 N_{\rm aux}))\). Multiply f-count and kernel \(X^2\), obtaining \(O_*(F_*+n_\ell/N_{\rm aux})\). On high stationary \(X\ge A^{.002000}\), width \(\ll_*n_\ell/F_*\) and \(F\ll F_* A^{-.002000}\) give \(O_*(A^{-.002000}(F_*+n_\ell/N_{\rm aux}))\). Intermediate bounded or stationary X has the ordinary bound; integer +1 retained even if the interval shorter than its modulus. Zero retained carrier hyperbolae give the unchanged absolute \(O_*(S^3F_*)\) before division by A, using the missing-prime reimbursements. The weights/R norm, \(d,g\) normalized sum, harmonic E and all real prefactors are exactly the sibling proof; \(\sqrt n\) cancels once. Therefore the normalized ordinary estimate is
\[
 \ll_* F_*/A+\frac{1}{\mathcal N\ell\,N_{\rm aux}},
\]
with high-X extra \(A^{-.002000}\) on the nonzero count. Use previous strict corner bounds \(F_*/A\ll A^{-.5844+o(1)},\ S^3F_*/A\ll A^{-.141435+o(1)}\), the actual auxiliary divisor-level multiplicities, explicit \(A^{.000500}\) small-a tax and sufficiently small fixed derivative losses. This proves the asserted sectors with a fixed power. The extra large auxiliary option can occur on a genuine unramified signed \(e_B\mid E\) term where a non-A prime \(A^{.002000}\le v\le A^{.01}\), distinct from true labels, divides e_B, inserting the original bottom-right line (terminal e₁) with \(v\mid N_R\), without any forced change of \(\mathcal N\). Such a tag is compatible with \(E=v\) and the native E support. It is an actual unit-mask expansion term, not a claim that both B-unit and B-divisibility coexist before opening the mask. Other terminal A-prime examples are described in the sibling proof. The small-\(\mathcal N\ell N_{\rm aux}\) ordinary sign remains open.

[Finite checker](check_478_mixed_aux_same_poisson.py): 8,000 exact mixed AL matrices (including Γ₀ inverse lift and true w units), aux-power congruence, signed true-carrier hyperbolae, missing coordinate tests, and rational scale identities.
