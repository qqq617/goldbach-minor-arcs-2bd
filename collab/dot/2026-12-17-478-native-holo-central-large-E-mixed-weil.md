# #478 central true t-new κ packet: a paid large native E portion

In the exact restored [central t-new both-unit packet](2026-12-17-478-native-holo-central-tnew-reduction.md), all four right flags active, unit or \(1<(A,b)\le A^{.001000}\), \(q_s=p=rs\), the genuine \(\nu_0\)-Möbius label \(E\mid(q_b,\widetilde\nu)\) is fixed before the uncut pure Hecke/Kirillov comparison. This note estimates the portion
\[
 D_0 E_0\ge A^{.390000},\quad d\asymp D_0,\quad E\asymp E_0
\]
of that central residual, with both spectral indices t-unit, the same actual \(\lambda_f(n)\) insertion and no q_b cutoff. E is the native Poisson divisor, not the original spectral a, nor \(F_{\rm term}\). This is a partition of the **already justified pure packet** into its fixed E contributions, not a hard \(q_b\)-sum estimate or an assertion about a truncated κ kernel. The arithmetic and finite-arch errors already paid in the parent were prior to this partition; no repeated gain. The original nonempty \(E\lesssim Y'/D_0\) leaves genuine possible large E. Central \(D_0 E_0<A^{.390000}\) untouched.

## 1. Same full native kernels and exact cusp geometry

Fix the terminal type and its A-supported valuation masks. Use genuine level \(q=L N_{\rm aux}\), two reference cusp denominators \(r't\,N_{\rm aux}\) (left) and \(N_{\rm aux}/N_R\) (right), with the exact denominator divisors at all prime-power factors. Their relative Atkin–Lehner divisor is
\[
 Q_c=r't N_R,\qquad R_c=q/Q_c=p N_{\rm aux}/N_R.
\]
Both actual reference gauges are Atkin–Lehner cusps (\(\gcd(Q_c,R_c)=1\)); if reference matrices include fixed unipotent offsets they contribute just fixed unit phases on each index, not a change to the modulus. By the standard squarefree/exact-divisor mixed cusp formula (e.g. [Drappeau Lemma 4.3](https://arxiv.org/pdf/1504.05549), scaling \(\infty,1/R_c\), after removing the left exact AL involution), admissible raw moduli \(M_c=m R_c\) with \((m,Q_c)=1\), geometric moduli \(c=M_c\sqrt{Q_c}\), and the sum \(S_{M_c}(\alpha\overline{Q_c},\beta)\) up to an index phase/choice of orientation. In particular no mixed cusp diagonal (Q_c>1). We may drop the condition on m inside the nonnegative bound once the genuine sums are bounded; that does not claim a Kloosterman at a prohibited inverse. All auxiliary prime powers are already accounted for in \(R_c,Q_c\) as full powers, not squarefree replacements.

Use \(\lambda_f(n)\alpha_f^{\mathfrak a}(j)=\sum_{\ell\mid(n,j)}\alpha_f^{\mathfrak a}(nj/\ell^2)\), \(n=A/(d_1c_A F_{\rm term})\) prime to true whole level, in normalized coefficient \(\alpha_f(j)=\sqrt{j}\rho_f(j)\). If the chosen cusp scaling has an extra fixed unipotent, remove its phase before applying the exact Hecke identity and reinstate the corresponding unit phase on each term. Keep original \(j^{-1/2}k^{-1/2}\) packet normalization, not the inflated index length. This is valid for full cuspidal kernel, old or new. Each new j index stays t-unit since n and \(\ell\) are t-unit. Preserve original t-unit k and actual d/g/h coefficients; upper bound can only be relaxed to summing all positive k in the original dyad after taking absolute values.
 
The passage from true t-new t-unit kernel to full Petersson here is termwise at fixed E and on the **same** t-unit j,k supports. The base pullback lift \(j_1\) is identically zero on the right t-unit k column by its exact t-sparse Fourier support at the active right cusp (see parent lift proof). Remaining t-old complement is independently estimated by the prior four sparse cases, positive bounds uniform in fixed E and their harmonic E sum; these remain after restricting allowed E. Thus full Petersson plus a paid old term legitimately dominates the desired fixed-E estimate even though \(T_n\) was originally restricted t-new. This comparison does not require a new mixed constant term, a t-new trace at a wrong cusp or monotonicity of a signed E mask.

## 2. Absolute bound after genuine Hecke and gcd counts

After same bounded smooth k/d/g modes use crude \(|\mathcal H|\ll_* R\), genuine \(w_{dg}\ll_*(D_0 G)^{-1}\); summing d,g at most O(1) after this weight, no extra copy of d or g. Left \(j\asymp J'\), actual positive right Hankel dyad \(k\asymp K_\lambda=\lambda K'\ge1\); empty intervals give zero. Weil gives
\[
 |S_{M_c}(nj/\ell^2\cdot\overline{Q_c},k)|
 \ll_* \sqrt{M_c}\sqrt{(k,M_c)}
\]
since t, aux or any other gcd of the first index can only shrink the gcd when it is bounded by the k-side alone. Uniformly for true positive k,
\[
 \sum_{k\asymp K_\lambda}\sqrt{(k,M_c)}
 \le \sum_{a\mid M_c}\sqrt a\,\#\{k\asymp K_\lambda:a\mid k\}
 \ll_* K_\lambda.
\]
The dyad endpoint is honest: if a term exists then \(a\ll K_\lambda\), so the count \(O(1+K_\lambda/a)\) is \(O(K_\lambda/a)\). No primitive k assumption at any other prime, and no truncation of actual smooth dyad beyond its Hankel tails (bounded separately). \(\sum_{\ell\mid n}\) is divisor-level; for each \(\ell\) count at most J′ true j, suppress the possible sparse j improvement. \(\ell^{-1}\) in the Bessel argument only helps our one monotone upper envelope. The actual signed Bessel is not replaced inside a kernel identity; only now bound it by \(O_*(\min(1,x))\) for κ≥2 under fixed derivative and height allowances.

At fixed \(\ell\), let \(X_0=\sqrt{n J'K_\lambda}/(\ell R_c\sqrt{Q_c})\). Then
\[
 \sum_{m\ge1}m^{-1/2}\min(1,X_0/m)\ll X_0^{1/2}
\]
also below 1, where direct sum is \(O(X_0)\). Large m infinite tail is harmless by this estimate with \(\tau(mR_c)\) and gcd oversup via arbitrary fixed \(\epsilon\), first use retained polynomial cutoff or take convergence with \(m^{O(\epsilon)}\). Accordingly the complete mixed geometric bound after the j,k envelope with its real \(1/\sqrt{J'K_\lambda}\), and Weil, is
\[
 O_*\left[ \frac{n^{1/4}(J'K_\lambda)^{3/4}}{R_c Q_c^{3/4}}\right].
\]
Constants for fixed-weight holomorphic Petersson and formal degree have same convention as parent: standard \(\Gamma(\kappa)\) cusp Gram normalized on \(a_j=\sqrt j\rho_j\) with at most polynomial in \(\kappa\), and the exact bounded inverse formal degree. Right actual \(\lambda^{3/4}\) is summable against the genuine Hankel large-λ decay and small λ power; if \(K'<1\) and no base dyad has positive index, only the correctly decaying \(\lambda\gg1\) tail enters. Left true compact j input: no j zero or implicit \(J'<1\) +1.

## 3. Determinant and exponent ledger

The physical geometric outside factor is \(\sqrt{n}\sqrt{KY/A}/(dE)\); d,g were summed in the genuine bounded scalar modes, so remaining E is \(1/E\). Also there is one R from the actual h weights, and true four prime labels number \(O(S^4)\). Divide by original \(RA\sqrt{KY/A}\). With the previous bound the relative cost at each E is exactly at most
\[
 O_*\!\left[
  \frac{S^4}{\sqrt A E}\frac{1}{\sqrt{d_1 c_A F_{\rm term}}}
    \frac{n^{1/4}(J'K')^{3/4}}{R_c Q_c^{3/4}}
 \right].
\]
To verify no terminal tax, use
\[
 J'K'=\frac{Y L P_o}{D_0^2 E^2 K}\,
        \frac{d_3^2}{d_1c_A}\,
        \frac{N_R r_2}{l_2 r_1},\qquad
 R_c Q_c^{3/4}=p(r't)^{3/4}N_{\rm aux}/N_R^{1/4}.
\]
Substitution of \(n=A/(d_1c_A F_{\rm term})\) yields exactly extra
\[
 D_*^{-3/2}\,(l_2 r_1)^{-3/2}\,(N_R/N_{\rm aux})\le1
\]
relative to original unramified shape. This checks both old/auxiliary prime powers and unit/nonunit scaling \(d_3\). Completing the E dyad harmonically with real Möbius coefficient bounded and divisor-level fixed A valuations, unit e_B choices, \(\ell|n\), D labels and terminal leaves. If the finite native a cutoff is \(A^{.000500}\), pay it crudely (larger a was already separately paid). Original physical conversion \(zK/(FS^2)\lesssim_*1\) used at most once. Writing \(y=\log_A Y\), \(k=\log_A K\) for **original** spectral size, the resulting squared-frame relative exponent of this linear packet is at most
\[
 -.25+5\sigma+\tfrac34(y-k)-\tfrac32(\log_A D_0+\log_A E_0)+.000500.
\]
The dyadic heights k in (2) have already been paid by true Hankel weights; do not use those in this outer exponent. At the original six-coordinate corners, \(y\le4\sigma-h_0+.003200,\ k\ge2\sigma+.024800\), and \(D_0E_0\ge A^.390\), the [exact checker](check_478_central_large_E_mixed_weil.py) leaves a strict power. This is an honest large-E subfamily of the native central t-new both-unit residual. The generic small E case or any other q_b cutoff is not implied.
