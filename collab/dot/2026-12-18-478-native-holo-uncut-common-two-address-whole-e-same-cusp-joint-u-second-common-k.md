# #478 true common-level k average on the exact a=1 second comparison

Use the exact s-full and s-root second-Poisson setup of the [natural support note](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-natural-support.md) and the same signed K,V, detector shifts, original arithmetic gates, normalized four-prime average and original \(X\). Here estimate **only the literal \(a=1\) term** of the post-second-Poisson Möbius condition \(a\mid(k,n_0)\). The \(a>1\) terms are not included or identified with a spectrum at this level. Both s-full modulus terms \(\epsilon=0,1\), all three r-options, and both s-root exterior families are allowed individually; levels are common across k on each such fixed term. In particular \(0<|\nu|\ll_*IGS^2\), \(C\ll_*K\ll_*S^3\), \(k\ne0,\ (A,k)=1\), with **no** \((\nu,k)=1\) mask.

## 1. Exact common normalized real modes and k coefficients

As in the original two Poissons underlying the [h-only chart](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-h-square-lambda-matched.md), the underlying k envelope is the actual smooth \(w(k/G)\), the arch is a smooth two-variable Fourier integral in the short H and J coordinates, and on bounded original X all normalized real derivatives retain the original \(\min(1,X)\). In the current second Poisson use the original \(n_1=N_0/t_2+kU_0 w\); the factor \(|k|\) cancels between the real Jacobian and the true Poisson period. The only original inverse k center phase with real \(1/k\) cancels exactly with its finite k-residue phase, as proved in the s-full/s-root identities. The remaining w-oscillation \(e(-\nu U_0w/(IQ))\) is k-independent and has bounded normalized derivatives on the actual natural alias envelopes (with the stipulated soft tails). At fixed normalized u and w, k now enters the smooth weights through \(N_1=N_0+t_2 kU_0 w\) and \(H_1/(Gu)=H_0/(Gu)+k/G\); hence no inverse of k occurs in a real arch derivative. All signed \(J,N_i\) windows are the same compact smooth windows, \((A,k)=1\) and nonzero k are exterior finite masks, and the true \(a'\bmod d'\) detector phase in the first transform is independent of k. The normalized Bessel test argument depends on \(\xi,\nu,Q,R'\), not on k once the actual \(I\) and other tuple labels have been fixed.

One can consequently separate \(\xi/K,\nu/V,k/G\) by compact smooth Fourier modes while keeping the normalized Kuznetsov test variable as the fourth real variable. Repeated differentiation in that fourth variable preserves arbitrary fixed summability of the first three mode indices. A smooth enlarged tail followed by a sufficiently small fixed aperture loss gives the same statement when the original k cap is \(O_*(G)\). For fixed \(a_0\mid(A,\xi)\) after the inverse Hecke join the resulting left sequence is still independent of k. The exterior factors \(\bar\psi(k)\) in s-root come only from its literal Gauss coefficient and multiply a bounded k sequence. All other actual spectral character and cusp data depend on the fixed tuple and a, not on k. In particular the \(a=1\) right column has the exact form
\[
    \beta_\nu=W_\nu\,
       \sum_{0<|k|\ll_*G} b_k\, e_{M_k}(-\nu\overline{\ell k}),
             \qquad |W_\nu|,|b_k|\ll_*1 .
 \tag{1}
\]
Here the symbol \(M_k\) denotes the common modulus *of the k phase* on this fixed arm, not a modulus varying with k. The table lists it and the constant \(\ell\) used in (1); it is their literal reciprocity output from the parent. The right coefficient phase from the real modes can be included in \(W_\nu\).

| arm | r-option | \(M_k\) | \(\ell\) |
|---|---|---:|---:|
| s-full | unrestricted | \(P\) | 1 |
| s-full | zero class at r | \(rP\) | 1 |
| s-full | \(\beta_r\) class | \(P\) | \(r\) |
| s-root | unrestricted | \(t_2\) | \(s\) |
| s-root | zero class at r | \(r t_2\) | \(s\) |
| s-root | \(\beta_r\) class | \(t_2\) | \(rs\) |

The sign of the entire phase on a conjugated sign dyad does not affect the norm. Every k appearing is an \(M_k\)-unit since \(|k|\ll_*G\ll S\), and \((\ell,M_k)=1\) by distinct labels. On the actual signed k support, reduction to \(M_k\) is injective, and inversion plus multiplication by \(\bar\ell\) preserves injectivity. Orthogonality in a full \(M_k\)-period then gives, with the actual \(|b_k|^2\) sum,
\[
 \sum_{\nu\sim V}|\beta_\nu|^2
     \ll_* (V+M_k)\,G.
 \tag{2}
\]
Indeed bound \(|W_\nu|\) and majorize the positive shorter/longer interval by at most \(O(1+V/M_k)\) full periods; signed intervals use the same bound. Restricting (2) to q-unit ν can only decrease that same norm. The common k sum is thus estimated without assuming a common spectrum across different levels or deleting a ν/k condition that was needed in the original comparison.

## 2. Exact fourth moment with arbitrary pooled coefficients

For the \(b=1\) spectral seed in the actual level-supported split \(|\nu|=b m\), apply the exact outside-level Hecke product to the common right column. After either signed seed normalization its squared sequence has coefficients
\[
 \gamma_l=\sum_{ij=l}\sum_d c(d)\,\beta_{di}\beta_{dj}
\]
where \(d,di,dj,l\) are actual q-units, \(di,dj\) stay within the true ν support of the given sign, and \(c(d)\) is the actual unit character factor at the right cusp. In the trivial-character case \(c(d)=1\); in the other case it is the correct conjugated Hecke factor. Allowing further unit-modulus factors per entry would not change the following bound. If \(T_i=\sum_{d\ge1}|\beta_{di}|^2\) over the true column, Cauchy in d gives a bound \(T_iT_j\) for the square of its inner sum. Cauchy over actual factorizations at l costs at most \(\tau(l)\); summing gives
\[
 \|\gamma\|_2^2
      \ll_* \sum_{i,j}T_i T_j
      = O_*\!\left(\|\beta\|_2^4\right),
 \qquad \sum_iT_i=\sum_m \tau(m)|\beta_m|^2.
\]
The true Fourier length is \(O(V^2)\), as before. In particular there is no pointwise \(G\)-bound substituted in this fourth moment, and no new divisor weight left to restore after Cauchy. The fourth-root right coefficient cost is exactly \(O_*(\|\beta\|_2)\). The unweighted trivial k count still gives \(O_*(G\sqrt V)\); use the better of that and (2).

When \(b>1\) in the actual supported-part split of \(\nu\), the fixed \(a=1\) level has only the four true S primes (some with higher valuations); thus \(b\gg S\). Do **not** apply (2) to the dilated frequencies \(b m\), since it need not have the same period injection. Instead use the independently valid per-k triangle comparison of [the Maaß wedge](2026-12-18-478-native-holo-uncut-common-two-address-whole-e-same-cusp-joint-u-second-maass-wedge.md), with the genuine \(b^{-1/4}\) and possible exceptional cost \(b^\theta\). This beats \(G^{-1/2}\) since \((1/4-\theta)\sigma>g/2\). For holomorphic/continuous the per-k direct coefficient norm on \(\nu=bm\) saves \(b^{-1/2}\), even more. The full supported b-count is subpower; all valuation profiles occur in one of these two branches. Therefore each relevant native exponent of the Maaß or H/continuous wedge improves on the literal \(a=1\) comparison by
\[
      L_k=\min\left(0,\frac{-g+(\log_A M_k-v)_+}{2}\right).
 \tag{3}
\]
The maximum \(\log_A M_k\) at fixed \(i\) is \((2+i)\sigma\) in s-full and \((1+i)\sigma\) in s-root. Using that maximum is conservative for each of the two r-residue terms. Original X has the same one scalar factor and the doubled holomorphic exponent comes only from the actual second \(Z\)-test; no previous X cutoff is transferred to (3).

## 3. Selected physical consequences

To check all smaller V and K and deeper X on a tabulated physical rectangle, the E monotonies of the original Maaß wedge remain valid with (3). In v, (3) has slope either zero or \(-1/2\). Where \(2v\le Q_*\) the exceptional residual has slope zero and the original main slope at least \(1/2\). Where \(2v>Q_*\), the middle-length floor is active and the original slope is at least \(1-\theta\). Thus adding (3) always gives nonnegative v slope. The \(\kappa,x\) monotonies are unchanged; for H and continuous the v-slopes likewise stay nonnegative. At the worst selected edges below \(v>\log_A M_k\), even at the conservative modulus envelope, so \(L_k=-g/2\). The exceptional deficit is zero at those same edges, checked by the affine smaller radius used in the Maaß wedge. The exact integer checker verifies the remaining affine-max corner inequality and both other spectral components.

Take \(K\ll_*S^3\). The following all-spectrum ranges estimate only the physical \(a=1\) contribution; all \(a>1\) terms and the other sources retain their separate status. Whole natural means \(v\le g+(2+i)\sigma\), up to the original small support slack.

| Exact arm | \(I\) | lower \(x\) | upper v | worst numerator over \(128\cdot10^6\) |
|---|---:|---:|---:|---:|
| s-full plain level | 1 | .073000 | whole natural | -194560 |
| s-full extra s power | 1 | .060000 | whole natural | -271360 |
| s-root principal | 1 | .060000 | whole natural | -271360 |
| s-full extra s power | \(r\) | .073000 | whole natural | -194560 |
| s-root principal | \(r\) | .073000 | whole natural | -194560 |
| s-root principal | \(r\) | 0 | .353000 | -89920 |
| s-root \(s\nmid\xi\) | 1 | .073000 | .204000 | -70080 |
| s-root \(s\nmid\xi\) | \(r\) | .060000 | .325000 | -112000 |

Independently, at fixed \(a=1\), the entire natural V aperture on every true arm is paid in the H spectrum if \(x\ge .001800\) for \(\chi_0=0\) or \(x\ge .038800\) for \(\chi_0=1\), and in the continuous spectrum if \(x\ge .003600\) for \(\chi_0=0\) or \(x\ge .077500\) for \(\chi_0=1\). These statements use (3) at the natural upper edge then monotonicity in v; they do not claim the Maaß spectrum in the same ranges. No part of the proof asserts general commonness across different actual levels a or full generic transition cancellation.

[Exact period, Hecke-fibre and exponent checks](check_478_uncut_common_two_address_whole_e_same_cusp_joint_u_second_common_k.py).
