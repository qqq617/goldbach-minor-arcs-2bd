# #478 u=1 lift: actual all-exterior-character holomorphic and continuous sectors

Continue the [corrected c>1, u=1 α-summed chart](2026-12-17-478-native-holo-uncut-common-two-address-third-c-gt1-principal.md), on the very same two nonzero original h and shifted \(\ell\), original weight two, unit physical b, formal physical \(d=E=1\), original Hecke divisor one, no auxiliary/trivial terminal and balanced dyads. Here keep the actual \((\nu,c)=1\) and \((A,k)=1\) gates, but allow arbitrary neutral and left/right prime marks of \(\Theta^\sharp,\nu\) compatible with them. The result estimates the **holomorphic and continuous parts only** of the full exterior character expansion, under the exact three dimensional cutoffs below. Neither regular nor exceptional Maaß is assigned a bound in this comparison.

## 1. Exact even exterior characters, canonical normalized cusp, both signs

The previous note proves the signed full phase as \(e_{s t_2}(-\varsigma\nu\bar k)\, e_c((a_0\alpha+b_0/\alpha)\overline{J_1})\) against \(S_Q(\nu,-\varsigma A_e\Theta^\sharp\overline{D c^2})\), with \(\varsigma=\operatorname{sgn}(J_1)\). All literal α-translation and linear-completion terms have already been canceled exactly there. For any unit y modulo c, the expansion after summing **all** actual α units is
\[
       \sum_{\alpha(c)}^*e_c((a_0\alpha+b_0/\alpha)\bar y)
        =\sum_{\psi\bmod c}
             \frac{\tau_c(\psi,a_0)\tau_c(\psi,b_0)}{\varphi(c)}
                 \,\psi(y)^2 .
\]
Indeed multiply by the conjugate test character in y and average; with \(t=\bar y,\ u=\alpha t,\ v=t/\alpha\), the character on t vanishes on the sum over roots of \(t^2=uv\) unless it is a square, and its square-root characters give exactly the displayed Gauss products. Thus the only multipliers are \(\chi=\psi^2\), all even. Here \(y=J_1\); \(a_0=\varsigma\nu\overline{s t_2}\) is a c-unit and \(b_0=-\ell A_e\overline{t_1t_2}\) may be any residue. The first factor is exactly \(\overline\psi(a_0)\tau_c(\psi,1)\). By the elementary imprimitive conductor calculation in the principal note,
\[
       |\tau_c(\psi,1)|\cdot\sup_u|\tau_c(\psi,u)|/\varphi(c)\ll_*1 .
\]
Consequently at fixed \(\psi\) these are genuinely separate coefficients in \(\nu\) and \(\Theta^\sharp\), because \(h,\ell\) are uniquely recovered from \(\Theta^\sharp\) at fixed exterior tags on the actual h aperture. The phase modulo \(s t_2\) also belongs wholly to the \(\nu\) sequence. No smoothness of either character coefficient is needed. The sum over \(\psi\) will be charged explicitly as at most c.

Put \(B_0=s t_2d_k,\ D'=D c^2\), so \(q'=B_0D'\), and \(Q=B_0 j\) with \((Q,D')=1\) from the exact \(u=1\) modulus opening, and \(d_k\) prime to c. Use the canonical second cusp \(1/B_0\) and scaling \(W_{D'}=D'^{-1/2}\begin{pmatrix}D'&-\bar B_0\\ B_0D'&D'\bar D'\end{pmatrix}\), choosing \(D'\bar D'+B_0\bar B_0=1\). Both cusps are singular: the second parabolic conjugate of integral translation by b has lower-right entry \(1+bq'\), the first has lower-right 1, and \(\chi(-1)=1\) handles the center. Both have \(\mu=1/q'\). In the exact mixed-cusp enumeration, the reconstructed level-group matrix has lower-right entry \(\bar B_0Q+D'v\) for the Kloosterman unit v (as checked in the principal note). Thus its multiplier in [Drappeau §4.1 and Lemma 4.3](https://arxiv.org/pdf/1504.05549#page=10) is \(\chi(j)\), independent of v, and the canonical Kloosterman is
\[
  S_{\infty,1/B_0}^{\chi}(m,n;Q\sqrt{D'})
       =\chi(j)\,S(m\overline{D'},n;Q).
\]
This is the canonical normalization (equivalently translate the triangular matrix of Lemma 4.3 by \(-\bar B_0/D'\) to cancel its extra cusp phase). The factor \(\chi(J_1)\) is exactly \(\chi(d_k)\chi(j)\) because \(J_1=\varsigma d_k j\) and χ is even, so the exterior constant \(\chi(d_k)\) is harmless. Swap the two classical arguments to put \(A_e|\Theta^\sharp|\) at infinity and use simultaneous sign reflection when needed. The outside \(\chi(j)\) does not change, since it is independent of the classical unit; retain the true sign on the other index. The opposite-sign formula has no holomorphic term and the separate continuous negative-index norm below is the one for that true sign.

The literal real scale remains \(Z^2\asymp \mathcal B T_*/S^3\), where \(T_*=eT/d,\ T\asymp|\Theta^\sharp|,\ \mathcal B=V/(GS^2)\). The exact normalized derivative and logarithmic Fourier mode separation of the parent is applied to this entire mixed cusp test. It costs only subpower even at full natural V and \(T_*\): the retained real tails have \(Z\ll A^{O(\varepsilon)}\), and all fixed derivative costs can be made smaller than the numerical margins. Use [Drappeau Lemmas 4.4 and 4.5](https://arxiv.org/pdf/1504.05549#page=12) in his normalized coefficients \(\sqrt{|n|}\rho(n)\) and the appropriate \(\Gamma(\kappa)\) holomorphic and \(\cosh(\pi t)\) continuous weights. Because the multiplier is even, real height \(K\) has the \(K^{-3}\) decay in (4.12) (with its harmless \(1+Z^{3/2}\) and logarithm), against at most \(K^2\) from the two regular norms. The holomorphic weight-two mode is included and the continuous \(t=0\) limit is the even logarithmic bound.

## 2. Removing Aₑ on these two spectra without a fixed-index estimate

The actual \((A,k)=1\) together with the true L-prime unit property implies \((A_e,q')=1\), even for nonsquarefree c. At infinity use the normalized inverse Hecke identity
\[
 R_\infty(A_e|\Theta^\sharp|)
   =\sum_{a\mid(A_e,|\Theta^\sharp|)}
        \mu(a)\,\chi(a)\,\lambda(A_e/a)\,
                              R_\infty(|\Theta^\sharp|/a),
\]
with all scalar conjugations determined by the traced coefficient. The identity follows from the prime-to-level Hecke convolution and its Möbius inverse and does not require \(\Theta^\sharp\) to be a level unit. There is no Hecke transfer between different nebentypus cusps. On holomorphic forms the outside-level \(\lambda(A_e/a)\) is subpower by Deligne, even on old lifts and at weight two. On the continuous spectrum, choose simultaneous outside-level eigenchannels in the Plancherel space: the genuine inducing pair of unitary Dirichlet characters with real spectral parameter gives eigenvalue \(\sum_{df=n}\chi_1(d)\chi_2(f)(d/f)^{it}\), of size at most \(\tau(n)\) for \(n\) prime to \(q'\). See [Young §§4.3 and 8.1–8.2](https://arxiv.org/pdf/1710.03624) for these eigenspaces, oldclass expansion and normalized spectral measure. This is valid for nontrivial χ, possibly imprimitive, with the actual given level; no exceptional Eisenstein power is invoked.

At fixed a the exact \(\Theta^\sharp/a\) indices have length \(\ll T/a\), with true coefficient squared norm at most \(H_\flat(1+T/S^2)\) by the injective numerator map and the \(rs\)-step per h. This is independent of whether either neutral prime divides \(\Theta^\sharp\). The \(\nu\) coefficients have squared norm \(\ll V\), including any actual retained c-unit restriction. Bounded separated Gauss weights from §1 cost only subpower per \(\psi\), and all a sum by divisors of \(A_e\). There is no loss combining these two coefficients into one long product: apply the two separate estimates on the actual level. Specifically [Drappeau Proposition 4.7 (4.23), (4.25)](https://arxiv.org/pdf/1504.05549#page=14) gives the factors
\[
 \left(1+\frac{\sqrt c\,V}{q'}\right)^{1/2}
 \left(1+\frac{\sqrt c\,T}{a q'}\right)^{1/2}
\]
after the regular height sums. Here the true character-conductor factor may be taken as \(\sqrt c\); the same bound covers both continuous signs separately. With \(q'=Lc^2d_k\), the first factor is \(\ll_*1\), and the second is no larger than \(\sqrt{1+T/L}\). This is the full normalized character sieve, not a transfer of unweighted trivial-nebentypus fixed-index G. In particular we make no claim that the Maaß \(\lambda(A_e/a)\) is subpower.

## 3. Native normalization and three explicit scopes

Use the original scalar \(J_0/(dGS)\), relative scale \(S A_b\), the true four prime choices and the same harmonic and divisor tags. Sum the actual c choices of \(\psi\) only after the above signed spectral bound; \(c\mid |k|\ll G\). Absorbing \(\sqrt{1+T/L}\) as below gives the relative bound before checking corners
\[
  \ll_* \frac{c S^3}{d\sqrt{A_b}}\,
     \sqrt{\frac{\mathcal B H_\flat(1+T/S^2)}{S}}\,
     \sqrt{1+\frac T L}.
\]
With \(T=(d/e)T_*\), \(T_*\le A^{.443100}\), the \(T/L\) bracket is 1 up to subpower at \(d=e=1\); increasing d can raise its square-root by at most \(\sqrt d\), and similarly for the true occupancy square-root. This consumes the actual \(d^{-1}\) once, not twice, while e only helps. Let \(\sigma,g,H,v,t_*,\chi\) be the usual exponents of \(S,G,H_\flat,V,T_*,\delta b\), and \(\beta_V=v-g-2\sigma\). The relative upper exponent is therefore exactly bounded by
\[
      \tfrac12\big(5\sigma-1+\chi+\beta_V+H+(t_*-2\sigma)_+\big)+g .
\]
This is affine/convex on the actual \(\sigma\)-box, G slack, \(\chi\) endpoints and genuine V cap (0 through the cap or \(g+2\sigma\)); the numerator cap can be evaluated at its upper end. Using actual h aperture, the corner maxima are:

| h aperture | V upper | effective \(T_*\) upper | worst relative | worst native after half plus .001492 |
|---|---|---:|---:|---:|
| all | natural V | \(A^{.344000}\) | \(-.003439\) | \(-.0002275\) |
| \(A^{.006000}\) | natural V | full | \(-.0247165\) | \(-.01086625\) |
| all | \(A^{.224000}\) | full | \(-.0036695\) | \(-.00034275\) |

All caps are in the exact \(u=1\) corrected chart, with genuine nonzero frequencies and same natural real tails. This pays the holomorphic/continuous pieces of **every actual exterior character** (including the principal where they overlap the earlier result) on these three scopes. It does not imply an all-spectrum bound, a Maaß estimate, or anything on \(u>1\).

[Exact outside-character square, old/new scale and rational corner checker](check_478_uncut_common_two_address_third_c_gt1_holo_cont.py).
