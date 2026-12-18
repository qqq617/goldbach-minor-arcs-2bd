# #478 clean ordinary switched H: exact pre-spectral d₁ cap and the artificial j-unit holes

This is a **linear** preparation for the [direct relative-level sheets](https://github.com/qqq617/goldbach-minor-arcs-2bd/commit/139a6b3e), same clean \(b=1\), smooth bounded switched \(B\), ordinary near-top \(K,V,M\), \(\epsilon=\pm1\), and true four distinct primes coprime to \(Ak\). No new spectral estimate is asserted. The exact j-Poisson geometric expression at \((L,k)=1\) has a natural extension to all \(L\) coprime to the four true primes after removing the k-inverse from its finite digit. On that exact extension:
* For the inclusion-exclusion \(\sum_{d_1\mid(k,L)}\mu(d_1)\), the tail \(d_1>A^\tau\) is strictly paid for any fixed \(0<\tau\le .100000\) (arbitrarily small subpower loss).
* The two artificial j-unit hole terms and their intersection \(e>1,\ e\mid P'\) in that same geometric expression are strictly paid, with or without the above d₁ restriction.

No sign saving for the retained \(e=1,d_1\le A^\tau\) generic all-new term. In particular this is not bounding a large-d₁ sub-spectrum or identifying it with a native nontrivial \(b\).

## 1. Exact artificial extension and inverse Poisson

Write \(Q=rp,\ T=t_1t_2,\ P'=pt_2,\ R'=rt_1,\ N=QT\), \(D=\epsilon T h+Qa>0\), \(L=k\lambda+\epsilon j>0\) after the matched simultaneous sign extension already used in the sheet proof, \(K_0=|k|\), and \(j=e u\) for the actual j-unit inclusion-exclusion \(e\mid P'\). Retain \((L,N)=1\), the literal smooth signed j profile, all actual h/a units, and the reciprocal real factor \(e(ADk/(NjL))\); no new frequency cutoff. Use \(e(t)=\exp(2\pi i t)\) where the expression has an argument, not the auxiliary integer e.

At \((L,k)=1\), rescale the complete j digit by \(u=kx\) modulo \(R'L\). Write \(X=e x\) modulo \(R'L\); its finite profile is the common factor \(e_L(-AD\bar{NX})\) times the two exact relative centers
\[
 \left(e_r(-\epsilon A h\overline{pXL})+(r-1)^{-1}\right)
 \left(e_{t_1}(-A a\overline{t_2XL})+(t_1-1)^{-1}\right),\qquad (X,R'L)=1 .
\]
It depends on \(X\), not a k-inverse modulo \(L\). For every \(L\) coprime to \(N\) define the extension by this finite profile, its Fourier factor \(e_{R'L}(\nu\,\operatorname{sgn}(k)\,x)\), the same exterior \(e_{K_0}(\nu\epsilon\overline{eR'})\), and complete true smooth Fourier integral at \(\nu/(K_0R'L)\). If that integral is centered at \(j=\epsilon L\), first combine its real translation with the normalized Fourier integral: this is just the transform in \(u=j/e\) with normalization \(1/(K_0R'L)\), not a modified arch. This is exactly the prior spectral-sheet geometric input whenever \((L,k)=1\); the \(\nu\) modes divisible by a relative prime still vanish identically by its centered unit sum. Thus the full inverse comb is valid even if the intermediate presentation used the nonzero unit \(\nu\) modes. Negligible far Fourier tails may be restored in these smooth integrals.

Invert \(\nu\) on this literal extended profile, **even on** \(d_1\mid(k,L)\). With \(b_e=e R'\overline{eR'}_{K_0}\) (take the trivial residue if \(K_0=1\)), the exact resulting physical digit relation is
\[
 j\equiv ekx+\epsilon L b_e\pmod{eK_0R'L},\qquad j=e u,\qquad j\equiv\epsilon L\pmod{K_0}.
\]
Indeed the complete additive exponent before the u-Fourier inversion is \(\nu(kx+\epsilon LR'\overline{eR'}_{K_0})/(K_0R'L)\). Thus the two displayed j conditions recover the unique x modulo \(R'L\), and at the true primes and L one has
\[
 X\equiv-\epsilon\lambda\pmod L,\qquad kX\equiv j\pmod{r,t_1}.
\]
For the L equality, \(e x=(j-\epsilon L b_e)/k=-\epsilon\lambda+\epsilon L(1-b_e)/k\) as a signed integer. For the r/t₁ equality, \(R'\mid b_e\), so no division by a possibly nonunit k at L was used. In particular \((\lambda,L)=1\) on this profile, and \(j\) is a unit at the relative primes. There is no \((j,k)=1\) asserted on artificial L: if \(d_1\mid(k,L)\), then \(d_1\mid j\) is automatic from this same progression, not a second density.

## 2. Original smooth two-dimensional inversion and the true prime flags

Fix \(\lambda,L,k,e\), with \(j=\epsilon(L-k\lambda)\) in its true signed window. Let \(c\) be the least nonnegative representative \(c\equiv A\bar X\equiv-\epsilon A\bar\lambda\bmod L\); thus c is independent of the moving true prime tuple. In each active/passive choice, the finite h and a phases have respective frequencies
\[
 \rho_h=
 \begin{cases}
 -\epsilon A\overline{pX}_{rL}/(rL),&r\text{ active},\\
 -\epsilon A\overline{QX}_{L}/L,&r\text{ passive},
 \end{cases}
 \quad
 \rho_a=
 \begin{cases}
 -A\overline{t_2X}_{t_1L}/(t_1L),&t_1\text{ active},\\
 -A\overline{TX}_L/L,&t_1\text{ passive}.
 \end{cases}
\]
Passive choices also carry their actual \(1/(r-1)\) or \(1/(t_1-1)\) factors. These CRT statements are valid since \(X\) is a unit on its original finite profile and all four primes are units at L.

Expand the **literal** h and a unit conditions as \(h=d_h h'\), \(a=d_a a'\), with coefficients \(\mu(d_h)\mu(d_a)\), \(d_h\mid Q,d_a\mid T\); the actual smooth h weight remains, including h=0 excluded. Use two-dimensional Poisson in these progression variables, changing actual real variables from \((h,a)\) to \((h,D=\epsilon Th+Qa)\) with Jacobian \(1/Q\). Keep the real reciprocal factor in the D phase. For the resulting integer Fourier labels \(\eta_h,\eta_a\), set
\[
 z_x=LQ(\eta_h/d_h-\rho_h)=\epsilon c+L w_x,\qquad
 z_y=LT(\eta_a/d_a-\rho_a)=c+L w_y .
\]
These are integral because \(d_h\mid Q,d_a\mid T\); for fixed w values the respective label is unique (possible additional residue restrictions are then retained or released only in an absolute count). The actual h transform variable is \((w_x-\epsilon w_y)/Q\); the actual D transform variable is \((w_y+c/L-Ak/(jL))/N\). This is the exact cancellation of the reciprocal shift, not an upper bound on its derivative. The compact smooth parent weights in h and D therefore give the factor \(H M/(Q d_h d_a)\), with arbitrary-power normalized decay in the true two apertures
\[
 |w_x-\epsilon w_y|\ll_* U_h=S^2/H,\qquad
 |w_y+c/L-Ak/(jL)|\ll_*Y_0=S^4/M .
\]
Equivalently the joint transform has the corresponding product envelope by fixed integrations by parts, so no independence of real h/D factors is needed. The original \(\lambda\) aperture \(\ll_*\Lambda\) follows by the same compact \(n_{\rm phys}\) partial Fourier integral as in the parent; its arbitrary-order tails are compatible with these fixed normalized derivatives on ordinary B. Use fixed dyadic enlargements and absorb polynomial tails in the Schwartz factors. The center \(Ak/(jL)-c/L\) is independent of r,p,t₁,t₂. All carriers are of polynomial height even if this real center is larger than \(Y_0\). There is no independent hard y, μ or output-\(\nu\) cutoff in this inversion. As in the parent, the sole outside \(Q/M\) cancels \(M/Q\) exactly.

The prime readbacks from this transform are as follows; a flag can be released exactly when its prime belongs to the respective \(d_h\) or \(d_a\) (possibly more congruences survive, never needed):
* p requires \(p\mid z_x\) if \(p\nmid d_h\); \(t_2\) requires \(t_2\mid z_y\) if \(t_2\nmid d_a\).
* Active r requires \(r\mid jz_x-\epsilon Ak\) if \(r\nmid d_h\). Passive r then instead requires \(r\mid z_x\), with its displayed \(1/(r-1)\).
* Active \(t_1\) requires \(t_1\mid jz_y-Ak\) if \(t_1\nmid d_a\). Passive \(t_1\) then instead requires \(t_1\mid z_y\), with its displayed \(1/(t_1-1)\).

Proof: \(LQ/d_h\) or \(LT/d_a\) contains every prime of the corresponding pair not omitted. The finite numerator for z is divisible by p or \(t_2\), and in the passive branch by both pair primes. In the active branch the finite numerator satisfies \(X z_x\equiv\epsilon A\bmod r\) or \(Xz_y\equiv A\bmod t_1\); multiply by k and use \(kX\equiv j\) at that prime. These tests do not divide by j at p or \(t_2\), so they apply to the artificial j-unit holes as well.

## 3. Uniform divisor order, zero carriers, and d₁ tail

On nonzero carriers fix genuine \((\lambda,L,k,w_y,w_x)\) first. A prime with a retained flag is a divisor of its fixed nonzero carrier and has \(O(1)\) choices (a subpower bound would also suffice); each prime whose flag is released is free at cost \(S\), canceled by its factor \(1/d_h\) or \(1/d_a\). Subset choices for these two exact IEs are bounded. Passive factors may only help. This count uses one common real envelope even while primes are being recovered. Conditioning on \(e>1\), any \(p\mid e\) may instead be read divisor-wise from known nonzero j **before** \(w_x\); the \(p\)-flag then gives an actual single AP in \(w_x\), with \(O(1+U_h/p)\ll_* U_h/S\) choices for each \(w_y\). If that flag is omitted, its \(1/d_h\) alone gives the same \(1/S\), since p is already read from j and never paid as a free label. For \(t_2\mid e\), read it before \(w_y\) and use the analogous \(O(1+Y_0/t_2)\ll_* A^{.001}Y_0/S\), or the \(d_a\) factor if omitted. In the intersection one may already use a single saving and retain the other gate. In particular \(p\mid j\) with repeated powers is harmless.

All artificial integer zeros are counted separately:
* \(z_x=0\) or \(z_y=0\) forces \(L\mid A\), since \(X\) is a unit at L. At a zero z the corresponding w is fixed, with the two same-slot primes allowed free at \(S^2\) if needed. The opposite ordinary slot retains its divisor readbacks and true width; if its active carrier is also zero then its w is likewise fixed and its relative prime may be free at \(S\). If both z are zero both w are fixed with at most \(S^4\) total free-prime cost. Relative to \(J\Lambda Y_0 U_h\), divisor-many L and the lost corresponding width(s) bound all these cases by \(O_*(A^{.002}S^2/J)\).
* \(jz_x-\epsilon Ak=0\) or \(jz_y-Ak=0\) forces \(j\mid Ak\) (nonzero). At fixed k, choose divisor-many signed j and actual \(\lambda\), recovering \(L\) exactly, then fix the relevant w from the zero equation. Only the relative prime of that slot need be free; if both active carriers vanish both w values are fixed and at most \(S^2\) prime cost is necessary. If a z-zero also occurs, use the preceding count or both restrictions. This contributes at most the same safe \(O_*(A^{.002}S^2/J)\) ratio. No divisor of a literal zero is used. These bounds hold for every fixed d₁ restriction by retaining or dropping it only in the absolute zero estimate.

For the ordinary nonzero count, at fixed literal signed \((\lambda,k)\), the support of the actual original j profile and \(j=\epsilon(L-k\lambda)\) place L in an interval of length \(O(J)\) per sign (or the same bounded collection of smooth dyads). A fixed \(d_1\mid k\) in the Möbius sum imposes \(d_1\mid L\) exactly there, giving \(O(1+J/d_1)=O(J/d_1)\) integers since \(d_1\le|k|\ll G\ll J\). No second artificial constraint \(d_1\mid j\) is counted. We have at most \(O_*(\Lambda)\) true \(\lambda\) values per k and the already displayed joint y/h apertures. Thus for the regular artificial d₁ piece the count, after compensating all unit IEs including free labels, is \(O_*(J\Lambda Y_0U_h/d_1)\), with the \(A^{.001}/S\) improvement on a nontrivial e. Keep the original prime weights and constants in the same normalization: multiply by the one remaining H and compare to the actual per-k \(J\Lambda Y_0U_hH\). The dyad's exterior \(K,V,M\) and physical factors have the same status as before; their slack no new fixed-power debt here.

Finally sum the exact signed Möbius tail absolutely using only actual \(d_1\mid k\):
\(\sum_{d_1\mid k,\ d_1>A^\tau}1/d_1\le A^{-\tau}\tau(|k|)\).
The zero count remains strict even after divisor labels, since \(A^{.002}S^2/J\le A^{-.1414625}\) on the original safe boxes. Similarly the full d₁ sum for any \(e>1\) costs only a subpower and the regular part has the real \(A^{.001}/S\) saving. Therefore this preparation removes the large d₁ tail and artificial p/t₂ j-holes without imposing either cut on a previously estimated spectrum. All residual true unit and relative local phase comparisons remain untouched.

[Finite signed artificial comb, omitted-flag and exact density checks](check_478_s_full_plain_I1_relative_artificial_d_tail.js).
