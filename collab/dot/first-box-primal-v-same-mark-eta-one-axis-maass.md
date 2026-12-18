# Factored same-mark first box: two strict Maaß blocks on the original \(\eta\)-diagonal one-axis chart

**Scope.** Use exactly [one axis], with the original positive \(\eta_1=\eta_2\) factor \(1/e\) relative to the enlarged \(\eta\) norm and its independently justified smooth outside broadening. The nonzero complete index \(k_{\rm d}\) is divisible by exactly one of the four true right primes \(b\), and \(\kappa=k_{\rm d}/b\). This pays the proper Maaß sources in each actual level of that finite expansion, and the full new Maaß source where \(b\mid\kappa\). The true full-new unit-\(\kappa\) source, the ordinary no-axis chart, and the original \(\eta\)-offdiagonal are still open. No blanket restriction of a singular signed covariance is used.

## 1. Actual cusp, level, and the old-packet normalization

As in [one axis] §2, the actual geometric modulus is \(\sqrt b\,C'\), \(C'=V s\), \(s=pp'rr'/b\), with \(b\nmid V\). The ordinary right-unit \(V\)-restriction is incorporated by exact inclusion-exclusion in the \(s\)-part; each term with \(d_0\mid s\) and \(d_0\mid V\) has actual spectral level \(L=b s d_0\) and opposite cusp \(1/(s d_0)\), width factor \(b\). Thus \(b\parallel L,\ (b,s d_0)=1\), even when \(s d_0\) contains a square of another right prime. The cusp map is the level-\(L\) normalized \(W_b\); indeed \(b\) is an exact divisor of \(L\). The geometric normalization is still \(1/(\sqrt b\,C')\), with unchanged arch and outside \(NG/\sqrt D\) factor. This is the finite IE of ordinary geometric weights, not an identification of spectral sources at different levels. In particular the assertion about proper sources below is made **in each actual \(L\)** in that IE.

Each \(L\) has only the four genuine right primes, all units at \(A\). Extract \(A\) from the second index by the outside-level inverse Hecke identity of [287](4)
\[
 R_{f,\mathfrak c}(A n)=
     \sum_{d_1\mid(A,n)}\mu(d_1)\lambda_f(A/d_1)\,
                                R_{f,\mathfrak c}(n/d_1).
 \tag{1}
\]
This identity holds for oldforms also since all places involved in \(A\) are outside the actual level, and these Hecke operators commute with the normalized cusp action. The original signed \(n=(H_1q_2-H_2q_1)/e\) is unit at \(L\); hence \(n/d_1\) remains unit at \(L\). Its array shortens to at most \(L_n=HD^2/E\) and its square norm never increases; sum the possible divisors of \(A\) at subpower cost. Uniformly in the Maaß source, use Kim–Sarnak \(|\lambda_f(A/d_1)|\ll_* A^\theta,\ \theta=7/64\). No unit Hecke identity is called at \(b\) in (1).

For a proper primitive source \(C_0\mid L,\ C_0<L\), set \(D_0=L/C_0\). [285](6), on the same normalized spectral measure, bounds the positive norm in its complete old packet by its source norms at the old dilation indices \(D_1\mid D_0\) weighted by \(D_1/D_0\). The factor follows from the subgroup index \([\Gamma_0(C_0):\Gamma_0(L)]\ge D_0\) in the embedding and the \(\sqrt{D_1}\) factor of the lifted Fourier coefficient; the local Gram orthogonalization in [285] is formulated with \(\mathrm{ord}_pD_1\ge1\), not just squarefree embeddings. In our finite IE the bad prime powers are at most squares of the three other right primes and are in this same formula (the source may already have the prime or may omit it). The level-\(L\) \(W_b\) is unitary on each **whole old packet** and preserves the spectral parameter and source: it normalizes level \(L\) within the same automorphic representation. Thus if the second norm is at that cusp, first rotate the entire packet at cost one and use (6) at \(\infty\). No old basis vector is divided by its possibly zero first Fourier coefficient and no partial subset of a packet is used for unitarity.

On the actual \(n/d_1\) column, every \(D_1>1\) lift in (6) vanishes because the index is unit at \(L\). Spectral large sieve at the source \(C_0\) now gives the weight
\[
       \frac{C_0}{L}\left(1+\frac{L_n}{C_0}\right)
        =\frac{C_0}{L}+\frac{L_n}{L}
        \ll_*D^{-1}.                                    \tag{2}
\]
Here \(C_0<L\) removes at least one prime on scale \(D\), and \(L_n\ll_*D^3\) while \(L\ge Q_4\asymp D^4\). There are divisor-level many source levels. The first positive spectral norm is bounded by the same full norm as [one axis], so (2) supplies a square-root \(D^{-1/2}\) in the actual bilinear estimate.

## 2. Disjoint actual newspace with \(b\mid\kappa\)

Restrict instead to the genuine full \(L\)-new source. Since \(b\parallel L\) and the central character is trivial, the local representation at \(b\) is special, with \(|\lambda_f(b)|=b^{-1/2}\). At either of the two cusps the newvector identity \(\rho_f(b t)=\lambda_f(b)\rho_f(t)\) holds also when \(b\mid t\) and for signed \(t\); the Atkin–Lehner acts on the full newvector by its unit scalar. Equivalently use the actual normalized \(W_b\) and the usual local Euler factor. Thus on \(b\mid\kappa\), which is the literal \(b^2\mid k_{\rm d}\) submask of the one-axis chart, replace \(\kappa\) by \(\kappa/b\) in the first spectral coefficient. Keep its exact original selector and weight (not a newly sharpened Fourier aperture). The coefficient norm does not increase and the shortened numerical length is at most \(L_\kappa\). The first spectral square gets \(b^{-1}\), leaving the same \(D^{-1/2}\) factor in the bilinear estimate. This uses \(b\parallel L\), not squarefreeness of the other primes introduced by \(sd_0\). The proper-old block above and this actual full-new block are disjoint.

## 3. Two-dimensional small-\(Z\) audit and the strict margin

Let \(|\kappa|\asymp K_1\), \(|n|\asymp Y_1\), with \(K_1,Y_1\ge1/2\). Define nominal lengths \(L_\kappa=V_0D^3/N\), \(L_n=HD^2/E\) as in [one axis]. The smooth outside transform has
\[
 Z^2\asymp_* (K_1/L_\kappa)(Y_1/L_n).
\]
The worst exceptional Bessel charge is \(1+Z^{-2\theta}\), apart from fixed small powers and summable real modes; in the small dyads this is bounded by the product of \((L_\kappa/K_1)^\theta\) and \((L_n/Y_1)^\theta\). The true upper \(Z\)-tail and high spectral parameter decay are handled by the same Bessel differential equation and smooth modes as [one axis]/[287]. We absorb the two small abscissas separately, but on the **same actual dyads**, as follows.

For the first index the genuine selector count on the dyad is
\[
 \#\{\kappa\text{ counted with its actual }\ell_{\rm d}\}
    \ll_*\min\{K_1,(K_1+D^2)/G\}.
\]
Indeed the \(b\in\{p,p'\}\) case has the sharper \((K_1+D)/G\); the other case gives the displayed endpoint \(D^2/G\). The per-\(\kappa\) actual \(\ell_{\rm d}\) multiplicity is \(O_*(1)\). If \(K_1\ge D^2\), \(K_1^{1/2-\theta}\) is increasing and the desired norm is bounded by \(O_*(\sqrt{L_\kappa/G})\) after the small-diagonal charge. When \(K_1<D^2\), optimize the two bounds at \(K_1\asymp D^2/G\). Relative to the same full norm their largest factor after the charge is
\[
             (D^2/L_\kappa)^{1/2-\theta} G^\theta ,
\]
of worst exponent \(-.03184265625\).

For \(Y_1\), at fixed \(H_1\), the signed interval \(H_1 q_2-H_2 q_1=e n\) of \(n\)-length \(Y_1\) and the one congruence class of \(H_2\bmod e\) give \(O_*(1+Y_1/D^2)\) choices. Actual pair-to-\(n\) injectivity also gives
\[
 \#\{(H_1,H_2)\text{ in the }n\text{ dyad}\}
     \ll_*\min\{Y_1,H(1+Y_1/D^2)\}.
\]
Above \(D^2\), the second quantity is \(O_*(H^2Y_1/(E L_n))\), which absorbs the exceptional factor because \(1/2-\theta>0\). Below \(D^2\), the relative maximum occurs at \(Y_1\asymp H\), giving
\[
                  (E/H)^{1/2}(D^2/E)^\theta ,
\]
of worst exponent \(-.0179534375\). These estimates precede the possible Hecke divisor (1), move to a source old level, or shortening \(\kappa/b\); each of those only shortens the actual relevant frequency arrays. The arch continues to depend on the original \(\kappa,n\), so the dyad losses are correctly charged at their original sizes. All nonzero dyads and smooth modes therefore sum in the claimed budget.

Combining \(D^{-1/2}\), the uniform \(A^\theta\), and exactly the original-\(\eta\)-diagonal envelope of [one axis], either Maaß block is bounded by
\[
 \ll_* A^\theta D^{-1/2}
       \frac{P\sqrt E\,H D\sqrt{V_0 G}}{N^{3/2}}
       \ll_* A^{-.019035}.
\]
The \(32\) correlated corners use \(PG\ll F\). No claim is made for the unweighted enlarged \(\eta\) norm, neither the original \(\eta_1\ne\eta_2\) nor full-new \(b\nmid\kappa\) on this axis, and no result is transferred to a different first-box variance.

[one axis]: first-box-primal-V-same-mark-eta-diagonal-one-axis.md
[285]: ../codex/285-a-smooth-factor-and-an-inverse-twist-at-the-switched-level.md
[287]: ../codex/287-the-spectral-bound-for-the-balanced-difference.md
[Exact dyad/normalization check](check-first-box-primal-v-same-mark-eta-one-axis-maass.py).
